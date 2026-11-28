# SQC-FILE
# module:   reader
# owner:    aysu            second: esra
# story:    S1, S2
# contract: 02#5.4 clean.py, 02#3 kanonik değerler
# depends:  -
# status:   wip
"""Hücre değerlerini temizleyen kurallar.

Planlama mühendisi programı P6'dan, MS Project'ten ya da elle şablona aktarır; aynı değer farklı
biçimlerde gelir (`12`, `12d`, `12 gün`; `01.11.2026`, `01-Nov-26 A`). Bu modül her biçimi tek bir
değere çevirir ya da `ValueError` atar. Reader (`reader/read.py`) bu hatayı sayfa ve satırıyla bir
`CellError`'a çevirir (K-010). Kurallar `reader/TEMPLATE.md` bölüm 4'e birebir uyar.

İlke (G2, K-010): emin olunmayan bir değer **tahminle doldurulmaz**. Belirsiz bir tarih (`01/11/2026`),
saat cinsinden bir süre ya da bilinmeyen bir durum adı okunamayan hücredir; yanlış okunmuş bir sütun
bulgu gizler ya da uydurur. Hata mesajları kullanıcıya gösterilir, bu yüzden İngilizcedir (K-006).
"""

from __future__ import annotations

import re
from datetime import date, datetime

# --- Ortak yardımcılar --------------------------------------------------------------------------

# MS Project boş tarihleri "NA" yazar; P6 bazı boş alanları "-" gösterir.
_EMPTY_MARKERS = {"", "na", "n/a", "-"}


def _is_blank(value: object) -> bool:
    """Hücre boş mu: None ya da yalnızca boşluktan oluşan metin."""
    return value is None or (isinstance(value, str) and value.strip() == "")


def _is_empty_marker(value: object) -> bool:
    """Boş hücre ya da 'NA' / 'N/A' / '-' gibi boşluk işaretleri (tarih ve kısıt sütunları için)."""
    return _is_blank(value) or (isinstance(value, str) and value.strip().casefold() in _EMPTY_MARKERS)


def _key(value: object) -> str:
    """Kanonik değer eşlemesi için anahtar: büyük/küçük harf, boşluk, '-' ve '_' farkı yok sayılır.

    Türkçe i/ı ve İ/I farkı da yok sayılır ("TAMAMLANDI" ile "Tamamlandı" aynı değerdir).
    """
    text = str(value).casefold().replace("i̇", "i").replace("ı", "i")
    text = re.sub(r"[-_]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def _show(value: object) -> str:
    """Hata mesajında gösterilecek değer."""
    return repr(value) if isinstance(value, str) else str(value)


# --- Süre, total float, lag (iş günü) ----------------------------------------------------------

# Bir sayı ve isteğe bağlı iş günü birimi. Metindeki ondalık en çok iki hanedir: "1.200" gibi bir
# değer binlik ayırıcı mı ondalık mı belli olmadığı için kabul edilmez (TEMPLATE.md SORU-7).
_WORKDAY_RE = re.compile(
    r"^(?P<num>[+-]?\d+(?:[.,]\d{1,2})?)\s*(?P<unit>d|day|days|gün|gun|iş günü|is gunu)?$",
    re.IGNORECASE,
)
# Takvim gerektiren birimler: saat, takvim günü, hafta, ay. Araç takvim hesabı yapmaz (01 bölüm 5).
_HOURS_RE = re.compile(r"^[+-]?\d+(?:[.,]\d+)?\s*(h|hr|hrs|hour|hours|saat)$", re.IGNORECASE)
_CALENDAR_RE = re.compile(
    r"^[+-]?\d+(?:[.,]\d+)?\s*(ed|eday|edays|w|wk|wks|week|weeks|mo|mon|month|months|hafta|ay)$",
    re.IGNORECASE,
)


def _parse_workdays(value: object) -> float:
    """Boş olmayan bir hücreyi iş günü sayısına çevirir; negatif değerlere izin verir."""
    if isinstance(value, bool):
        raise ValueError(f"Expected a number of working days, got {_show(value)}.")
    if isinstance(value, (int, float)):
        return float(value)
    if not isinstance(value, str):
        raise ValueError(f"Expected a number of working days, got {_show(value)}.")

    text = re.sub(r"\s+", " ", value.strip())
    if text.endswith("?"):
        raise ValueError(f"Estimated duration {_show(value)} is not accepted; remove the '?' after checking it.")
    if _HOURS_RE.match(text):
        raise ValueError(f"Value {_show(value)} is in hours; export durations in working days.")
    if _CALENDAR_RE.match(text):
        raise ValueError(f"Value {_show(value)} is not in working days; export durations in working days.")
    match = _WORKDAY_RE.match(text)
    if match is None:
        raise ValueError(f"Cannot read {_show(value)} as a number of working days (e.g. 12, 12d, 12 days).")
    return float(match.group("num").replace(",", "."))


# SQC-CONTRACT(02#5.4)
def parse_duration(value: object) -> float:
    """Süre: 12, "12", "12d", "12 d", "12 days", "12 gün" -> 12.0. Boş ya da negatif süre okunamayan hücredir."""
    if _is_blank(value):
        raise ValueError("Duration is empty.")
    result = _parse_workdays(value)
    if result < 0:
        raise ValueError(f"Duration {_show(value)} is negative.")
    return result


# SQC-CONTRACT(02#5.4)
def parse_number(value: object) -> float | None:
    """Total float ve lag: "-3", "-3d", "5 gün" -> -3.0, -3.0, 5.0. Boş -> None (lag için 0'ı reader verir)."""
    if _is_blank(value):
        return None
    return _parse_workdays(value)


# --- Tarihler -----------------------------------------------------------------------------------

_MONTHS = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
    "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
}
# İsteğe bağlı saat kısmı: "08:00" ya da "08:00:00". Saat atılır; kontroller gün düzeyindedir.
_TIME = r"(?:[ T]\d{1,2}:\d{2}(?::\d{2})?)?"
_ISO_RE = re.compile(rf"^(?P<y>\d{{4}})-(?P<m>\d{{1,2}})-(?P<d>\d{{1,2}}){_TIME}$")
_DOTTED_RE = re.compile(rf"^(?P<d>\d{{1,2}})\.(?P<m>\d{{1,2}})\.(?P<y>\d{{4}}){_TIME}$")
# P6 görünümü: "01-Nov-26", "01-Nov-2026 08:00"; sondaki "A" (gerçekleşen) ve "*" (kısıtlı) işaretleri atılır.
_P6_RE = re.compile(
    rf"^(?P<d>\d{{1,2}})-(?P<mon>[A-Za-z]{{3}})-(?P<y>\d{{2}}|\d{{4}}){_TIME}(?:\s*\*)?(?:\s+A)?(?:\s*\*)?$"
)
_SLASH_RE = re.compile(r"^\d{1,2}/\d{1,2}/\d{2,4}")


