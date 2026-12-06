# SQC-FILE
# module:   report
# owner:    arda            second: aysu
# story:    S6, S1
# contract: 02#5.5 write_report, 02#6.2
# depends:  graph.audit.SHAPES_FILES, graph.audit.INDEX_CHECKS, graph.models.AuditReport, graph.metrics (PASS/FAIL/NOT_APPLICABLE),
#           graph.validator.load_shapes_graph, graph.validator.load_check_definitions (02#5.3)
# status:   stable
"""Excel audit raporu: Summary, Findings ve Method sayfalarını yazar.

Kim kullanır?
    Esra'nın CLI'ı (cli/): her dosyanın denetiminden sonra son adım olarak
    `write_report(report, out_path, shapes_files)` çağırır ve dönen yolu ekrana basar.

Proposal'daki yeri:
    Aktivite modelinin 7. adımı ("the report writer produces the Excel report").
    Story S6: proje yöneticisi Summary sayfasında her kontrolün değerini, eşiğini ve
    Pass / Fail / Not Applicable sonucunu görür. Story S1: okunan aktivite ve ilişki
    sayıları Summary'nin üstünde görünür.

Ne yapmaz?
    Hiçbir oranı, eşiği ya da sonucu hesaplamaz (03 bölüm 5). `graph.audit`'in döndürdüğü
    AuditReport'u olduğu gibi sayfalara döker; `CheckResult.status` metni değişmeden yazılır.
    Girdi dosyasına dokunmaz; raporda girdi dosyasının yolu ya da bilgisayar kullanıcı adı
    bulunmaz, kural dosyalarının yalnızca adları yazılır.

Sayfalar (02 bölüm 6.2):
    Summary   proje yöneticisi için: kontrol başına değer, eşik, sonuç (S6, ARD-2)
    Findings  planlama mühendisi için: her bulgu bir satır, yükleniciye gönderilebilir (D8, ARD-4)
    Method    her kontrolün eşiği, karşılaştırması ve sayım kuralı, kural dosyasından (S5, ARD-4)
"""

from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path
from threading import Lock
from typing import Iterable

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.worksheet import Worksheet

from graph.audit import INDEX_CHECKS, SHAPES_FILES
from graph.metrics import FAIL, NOT_APPLICABLE, PASS
from graph.models import AuditReport, Check, CheckResult, Finding, Project
from graph.validator import load_check_definitions, load_shapes_graph

# SQC-CONTRACT(02#5.5): sayfa adları ve sırası sabittir (02 bölüm 6.2).
SHEET_NAMES: tuple[str, str, str] = ("Summary", "Findings", "Method")

SUMMARY_HEADERS: tuple[str, ...] = ("Check", "Name", "Value", "Threshold", "Result", "Offending", "Applicable")
FINDINGS_HEADERS: tuple[str, ...] = ("Check", "Name", "Target type", "Target", "Measured value", "Message")
METHOD_HEADERS: tuple[str, ...] = ("Check", "Name", "Threshold", "Comparison", "Counting rule")

TARGET_ACTIVITY = "Activity"
TARGET_RELATIONSHIP = "Relationship"

# Method sayfasının sabit notu (01 bölüm 5: araç programı yeniden hesaplamaz; proposal'ın risk planı:
# "state in the method sheet that values are taken as exported").
METHOD_NOTE = (
    "Values are taken as exported from the planning software. The programme was not recalculated "
    "(no CPM); dates, total float and durations are used as they appear in the template."
)

# Finding.target_id bir ilişkiyi "relationship_<n>" olarak gösterir (02 bölüm 5.1).
_RELATIONSHIP_ID = re.compile(r"relationship_(\d+)")

# RDFLib'in SPARQL ayrıştırıcısı aynı anda birden fazla thread'den çağrılınca hata verebiliyor (Esra'nın
# klasör modundaki _AUDIT_LOCK notu). Klasör modunda write_report paralel çağrılır; Method sayfası için
# kural tanımlarını okuyan SPARQL sorgusu bu kilitle tek tek çalışır. Kilit veri tutmaz (03 bölüm 5).
_RULES_LOCK = Lock()

