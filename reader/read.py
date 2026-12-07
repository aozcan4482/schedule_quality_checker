# SQC-FILE
# module:   reader
# owner:    aysu            second: esra
# story:    S1, S2
# contract: 02#5.4 read_programme
# depends:  graph.models
# status:   wip
"""Excel şablonunu okuyup `graph.models.Project` üretir.

İki aşama vardır (02 bölüm 5.4):
1. Sayfalar ve başlıklar kontrol edilir. Bir sorun varsa hepsi birden bildirilir; hiçbir satır okunmaz.
2. Satırlar okunur ve her hücre `reader.clean` ile temizlenir. Okunamayan hücreler toplanır; en az biri
   varsa bütün liste bildirilir. Kısmi bir `Project` dönmez (K-010).

Başlıklar `reader.template.COLUMNS`'tan gelir; başlık eşleme büyük/küçük harfe ve boşluklara duyarsızdır
(`template.header_key`). Dosya yalnızca okunur: reader dosyaya yazmaz ve ağa çıkmaz.
"""

from __future__ import annotations

import zipfile
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path

from openpyxl import load_workbook
from openpyxl.utils.exceptions import InvalidFileException

from graph.models import Activity, Project, Relationship
from reader import clean
from reader.errors import FILE_ERROR_SHEET, CellError, TemplateError
from reader.template import COLUMNS, SHEETS, Column, header_key

PROJECT_SHEET, ACTIVITIES_SHEET, RELATIONSHIPS_SHEET = SHEETS


# --- 1. aşama: sayfalar ve başlıklar -----------------------------------------------------------

@dataclass(frozen=True)
class _Located:
    """Bir sütunun dosyada nerede bulunduğu: başlığın dosyadaki yazımı ve konumu."""

    column: Column
    header: str     # dosyadaki başlık metni (hata mesajlarında bu gösterilir)
    index: int      # Activities/Relationships: sütun sırası (0'dan); Project dikey biçim: satır sırası


def _sheet_columns(sheet: str) -> tuple[Column, ...]:
    return tuple(c for c in COLUMNS if c.sheet == sheet)


def _lookup(sheet: str) -> dict[str, Column]:
    """Başlık anahtarı -> sütun; ana başlık ve diğer yazımların hepsi."""
    table: dict[str, Column] = {}
    for column in _sheet_columns(sheet):
        for text in (column.header, *column.aliases):
            table[header_key(text)] = column
    return table


def _is_blank(value: object) -> bool:
    return value is None or (isinstance(value, str) and value.strip() == "")


def _locate(
    sheet: str, headers: Sequence[tuple[int, object]], header_row_of: Callable[[int], int]
) -> tuple[dict[str, _Located], list[tuple[str, str]], list[CellError]]:
    """Başlıkları sütunlara eşler; eksik başlıkları ve aynı alana giden iki başlığı bulur.

    `headers` (konum, hücre değeri) çiftleridir. Tanınmayan başlıklar yok sayılır (fazladan sütun serbesttir).
    """
    table = _lookup(sheet)
    found: dict[str, _Located] = {}
    errors: list[CellError] = []
    for index, value in headers:
        if _is_blank(value):
            continue
        column = table.get(header_key(value))
        if column is None:
            continue
        text = str(value).strip()
        if column.field in found:
            first = found[column.field].header
            errors.append(CellError(
                sheet, header_row_of(index), text, text,
                f"Columns '{first}' and '{text}' both mean '{column.header}'; keep only one of them.",
            ))
            continue
        found[column.field] = _Located(column, text, index)
    missing = [(sheet, c.header) for c in _sheet_columns(sheet) if c.required and c.field not in found]
    return found, missing, errors


def _row_of_top_header(index: int) -> int:
    """Başlık 1. satırdadır (Activities, Relationships, yatay Project)."""
    return 1


def _row_of_vertical_header(index: int) -> int:
    """Dikey Project sayfasında her başlık kendi satırındadır."""
    return index + 1