def _make_date(year: int, month: int, day: int, original: object) -> date:
    try:
        return date(year, month, day)
    except ValueError:
        raise ValueError(f"{_show(original)} is not a valid date.") from None


# SQC-CONTRACT(02#5.4)
def parse_date(value: object) -> date | None:
    """Excel tarihi, "2026-11-01", "01.11.2026", "01-Nov-26 A" -> date; boş, "NA", "N/A", "-" -> None."""
    if _is_empty_marker(value):
        return None
    # datetime, date'in alt sınıfıdır; önce o kontrol edilir ve saat atılır.
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if not isinstance(value, str):
        # Tarih biçimi verilmemiş bir sayı (Excel seri numarası) tahminle tarihe çevrilmez.
        raise ValueError(f"Cannot read {_show(value)} as a date; format the cell as a date.")

    text = value.strip()
    if _SLASH_RE.match(text):
        raise ValueError(f"Date {_show(value)} is ambiguous (day/month order); use 2026-11-01 or 01.11.2026.")
    if match := _ISO_RE.match(text):
        return _make_date(int(match["y"]), int(match["m"]), int(match["d"]), value)
    if match := _DOTTED_RE.match(text):
        return _make_date(int(match["y"]), int(match["m"]), int(match["d"]), value)
    if match := _P6_RE.match(text):
        month = _MONTHS.get(match["mon"].casefold())
        if month is None:
            raise ValueError(f"Cannot read the month in {_show(value)}.")
        year = int(match["y"])
        if year < 100:
            year += 2000
        return _make_date(year, month, int(match["d"]), value)
    raise ValueError(f"Cannot read {_show(value)} as a date (e.g. 2026-11-01, 01.11.2026, 01-Nov-26).")


# --- Kanonik değerler (02 bölüm 3) --------------------------------------------------------------

