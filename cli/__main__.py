# SQC-FILE
# module:   cli
# owner:    esra            second: arda
# story:    S2, S7
# contract: 02#5.6 select_workbooks, main
# depends:  reader.read.read_programme, reader.errors.TemplateError
# status:   wip
"""Select Excel workbooks for a schedule quality audit."""

import argparse
import sys
from pathlib import Path

from reader.errors import TemplateError
from reader.read import read_programme

# SQC-CONTRACT(02#5.6)
def select_workbooks(path: Path) -> list[Path]:
    if path.is_file():
        if path.suffix.lower() != ".xlsx" or path.name.startswith("~$"):
            raise ValueError(f"Expected an Excel .xlsx workbook: {path}")
        return [path]

    if not path.is_dir():
        raise ValueError(f"Input path does not exist: {path}")

    workbooks = sorted(
        entry
        for entry in path.iterdir()
        if entry.is_file()
        and entry.suffix.lower() == ".xlsx"
        and not entry.name.startswith("~$")
    )
    if not workbooks:
        raise ValueError(f"No .xlsx workbooks found in: {path}")
    return workbooks

# SQC-CONTRACT(02#5.6)
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="List the Excel workbooks selected for a schedule quality audit."
    )
    parser.add_argument(
        "path", type=Path, help="An .xlsx workbook or a folder of workbooks"
    )
    args = parser.parse_args(argv)
    try:
        workbooks = select_workbooks(args.path)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    if args.path.is_file():
        try:
            read_programme(workbooks[0])
        except TemplateError as error:
            print(error, file=sys.stderr)
            return 1

    for workbook in workbooks:
        print(workbook)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