def _project_layout(rows: list[tuple[object, ...]]) -> str:
    """Project sayfası yatay mı (1. satır başlık, 2. satır değer) dikey mi (A başlık, B değer)?

    TEMPLATE.md bölüm 2.1: A1 bir Project başlığıysa ve B1 değilse dikey; diğer her durumda yatay.
    """
    table = _lookup(PROJECT_SHEET)

    def is_header(value: object) -> bool:
        return not _is_blank(value) and header_key(value) in table

    first = rows[0] if rows else ()
    a1 = first[0] if len(first) > 0 else None
    b1 = first[1] if len(first) > 1 else None
    return "vertical" if is_header(a1) and not is_header(b1) else "horizontal"


# --- 2. aşama: hücreler ------------------------------------------------------------------------

def _text(value: object) -> str:
    """Zorunlu metin (aktivite ve proje adı)."""
    if _is_blank(value):
        raise ValueError("Value is empty.")
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value).strip()


def _optional_text(value: object) -> str | None:
    return None if _is_blank(value) else _text(value)


def _required_date(value: object):
    result = clean.parse_date(value)
    if result is None:
        raise ValueError("Date is empty.")
    return result


def _lag(value: object) -> float:
    result = clean.parse_number(value)
    return 0.0 if result is None else result


# Alan -> temizleme fonksiyonu. Her kural clean.py'dedir; burada yalnızca hangi alana hangisinin uygulandığı durur.
_CLEANERS: dict[str, dict[str, Callable[[object], object]]] = {
    PROJECT_SHEET: {
        "name": _text,
        "data_date": _required_date,
    },
    ACTIVITIES_SHEET: {
        "id": clean.clean_activity_id,
        "name": _text,
        "activity_type": clean.normalise_type,
        "status": clean.normalise_status,
        "duration": clean.parse_duration,
        "start": clean.parse_date,
        "finish": clean.parse_date,
        "actual_start": clean.parse_date,
        "actual_finish": clean.parse_date,
        "total_float": clean.parse_number,
        "constraint_type": clean.normalise_constraint,
        "baseline_finish": clean.parse_date,
        "resource": _optional_text,
    },
    RELATIONSHIPS_SHEET: {
        "predecessor": clean.clean_activity_id,
        "successor": clean.clean_activity_id,
        "relationship_type": clean.normalise_relationship_type,
        "lag": _lag,
    },
}


def _show(value: object) -> str:
    return "" if value is None else str(value)


def _clean_row(
    sheet: str, row_number: int, cells: dict[str, tuple[str, object]], errors: list[CellError]
) -> dict[str, object] | None:
    """Bir satırın hücrelerini temizler. `cells`: alan -> (dosyadaki başlık, hücre değeri).

    Okunamayan her hücre `errors`'a eklenir; satırda hata varsa None döner.
    """
    values: dict[str, object] = {}
    ok = True
    for field, (header, raw) in cells.items():
        try:
            values[field] = _CLEANERS[sheet][field](raw)
        except ValueError as exc:
            errors.append(CellError(sheet, row_number, header, _show(raw), str(exc)))
            ok = False
    return values if ok else None


def _data_rows(rows: list[tuple[object, ...]]):
    """Başlıktan sonraki satırlar, Excel satır numarasıyla; tamamen boş satırlar atlanır."""
    for offset, row in enumerate(rows[1:], start=2):
        if all(_is_blank(v) for v in row):
            continue
        yield offset, row


def _cell(row: tuple[object, ...], index: int) -> object:
    return row[index] if index < len(row) else None


# --- Okuma -------------------------------------------------------------------------------------

def _load(path: Path) -> dict[str, list[tuple[object, ...]]]:
    """Çalışma kitabını salt okunur açar ve şablon sayfalarının satırlarını döndürür.

    Sayfa adı büyük/küçük harfe ve boşluklara duyarsız eşlenir.
    """
    try:
        workbook = load_workbook(path, read_only=True, data_only=True)
    except (zipfile.BadZipFile, InvalidFileException, KeyError) as exc:
        # Boş, bozuk ya da adı .xlsx yapılmış başka bir dosya (TEST_PLAN bölüm 5, madde 7): ham hata yerine
        # kullanıcıya ne yapacağını söyleyen bir TemplateError (S2, K-010).
        raise TemplateError(cell_errors=[CellError(
            FILE_ERROR_SHEET, 0, "", path.name,
            f"{path.name} is not a readable Excel workbook (.xlsx); open it in Excel and save it again as .xlsx.",
        )]) from exc
    try:
        by_key = {header_key(name): name for name in workbook.sheetnames}
        result: dict[str, list[tuple[object, ...]]] = {}
        for sheet in SHEETS:
            actual = by_key.get(header_key(sheet))
            if actual is not None:
                result[sheet] = [tuple(r) for r in workbook[actual].iter_rows(values_only=True)]
        return result
    finally:
        workbook.close()


