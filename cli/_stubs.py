# SQC-FILE
# module:   cli
# owner:    esra            second: arda
# story:    S2
# contract: 02#5.5 write_report
# depends:  graph.audit, graph.models, openpyxl
# status:   stub
"""CLI entegrasyonunu test etmek için geçici Excel çıktısı üretir."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

from openpyxl import Workbook

from graph.audit import SHAPES_FILES
from graph.models import AuditReport


# SQC-STUB(owner=arda, contract=02#5.5): Arda’nın rapor yazıcısı main dalına girince kaldırılır.
# SQC-CONTRACT(02#5.5)
def write_report(
    report: AuditReport,
    out_path: Path,
    shapes_files: Iterable[str | Path] = SHAPES_FILES,
) -> Path:
    """Geçici olduğu açıkça belirtilen bir çalışma kitabı yazar."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Provisional"
    sheet.append(["Temporary CLI report. The full report writer is pending."])
    sheet.append(["Checks run", len(report.check_results)])
    workbook.save(out_path)
    return out_path
