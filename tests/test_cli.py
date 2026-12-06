# SQC-FILE
# module:   tests
# owner:    esra            second: arda
# story:    S2, S5, S7
# contract: 02#5.6
# depends:  cli.__main__.main
# status:   wip
"""Komut satırında Excel seçimi ve S2 denetim akışı için testler."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import pytest
from openpyxl import load_workbook

from cli import __main__ as cli
from cli.__main__ import select_workbooks
from tests.test_s1_read_template import chain, write_workbook


class CliTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.folder = Path(directory.name)

    def run_cli(self, path, *args):
        return subprocess.run(
            [sys.executable, "-m", "cli", str(path), *args],
            cwd=Path(__file__).resolve().parents[1],
            capture_output=True,
            text=True,
        )

    def test_s2_writes_report_for_valid_workbook(self):
        activities, links = chain(3)
        workbook = write_workbook(
            self.folder / "plan.xlsx", activities=activities, relationships=links
        )

        for options, out_dir in (
            ((), self.folder / "audit_reports"),
            (("--out", str(self.folder / "custom reports")), self.folder / "custom reports"),
        ):
            with self.subTest(options=options):
                result = self.run_cli(workbook, *options)
                report = out_dir / "plan_audit.xlsx"

                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.splitlines(), [str(report)])
                with report.open("rb") as stream:
                    output = load_workbook(stream, read_only=True)
                    try:
                        self.assertTrue(output.sheetnames)
                    finally:
                        output.close()

    def test_selects_only_workbooks_in_folder(self):
        for name in ("b.XLSX", "a.xlsx", "~$a.xlsx", "notes.txt"):
            (self.folder / name).touch()

        self.assertEqual(
            select_workbooks(self.folder),
            [self.folder / "a.xlsx", self.folder / "b.XLSX"],
        )

    def test_reports_missing_path(self):
        result = self.run_cli(self.folder / "missing.xlsx")

        self.assertEqual(result.returncode, 2)
        self.assertIn("Input path does not exist", result.stderr)

    def test_rejects_invalid_worker_count(self):
        workbook = self.folder / "plan.xlsx"
        workbook.touch()
        result = self.run_cli(workbook, "--workers", "0")

        self.assertEqual(result.returncode, 2)
        self.assertIn("--workers must be a positive integer", result.stderr)

    def test_s2_names_missing_predecessor_column(self):
        activities, links = chain(3)
        workbook = write_workbook(
            self.folder / "plan.xlsx",
            activities=activities,
            relationships=links,
            drop=(("Relationships", "predecessor"),),
        )

        result = self.run_cli(workbook)

        self.assertEqual(result.returncode, 1)
        self.assertIn("Missing column: Predecessor", result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertEqual(list(self.folder.rglob("*.xlsx")), [workbook])


@pytest.mark.parametrize(("rules_text", "error"), [
    (None, "Rules file not found"),
    ("not valid turtle @", "Rules file is not valid Turtle"),
    ("@prefix ex: <http://example.org/> .", "Incomplete or invalid rules"),
])
@pytest.mark.parametrize("folder_mode", [False, True])
def test_s5_invalid_rules_exit_without_a_workbook_report(tmp_path, capsys, rules_text, error, folder_mode):
    activities, links = chain(3)
    workbook = write_workbook(tmp_path / "plan.xlsx", activities=activities, relationships=links)
    rules_path = tmp_path / "rules.ttl"
    if rules_text is not None:
        rules_path.write_text(rules_text, encoding="utf-8")

    path = tmp_path if folder_mode else workbook
    assert cli.main([str(path), "--shapes", str(rules_path)]) == 1
    output = capsys.readouterr()
    reports = tmp_path / "audit_reports"
    assert not (reports / "plan_audit.xlsx").exists()
    if folder_mode:
        assert error in output.out
        summary = load_workbook(reports / "folder_summary.xlsx", read_only=True)
        try:
            _, row = summary.active.values
            assert row[0] == workbook.name
            assert error in row[-1]
        finally:
            summary.close()
    else:
        assert error in output.err
        assert not reports.exists()


def test_s5_cli_passes_custom_rules_and_threshold_to_report(tmp_path, monkeypatch):
    activities, links = chain(3)
    workbook = write_workbook(tmp_path / "plan.xlsx", activities=activities, relationships=links)
    default_rules, remaining_rules = cli.SHAPES_FILES
    custom_rules = tmp_path / "custom rules.ttl"
    original_text = default_rules.read_text(encoding="utf-8")
    updated_text = original_text.replace("sched:thresholdPercent 5.0 ;", "sched:thresholdPercent 2.5 ;", 1)
    assert updated_text != original_text
    custom_rules.write_text(updated_text, encoding="utf-8")
    write_report = cli.write_report

    def check_writer(report, output_path, *, shapes_files):
        assert shapes_files == (custom_rules, remaining_rules)
        assert report.check_results[1].threshold == 2.5
        return write_report(report, output_path, shapes_files=shapes_files)

    monkeypatch.setattr(cli, "write_report", check_writer)
    assert cli.main([str(workbook), "--shapes", str(custom_rules), str(remaining_rules)]) == 0
    assert (tmp_path / "audit_reports" / "plan_audit.xlsx").is_file()
    assert default_rules.read_text(encoding="utf-8") == original_text
