# SQC-FILE
# module:   cli
# owner:    esra            second: arda
# story:    S7
# contract: 02#5.6 FolderRow, write_folder_summary; 02#6.3
# depends:  openpyxl
# status:   stable
"""Klasör denetiminin sonuçlarını Excel özetine yazar."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path

from openpyxl import Workbook


# SQC-CONTRACT(02#5.6)
@dataclass(frozen=True)
class FolderRow:
    file: str
    project: str | None
    data_date: date | None
    report: str | None
    failed_checks: list[int]
    error: str | None


# SQC-CONTRACT(02#5.6)
def write_folder_summary(rows: list[FolderRow], out_path: Path) -> Path:
    """Başarılı ve hatalı dosyaları ad sırasıyla aynı sayfada gösterir."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    workbook = Workbook(iso_dates=True)
    sheet = workbook.active
    sheet.title = "Folder summary"
    sheet.append(["File", "Project", "Data date", "Report", "Failed checks", "Error"])
    for row in sorted(rows, key=lambda item: item.file):
        checks = ", ".join(map(str, row.failed_checks)) or None
        sheet.append([row.file, row.project, row.data_date, row.report, checks, row.error])
        # Girdi dosyasından gelen metinler Excel formülü olarak değerlendirilmemeli.
        for cell in sheet[sheet.max_row]:
            if cell.data_type == "f":
                cell.data_type = "s"
    workbook.save(out_path)
    return out_path