# Anahtarlar _key() biçimindedir. Değerler 02 bölüm 3'teki kanonik yazımlardır; diğer modüller
# (kontroller, rapor) yalnızca bu yazımlara güvenir.
# SQC-DECISION(K-005): Türkçe ve P6/MS Project yazımları TEMPLATE.md bölüm 4.3'teki önerilerdir.
_ACTIVITY_TYPES = {
    "task": "Task", "task dependent": "Task", "resource dependent": "Task", "görev": "Task",
    "milestone": "Milestone", "start milestone": "Milestone", "finish milestone": "Milestone",
    "kilometre taşi": "Milestone",
    "level of effort": "Level of Effort", "loe": "Level of Effort", "çaba düzeyi": "Level of Effort",
    "summary": "Summary", "wbs summary": "Summary", "özet": "Summary",
}
# SQC-DECISION(K-002): "Completed" tamamlanmış sayılır.
_STATUSES = {
    "not started": "Not Started", "başlamadi": "Not Started",
    "in progress": "In Progress", "started": "In Progress", "devam ediyor": "In Progress",
    "complete": "Complete", "completed": "Complete", "tamamlandi": "Complete",
}
_RELATIONSHIP_TYPES = {
    "fs": "FS", "pr fs": "FS", "finish to start": "FS", "bb": "FS",
    "ss": "SS", "pr ss": "SS", "start to start": "SS", "baba": "SS",
    "ff": "FF", "pr ff": "FF", "finish to finish": "FF", "bibi": "FF",
    "sf": "SF", "pr sf": "SF", "start to finish": "SF", "babi": "SF",
}
# Kontrol 5 bu altı adı büyük/küçük harfe duyarlı arar (shapes/queries/check5_hard_constraints.rq, Burak);
# bu yüzden yazımları birebir 02 bölüm 3'teki gibidir.
_HARD_CONSTRAINTS = {
    "must start on": "Must Start On", "start on": "Must Start On", "başlamali": "Must Start On",
    "must finish on": "Must Finish On", "finish on": "Must Finish On", "bitmeli": "Must Finish On",
    "start no later than": "Start No Later Than", "start on or before": "Start No Later Than",
    "en geç başlangiç": "Start No Later Than",
    "finish no later than": "Finish No Later Than", "finish on or before": "Finish No Later Than",
    "en geç bitiş": "Finish No Later Than",
    "mandatory start": "Mandatory Start",
    "mandatory finish": "Mandatory Finish",
}


def _canonical(value: object, table: dict[str, str], what: str) -> str:
    if _is_blank(value):
        raise ValueError(f"{what} is empty.")
    result = table.get(_key(value))
    if result is None:
        allowed = ", ".join(sorted(set(table.values())))
        raise ValueError(f"Unknown {what.lower()} {_show(value)}; expected one of: {allowed}.")
    return result


# SQC-CONTRACT(02#5.4)
def normalise_type(value: object) -> str:
    """Aktivite türü -> Task, Milestone, Level of Effort, Summary; bilinmeyen -> ValueError."""
    return _canonical(value, _ACTIVITY_TYPES, "Activity type")


# SQC-CONTRACT(02#5.4)
def normalise_status(value: object) -> str:
    """Durum -> Not Started, In Progress, Complete; bilinmeyen -> ValueError."""
    return _canonical(value, _STATUSES, "Status")


# SQC-CONTRACT(02#5.4)
def normalise_relationship_type(value: object) -> str:
    """İlişki türü -> FS, SS, FF, SF; bilinmeyen -> ValueError."""
    return _canonical(value, _RELATIONSHIP_TYPES, "Relationship type")


# SQC-CONTRACT(02#5.4)
def normalise_constraint(value: object) -> str | None:
    """Sert kısıtlar birebir kanonik yazıma çevrilir; diğer kısıtlar boşlukları silinerek olduğu gibi kalır.

    Boş, "NA" ya da "None" -> None (kısıt yok).
    """
    if _is_empty_marker(value) or (isinstance(value, str) and value.strip().casefold() == "none"):
        return None
    text = str(value).strip()
    return _HARD_CONSTRAINTS.get(_key(text), text)


# --- Activity ID --------------------------------------------------------------------------------

# Activity ID IRI'nin parçasıdır (sched:activity_<ID>, 02 bölüm 3, Eylem'in mapper'ı); bu yüzden
# yalnızca IRI'de sorun çıkarmayan ASCII karakterler kabul edilir.
_ACTIVITY_ID_RE = re.compile(r"^[A-Za-z0-9_.-]+$")


# SQC-CONTRACT(02#5.4)
def clean_activity_id(value: object) -> str:
    """Boşlukları siler; sayı olarak girilmiş kimliği metne çevirir; IRI'ye uymayan karakter -> ValueError."""
    if _is_blank(value):
        raise ValueError("Activity ID is empty.")
    if isinstance(value, bool):
        raise ValueError(f"Cannot read {_show(value)} as an Activity ID.")
    if isinstance(value, float) and value.is_integer():
        text = str(int(value))          # Excel 1020'yi 1020.0 olarak verebilir
    else:
        text = str(value)
    text = re.sub(r"\s+", "", text)
    if not _ACTIVITY_ID_RE.match(text):
        raise ValueError(
            f"Activity ID {_show(value)} contains characters other than letters A-Z, digits, '_', '-' and '.'."
        )
    return text
