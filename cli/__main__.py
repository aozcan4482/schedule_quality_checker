# SQC-FILE
# module:   cli
# owner:    esra            second: arda
# story:    S2, S5, S7
# contract: 02#5.6 select_workbooks, main
# depends:  reader.read, reader.errors, graph.audit, graph.models, report.writer, cli.summary (02#5.6)
# status:   wip
"""Tek Excel dosyasını veya bir klasörü denetler ve rapor yollarını gösterir."""

import argparse
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import repeat
from pathlib import Path
from threading import Lock

from cli.summary import FolderRow, write_folder_summary
from graph.audit import SHAPES_FILES, audit_programme
from graph.models import AuditReport
from reader.errors import TemplateError
from reader.read import read_programme
from report.writer import write_report

_AUDIT_LOCK = Lock()


# SQC-CONTRACT(02#5.6)
def select_workbooks(path: Path) -> list[Path]:
    if path.is_file():
        if path.suffix.lower() != ".xlsx" or path.name.startswith("~$"):
            raise ValueError(f"Expected an Excel .xlsx workbook: {path}")
        return [path]

    if not path.is_dir():
        raise ValueError(f"Input path does not exist: {path}")

    workbooks = sorted(
        (
            entry for entry in path.iterdir()
            if entry.is_file() and entry.suffix.lower() == ".xlsx" and not entry.name.startswith("~$")
        ),
        key=lambda entry: entry.name,
    )
    if not workbooks:
        raise ValueError(f"No .xlsx workbooks found in: {path}")
    return workbooks


def _audit_workbook(
    workbook: Path, report_path: Path, shapes_files: tuple[Path, ...]
) -> tuple[AuditReport, Path]:
    """Okuyucu, denetim ve rapor sözleşmelerini tek dosya için sırayla çağırır."""
    project = read_programme(workbook)
    # RDFLib ve pySHACL içindeki SPARQL ayrıştırıcısı eşzamanlı çağrılarda hata verebiliyor.
    with _AUDIT_LOCK:
        report = audit_programme(project, shapes_files=shapes_files)
    return report, write_report(report, report_path, shapes_files=shapes_files)


def _folder_row(
    workbook: Path, report_path: Path, blocked_paths: frozenset[Path], shapes_files: tuple[Path, ...]
) -> FolderRow:
    try:
        if report_path.resolve() in blocked_paths:
            raise ValueError(f"Report path conflicts with another workbook or output: {report_path}")
        report, path = _audit_workbook(workbook, report_path, shapes_files)
    except Exception as error:
        # Bozuk bir dosya diğer iş parçacıklarının sonuçlarını engellemez.
        return FolderRow(workbook.name, None, None, None, [], str(error) or type(error).__name__)
    failed = sorted(number for number, check in report.check_results.items() if check.status == "Fail")
    return FolderRow(workbook.name, report.project.name, report.project.data_date, path.name, failed, None)


def _audit_folder(
    workbooks: list[Path], out_dir: Path, shapes_files: tuple[Path, ...], workers: int
) -> int:
    summary_path = out_dir / "folder_summary.xlsx"
    input_paths = {workbook.resolve() for workbook in workbooks}
    summary_target = summary_path.resolve()
    if summary_target in input_paths:
        raise ValueError(f"Summary path would overwrite an input workbook: {summary_path}")

    report_paths = [out_dir / f"{workbook.stem}_audit.xlsx" for workbook in workbooks]
    output_counts = Counter(path.resolve() for path in report_paths)
    shared_targets = {path for path, count in output_counts.items() if count > 1}
    blocked_paths = frozenset(input_paths | shared_targets | {summary_target})

    rows: list[FolderRow] = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        results = executor.map(_folder_row, workbooks, report_paths, repeat(blocked_paths), repeat(shapes_files))
        for index, row in enumerate(results, start=1):
            rows.append(row)
            status = "Pass"
            if row.error is not None:
                status = "Error: " + " ".join(row.error.splitlines())
            elif row.failed_checks:
                checks = ", ".join(map(str, row.failed_checks))
                status = f"Fail (checks {checks})"
            print(f"[{index}/{len(workbooks)}] {row.file} ... {status}", flush=True)

    print(write_folder_summary(rows, summary_path))
    return int(any(row.error is not None for row in rows))


# SQC-CONTRACT(02#5.6)
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m cli",
        description="Audit one Excel schedule workbook or the .xlsx workbooks in a folder.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python -m cli programme.xlsx\n"
            "  python -m cli programmes --out reports --workers 2\n"
            "  python -m cli programme.xlsx --shapes dcma_1_5.ttl float_date_resource_shapes.ttl\n"
            "\n"
            "Reports and exit codes:\n"
            "  Each successfully processed workbook gets a <name>_audit.xlsx report. Folder mode\n"
            "  also writes folder_summary.xlsx and records errors without stopping other files.\n"
            "  0  All inputs processed successfully, even if audit checks find issues.\n"
            "  1  Processing error, such as an invalid workbook or missing/invalid rules.\n"
            "     No individual report is written for the failed input.\n"
            "  2  Invalid input path or command-line arguments.\n"
        ),
    )
    parser.add_argument(
        "path", type=Path, help="an .xlsx workbook or a folder of .xlsx workbooks (Excel lock files are skipped)"
    )
    parser.add_argument(
        "--out", type=Path, metavar="FOLDER",
        help="report folder (default: audit_reports/ beside the workbook or inside the input folder)",
    )
    parser.add_argument(
        "--shapes", type=Path, nargs="+", action="extend", metavar="FILE",
        help="replace the built-in rules with a complete set of Turtle files (include both rule sets)",
    )
    parser.add_argument(
        "--workers", type=int, metavar="N",
        help="positive worker count for folder mode only (default: at most 4, limited by the workbook count)",
    )
    args = parser.parse_args(argv)
    if args.workers is not None and args.workers < 1:
        parser.error("--workers must be a positive integer")
    shapes_files = tuple(args.shapes) if args.shapes is not None else SHAPES_FILES
    try:
        workbooks = select_workbooks(args.path)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    is_folder = args.path.is_dir()
    input_dir = args.path if is_folder else args.path.parent
    out_dir = args.out if args.out is not None else input_dir / "audit_reports"
    try:
        if is_folder:
            workers = args.workers if args.workers is not None else min(4, len(workbooks))
            return _audit_folder(workbooks, out_dir, shapes_files, workers)
        workbook = workbooks[0]
        _, report_path = _audit_workbook(workbook, out_dir / f"{workbook.stem}_audit.xlsx", shapes_files)
    except (TemplateError, OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    print(report_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