# SQC-CONTRACT(02#5.4)
def read_programme(path: Path) -> Project:
    """Şablonu okur ve `Project` döndürür; şablonda bir sorun varsa `TemplateError` atar."""
    sheets = _load(Path(path))

    # 1. aşama: sayfalar ve başlıklar
    missing_sheets = [s for s in SHEETS if s not in sheets]
    missing_columns: list[tuple[str, str]] = []
    header_errors: list[CellError] = []
    located: dict[str, dict[str, _Located]] = {}

    project_rows = sheets.get(PROJECT_SHEET, [])
    layout = _project_layout(project_rows) if PROJECT_SHEET in sheets else "horizontal"
    for sheet, rows in sheets.items():
        if sheet == PROJECT_SHEET and layout == "vertical":
            headers = [(i, r[0] if r else None) for i, r in enumerate(rows)]
            found, missing, errors = _locate(sheet, headers, _row_of_vertical_header)
        else:
            headers = list(enumerate(rows[0])) if rows else []
            found, missing, errors = _locate(sheet, headers, _row_of_top_header)
        located[sheet] = found
        missing_columns += missing
        header_errors += errors

    if missing_sheets or missing_columns or header_errors:
        raise TemplateError(missing_sheets, missing_columns, header_errors)

    # 2. aşama: hücreler
    errors: list[CellError] = []

    if layout == "vertical":
        # Dikey biçimde her değer kendi satırındadır (B sütunu); hata o satırla bildirilsin diye tek tek temizlenir.
        project_values = {}
        for field, loc in located[PROJECT_SHEET].items():
            cell = (loc.header, _cell(project_rows[loc.index], 1))
            single = _clean_row(PROJECT_SHEET, loc.index + 1, {field: cell}, errors)
            if single:
                project_values.update(single)
    else:
        value_row = project_rows[1] if len(project_rows) > 1 else ()
        cells = {f: (loc.header, _cell(value_row, loc.index)) for f, loc in located[PROJECT_SHEET].items()}
        project_values = _clean_row(PROJECT_SHEET, 2, cells, errors) or {}

    activities: list[Activity] = []
    seen_ids: set[str] = set()
    for row_number, row in _data_rows(sheets[ACTIVITIES_SHEET]):
        cells = {f: (loc.header, _cell(row, loc.index)) for f, loc in located[ACTIVITIES_SHEET].items()}
        values = _clean_row(ACTIVITIES_SHEET, row_number, cells, errors)
        if values is None:
            # Kimlik okunabildiyse ilişkiler onu yine de bulabilsin; sahte "bulunamadı" hatası çıkmasın.
            try:
                seen_ids.add(clean.clean_activity_id(cells["id"][1]))
            except ValueError:
                pass
            continue
        if values["id"] in seen_ids:
            header, raw = cells["id"]
            errors.append(CellError(
                ACTIVITIES_SHEET, row_number, header, _show(raw),
                f"Activity ID '{values['id']}' appears more than once.",
            ))
            continue
        seen_ids.add(values["id"])
        activities.append(Activity(**values))

    relationships: list[Relationship] = []
    for row_number, row in _data_rows(sheets[RELATIONSHIPS_SHEET]):
        cells = {f: (loc.header, _cell(row, loc.index)) for f, loc in located[RELATIONSHIPS_SHEET].items()}
        values = _clean_row(RELATIONSHIPS_SHEET, row_number, cells, errors)
        if values is None:
            continue
        unknown = False
        for field in ("predecessor", "successor"):
            if values[field] not in seen_ids:
                header, raw = cells[field]
                errors.append(CellError(
                    RELATIONSHIPS_SHEET, row_number, header, _show(raw),
                    f"Activity ID '{values[field]}' is not on the {ACTIVITIES_SHEET} sheet.",
                ))
                unknown = True
        if not unknown:
            relationships.append(Relationship(**values))

    if errors:
        raise TemplateError(cell_errors=errors)

    return Project(
        name=project_values["name"],
        data_date=project_values["data_date"],
        activities=activities,
        relationships=relationships,
    )
