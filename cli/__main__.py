# SQC-FILE
# module:   cli
# owner:    esra            second: arda
# story:    S2, S7
# contract: 02#5.6 select_workbooks, main
# depends:  reader.read, reader.errors, graph.audit, report.writer (cli._stubs until available)
# status:   wip
"""Tek Excel dosyasını denetler ve rapor yolunu komut satırına yazar."""

import argparse
import sys
from pathlib import Path

from graph.audit import audit_programme
from reader.errors import TemplateError
from reader.read import read_programme

# Arda’nın yazıcısı main dalına girene kadar aynı imzalı geçici yazıcı kullanılır.
try:
    from report.writer import write_report
except ModuleNotFoundError as error:
    if error.name != "report.writer":
        raise
    from cli._stubs import write_report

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
        description="Audit an Excel schedule workbook and write an Excel report."
    )
    parser.add_argument(
        "path", type=Path, help="An .xlsx workbook or a folder of workbooks"
    )
    parser.add_argument(
        "--out", type=Path, metavar="FOLDER", help="report folder (default: audit_reports beside the input)"
    )
    args = parser.parse_args(argv)
    try:
        workbooks = select_workbooks(args.path)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    if args.path.is_file():
        workbook = workbooks[0]
        out_dir = args.out if args.out is not None else workbook.parent / "audit_reports"
        try:
            project = read_programme(workbook)
            report = audit_programme(project)
            report_path = write_report(report, out_dir / f"{workbook.stem}_audit.xlsx")
        except (TemplateError, OSError, ValueError) as error:
            print(error, file=sys.stderr)
            return 1
        print(report_path)
        return 0

    for workbook in workbooks:
        print(workbook)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