# Sonuç hücresinin rengi yalnızca okumayı kolaylaştırır; metin her zaman yazılır (arda.md tasarım notları).
# Sonuç metinleri graph/metrics.py'deki sabitlerden gelir, burada elle yazılmaz (02 bölüm 3).
_RESULT_FILLS: dict[str, PatternFill] = {
    PASS: PatternFill("solid", fgColor="C6EFCE"),
    FAIL: PatternFill("solid", fgColor="FFC7CE"),
    NOT_APPLICABLE: PatternFill("solid", fgColor="D9D9D9"),
}

_BOLD = Font(bold=True)
_TITLE = Font(bold=True, size=14)


# SQC-CONTRACT(02#5.5)
def write_report(
    report: AuditReport,
    out_path: Path,
    shapes_files: Iterable[str | Path] = SHAPES_FILES,
) -> Path:
    """AuditReport'u bir Excel çalışma kitabına yazar ve dosyanın yolunu döndürür.

    Klasör yoksa oluşturulur, dosya varsa üzerine yazılır (02 bölüm 5.5). `shapes_files`,
    denetimde kullanılan kural dosyalarıdır; CLI `--shapes` ile kopya verirse aynı liste gelir.
    """
    out_path = Path(out_path)
    rules_files = [Path(p) for p in shapes_files]
    # Kural tanımları önce okunur: kural dosyası okunamazsa hata, yarım bir rapor yazılmadan çıkar.
    definitions = _load_definitions(rules_files)

    workbook = Workbook()
    summary = workbook.active
    summary.title = SHEET_NAMES[0]
    _write_summary(summary, report, rules_files)
    _write_findings(workbook.create_sheet(SHEET_NAMES[1]), report)
    _write_method(workbook.create_sheet(SHEET_NAMES[2]), report, definitions)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    workbook.save(out_path)
    return out_path


def _write_summary(sheet: Worksheet, report: AuditReport, rules_files: list[Path]) -> None:
    """Summary sayfası (02 bölüm 6.2): üstte programın kimliği, altında kontrol başına bir satır."""
    project = report.project
    _put(sheet, 1, 1, "Schedule Quality Checker - Audit summary").font = _TITLE

    # S1: okunan aktivite ve ilişki sayıları raporda görünür.
    details: list[tuple[str, object]] = [
        ("Project", project.name),
        ("Data date", project.data_date),
        ("Activities", len(project.activities)),
        ("Relationships", len(project.relationships)),
        # Yalnızca dosya adları: tam yol bilgisayarın klasör yapısını ve kullanıcı adını gösterebilir.
        ("Rules files", ", ".join(path.name for path in rules_files)),
        ("Generated", datetime.now().replace(microsecond=0)),
    ]
    row = 3
    for label, value in details:
        _put(sheet, row, 1, label).font = _BOLD
        cell = _put(sheet, row, 2, value)
        if label == "Data date":
            cell.number_format = "yyyy-mm-dd"
        elif label == "Generated":
            cell.number_format = "yyyy-mm-dd hh:mm"
        row += 1

    header_row = row + 1
    for column, header in enumerate(SUMMARY_HEADERS, start=1):
        _put(sheet, header_row, column, header).font = _BOLD

    # graph.audit on iki kontrolü numara sırasıyla döndürür (02 bölüm 5.2); sıra yine de burada sabitlenir.
    for offset, number in enumerate(sorted(report.check_results), start=1):
        _write_summary_row(sheet, header_row + offset, report.check_results[number])

    sheet.freeze_panes = sheet.cell(row=header_row + 1, column=1)
    _set_widths(sheet, (10, 34, 12, 14, 16, 11, 12))


