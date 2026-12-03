# SQC-FILE
# module:   reader
# owner:    aysu            second: esra
# story:    S1
# contract: 02#5.4 make_template
# depends:  reader.template
# status:   wip
"""Boş girdi şablonunu yazar: `python -m reader.make_template <çıktı.xlsx>`.

Planlama mühendisi programı P6 ya da MS Project'ten bu şablona aktarır. Şablonda üç sayfa ve
19 başlık vardır; başlıklar `reader.template.COLUMNS`'tan gelir, böylece reader'ın aradığı başlıklarla
aynıdır. Veri satırı yazılmaz. Var olan bir dosyanın üzerine yazılmaz. Mesajlar İngilizcedir (K-006).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter

from reader.template import COLUMNS, SHEETS


def write_empty_template(path: Path) -> Path:
    """Üç sayfayı ve 19 başlığı `path`'e yazar; dosya varsa `FileExistsError` atar."""
    path = Path(path)
    if path.exists():
        raise FileExistsError(f"{path} already exists; choose another file name.")
    workbook = Workbook()
    workbook.remove(workbook.active)
    for sheet in SHEETS:
        ws = workbook.create_sheet(sheet)
        headers = [c.header for c in COLUMNS if c.sheet == sheet]
        ws.append(headers)
        for index, header in enumerate(headers, start=1):
            ws.cell(row=1, column=index).font = Font(bold=True)
            ws.column_dimensions[get_column_letter(index)].width = max(14, len(header) + 4)
        ws.freeze_panes = "A2"
    workbook.save(path)
    return path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m reader.make_template",
        description="Write an empty programme template with the three sheets and 19 required columns.",
    )
    parser.add_argument("output", type=Path, help="path of the .xlsx file to create")
    args = parser.parse_args(argv)

    if args.output.suffix.lower() != ".xlsx":
        print(f"Error: {args.output} must end with .xlsx.", file=sys.stderr)
        return 2
    try:
        path = write_empty_template(args.output)
    except (FileExistsError, FileNotFoundError, PermissionError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    print(f"Template written: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
