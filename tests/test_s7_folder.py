# SQC-FILE
# module:   tests
# owner:    esra            second: arda
# story:    S7
# contract: 02#5.6, 02#6.3
# depends:  cli.__main__, tests.synthetic, openpyxl
# status:   stable
"""Klasör kipini sentetik Excel dosyalarıyla komut satırından doğrular."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest
from openpyxl import load_workbook

from tests.synthetic.generator import generate_programme
from tests.synthetic.writer import write_template


@pytest.mark.parametrize(
    ("input_error", "output_option"),
    [(None, False), ("missing_column", True), ("invalid_workbook", True)],
)
def test_s7_audits_each_file_and_lists_failures(tmp_path: Path, input_error: str | None, output_option: bool) -> None:
    input_dir = tmp_path / "input"
    input_dir.mkdir()
    out_dir = tmp_path / "reports" if output_option else input_dir / "audit_reports"
    project, _ = generate_programme(n_activities=20)
    names = ["alpha.xlsx", "bravo.xlsx", "charlie.xlsx"]
    for name in reversed(names):
        path = input_dir / name
        if name == "bravo.xlsx" and input_error == "invalid_workbook":
            path.write_bytes(b"invalid Excel data")
            continue
        drop = [("Relationships", "Predecessor")] if name == "bravo.xlsx" and input_error == "missing_column" else []
        write_template(project, path, drop_columns=drop)
    (input_dir / "~$ignored.xlsx").touch()

    command = [sys.executable, "-m", "cli", str(input_dir)]
    if output_option:
        command.extend(["--out", str(out_dir), "--workers", "1"])
    result = subprocess.run(command, cwd=Path(__file__).resolve().parents[1], capture_output=True, text=True)

    assert result.returncode == int(input_error is not None), result.stderr + result.stdout
    progress = result.stdout.splitlines()
    assert len(progress) == 4
    for index, name in enumerate(names, start=1):
        assert progress[index - 1].startswith(f"[{index}/3] {name} ... ")
    summary = out_dir / "folder_summary.xlsx"
    assert progress[-1] == str(summary)

    workbook = load_workbook(summary, read_only=True)
    try:
        assert workbook.sheetnames == ["Folder summary"]
        headers, *rows = workbook.active.values
    finally:
        workbook.close()
    assert headers == ("File", "Project", "Data date", "Report", "Failed checks", "Error")
    assert [row[0] for row in rows] == names

    expected_files = {summary.name}
    for index, (name, project_name, data_date, report_name, _, error) in enumerate(rows):
        if name == "bravo.xlsx" and input_error:
            assert (project_name, data_date, report_name) == (None, None, None)
            assert error and " ".join(error.splitlines()) in progress[index]
            if input_error == "missing_column":
                assert "Missing column: Predecessor" in error
            continue
        assert (project_name, data_date, error) == (project.name, project.data_date, None)
        assert report_name == f"{Path(name).stem}_audit.xlsx"
        expected_files.add(report_name)
    assert {path.name for path in out_dir.iterdir()} == expected_files