def _write_summary_row(sheet: Worksheet, row: int, result: CheckResult) -> None:
    """Bir kontrolün satırı. Değer ve eşik sayı olarak kalır; görünümü hücre biçimi belirler."""
    value_format, threshold_format = _number_formats(result.check_number, result.comparison)

    _put(sheet, row, 1, result.check_number)
    _put(sheet, row, 2, result.check_name)
    # None: değer hesaplanamadı (ör. baseline yok, kontrol 11 ve 14). Hücre boş kalır; 0 yazılmaz.
    value = _put(sheet, row, 3, result.measured_value)
    value.number_format = value_format
    threshold = _put(sheet, row, 4, result.threshold)
    threshold.number_format = threshold_format
    status = _put(sheet, row, 5, result.status)
    fill = _RESULT_FILLS.get(result.status)
    if fill is not None:
        status.fill = fill
    _put(sheet, row, 6, result.offending_count)
    _put(sheet, row, 7, result.total_applicable)


def _number_formats(check_number: int, comparison: str) -> tuple[str, str]:
    """Kontrol 1–11 yüzde (5.0 = %5), indeks kontrolleri (BEI) düz sayıdır.

    Hangi kontrolün indeks olduğu graph.audit.INDEX_CHECKS'ten gelir; koda 14 yazılmaz.
    Değer 100'e bölünmez: hücredeki sayı CheckResult'taki sayının aynısıdır, yalnızca biçimi "%" gösterir.
    """
    prefix = f'"{comparison} "' if comparison else ""
    if check_number in INDEX_CHECKS:
        return "0.00", f"{prefix}0.00"
    return '0.0"%"', f'{prefix}0.0"%"'


def _write_findings(sheet: Worksheet, report: AuditReport) -> None:
    """Findings sayfası: her bulgu bir satır, graph.audit'in sırasıyla (kontrol numarası, hedef).

    Planlama mühendisi bu sayfayı yükleniciye yorum olarak gönderir; her satır kuralına (Check, Name)
    ve aktivitesine ya da bağlantısına (Target) kadar izlenir (D8). Bulgu yoksa yalnızca başlık satırı kalır.
    """
    for column, header in enumerate(FINDINGS_HEADERS, start=1):
        _put(sheet, 1, column, header).font = _BOLD

    activity_names = {activity.id: activity.name for activity in report.project.activities}
    for row, finding in enumerate(report.findings, start=2):
        result = report.check_results.get(finding.check_number)
        target_type, target = _describe_target(finding, report.project, activity_names)
        _put(sheet, row, 1, finding.check_number)
        _put(sheet, row, 2, result.check_name if result is not None else None)
        _put(sheet, row, 3, target_type)
        _put(sheet, row, 4, target)
        _put(sheet, row, 5, _as_number_if_possible(finding.measured_value))
        _put(sheet, row, 6, finding.message).alignment = Alignment(wrap_text=True, vertical="top")

    sheet.freeze_panes = "A2"
    _set_widths(sheet, (8, 30, 13, 40, 16, 80))


def _describe_target(finding: Finding, project: Project, activity_names: dict[str, str]) -> tuple[str, str]:
    """Bulgunun hedefini okunur hâle getirir (02 bölüm 5.1 ve 6.2).

    Aktivite:  "A1020 - Excavation"            (Activity ID ve adı)
    İlişki:    "A1010 → A1020 (FS, -2)"        (predecessor → successor (tür, lag)); n'inci ilişki
               report.project.relationships[n - 1]'dir, çünkü mapper IRI'yi listedeki sıradan üretir.
    """
    match = _RELATIONSHIP_ID.fullmatch(finding.target_id)
    if match is not None:
        index = int(match.group(1))
        if 1 <= index <= len(project.relationships):
            rel = project.relationships[index - 1]
            return TARGET_RELATIONSHIP, (
                f"{rel.predecessor} → {rel.successor} ({rel.relationship_type}, {rel.lag:g})"
            )
        return TARGET_RELATIONSHIP, finding.target_id
    name = activity_names.get(finding.target_id)
    if name:
        return TARGET_ACTIVITY, f"{finding.target_id} - {name}"
    return TARGET_ACTIVITY, finding.target_id


