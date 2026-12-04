# SQC-FILE
# module:   tests
# owner:    esra            second: arda
# story:    S2, S7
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

from openpyxl import load_workbook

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

        result = self.run_cli(self.folder)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout.splitlines(),
            [str(self.folder / "a.xlsx"), str(self.folder / "b.XLSX")],
        )

    def test_reports_missing_path(self):
        result = self.run_cli(self.folder / "missing.xlsx")

        self.assertEqual(result.returncode, 2)
        self.assertIn("Input path does not exist", result.stderr)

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
