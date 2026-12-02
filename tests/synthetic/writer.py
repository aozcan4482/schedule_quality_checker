# SQC-FILE
# module:   tests.synthetic
# owner:    mehmet          second: ardac
# story:    S1, S2, S7
# contract: 02#5.7 write_template
# depends:  graph.models, reader.template
# status:   wip
"""Sentetik bir `Project`'i girdi şablonu olarak Excel'e yazar (MMS-2, DESIGN bölüm 7).

Kurallar:
    - Sayfalar `reader.template.SHEETS` sırasıyla, sütunlar `reader.template.COLUMNS` sırasıyla yazılır.
      Başlık metni burada yazılmaz: `header_style="default"` -> `Column.header`, `"aliases"` -> `aliases[0]`.
    - Project sayfası yataydır: 1. satır başlık, 2. satır değer.
    - Tarihler Excel tarihi olarak yazılır; `None` boş hücre olur. Lag her zaman sayı olarak yazılır (0 dahil).
    - `drop_columns` verilen (sayfa, başlık) sütunlarını yazmaz. Okuma sırasında `TemplateError` beklenir;
      bu fonksiyon hatayı kendisi atmaz, çünkü sınanan şey reader'dır.

Dosyalar yalnızca testlerin `tmp_path`'ine yazılır; `tests/data/`'ya `.xlsx` konmaz.
"""

from __future__ import annotations

from collections.abc import Iterable
from datetime import date
from pathlib import Path

from openpyxl import Workbook

from graph.models import Project
from reader.template import COLUMNS, SHEETS, Column

PROJECT_SHEET, ACTIVITIES_SHEET, RELATIONSHIPS_SHEET = SHEETS

HEADER_STYLES = ("default", "aliases")
DATE_FORMAT = "yyyy-mm-dd"


def _header(column: Column, header_style: str) -> str:
    return column.header if header_style == "default" else column.aliases[0]


def _check_drop_columns(drop_columns: Iterable[tuple[str, str]]) -> set[tuple[str, str]]:
    """`drop_columns` (sayfa, varsayılan başlık) çiftleridir; şablonda olmayan bir çift `ValueError` verir."""
    known = {(c.sheet, c.header) for c in COLUMNS}
    dropped = {(sheet, header) for sheet, header in drop_columns}
    unknown = sorted(dropped - known)
    if unknown:
        raise ValueError(f"Unknown template columns: {unknown}")
    return dropped


def _write_cell(sheet, row: int, col: int, value: object) -> None:
    if value is None:
        return
    cell = sheet.cell(row=row, column=col, value=value)
    if isinstance(value, date):
        cell.number_format = DATE_FORMAT


# SQC-CONTRACT(02#5.7)
def write_template(
    project: Project,
    path: Path,
    *,
    header_style: str = "default",
    drop_columns: Iterable[tuple[str, str]] = (),
) -> Path:
    """`project`'i `path`'e şablon olarak yazar ve `path`'i döndürür.

    `drop_columns`: yazılmayacak sütunlar, `(sayfa, varsayılan başlık)` biçiminde,
    ör. `[("Relationships", "Predecessor")]`. `header_style="aliases"` olsa da varsayılan başlıkla verilir.
    """
    if header_style not in HEADER_STYLES:
        raise ValueError(f"header_style must be one of {HEADER_STYLES}, not {header_style!r}")
    dropped = _check_drop_columns(drop_columns)

    rows_by_sheet: dict[str, list[object]] = {
        PROJECT_SHEET: [project],
        ACTIVITIES_SHEET: list(project.activities),
        RELATIONSHIPS_SHEET: list(project.relationships),
    }

    workbook = Workbook()
    workbook.remove(workbook.active)
    for sheet_name in SHEETS:
        sheet = workbook.create_sheet(sheet_name)
        columns = [c for c in COLUMNS if c.sheet == sheet_name and (c.sheet, c.header) not in dropped]
        for col, column in enumerate(columns, start=1):
            sheet.cell(row=1, column=col, value=_header(column, header_style))
        for row, item in enumerate(rows_by_sheet[sheet_name], start=2):
            for col, column in enumerate(columns, start=1):
                _write_cell(sheet, row, col, getattr(item, column.field))

    path = Path(path)
    workbook.save(path)
    return path