def _as_number_if_possible(value: str | None) -> object:
    """Bulgunun ölçülen değeri metin olarak gelir ("68.0", "-2.0", "Must Start On").

    Sayıysa sayı olarak yazılır ki Excel'de sıralanıp filtrelenebilsin; değeri değişmez. Değilse metin kalır.
    """
    if value is None:
        return None
    try:
        return float(value)
    except ValueError:
        return value


def _write_method(sheet: Worksheet, report: AuditReport, definitions: list[Check]) -> None:
    """Method sayfası: her kontrolün eşiği, karşılaştırması ve sayım kuralı (02 bölüm 6.2).

    Eşik ve sayım kuralı kural dosyalarından okunur (load_check_definitions, 02 bölüm 5.3); --shapes ile
    verilen bir kopyadaki eşik burada görünür (S5). Karşılaştırma (<= / >=) CheckResult.comparison'dan gelir,
    çünkü Check sınıfı onu taşımaz (02 bölüm 5.3). Kural dosyasında eksik bir alan boş hücre olarak kalır.
    """
    for column, header in enumerate(METHOD_HEADERS, start=1):
        _put(sheet, 1, column, header).font = _BOLD

    row = 1
    for check in sorted(definitions, key=lambda item: item.number):
        row += 1
        result = report.check_results.get(check.number)
        comparison = result.comparison if result is not None else ""
        value_format, _ = _number_formats(check.number, "")
        _put(sheet, row, 1, check.number)
        _put(sheet, row, 2, check.name)
        _put(sheet, row, 3, check.threshold).number_format = value_format
        _put(sheet, row, 4, comparison or None)
        # SQC-TODO(ardac): kontrol 6 ve 8'in sayım kuralı metni "44 working days" diyor; bir kopyada
        # sh:maxInclusive değişirse metin eski sınırı göstermeye devam eder (gün sınırı 02#5.3'te okunamıyor).
        _put(sheet, row, 5, check.counting_rule or None).alignment = Alignment(wrap_text=True, vertical="top")

    row += 2
    _put(sheet, row, 1, "Note").font = _BOLD
    _put(sheet, row, 2, METHOD_NOTE)
    row += 1
    _put(sheet, row, 1, "Data date").font = _BOLD
    _put(sheet, row, 2, report.project.data_date).number_format = "yyyy-mm-dd"

    sheet.freeze_panes = "A2"
    _set_widths(sheet, (10, 34, 12, 12, 90))


def _load_definitions(rules_files: list[Path]) -> list[Check]:
    """Kural dosyalarındaki on iki kontrolün tanımı (numara, ad, eşik, sayım kuralı); 02 bölüm 5.3.

    Var olmayan bir yol RDFLib'e verilirse onu bir URL sanıp açmaya çalışır; araç ağa çıkmaz (01 bölüm 5).
    Bu yüzden dosyalar önce denetlenir; mesaj graph.audit'teki kural dosyası hatasıyla aynı biçimdedir.
    """
    missing = [str(path) for path in rules_files if not path.is_file()]
    if missing:
        raise FileNotFoundError(f"Rules file not found: {', '.join(missing)}")
    with _RULES_LOCK:
        return load_check_definitions(load_shapes_graph(rules_files))


def _put(sheet: Worksheet, row: int, column: int, value: object):
    """Hücreye değeri yazar. "=" ile başlayan metin formül olarak değil, düz metin olarak kalır.

    Aktivite adı gibi yükleniciden gelen bir metin "=" ile başlayabilir; openpyxl onu formül sanar.
    Rapor formül ve dış bağlantı içermez (02 bölüm 6.2).
    """
    cell = sheet.cell(row=row, column=column, value=value)
    if isinstance(value, str) and value.startswith("="):
        cell.data_type = "s"
    return cell


def _set_widths(sheet: Worksheet, widths: tuple[int, ...]) -> None:
    for index, width in enumerate(widths, start=1):
        sheet.column_dimensions[sheet.cell(row=1, column=index).column_letter].width = width
