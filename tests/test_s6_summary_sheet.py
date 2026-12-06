# SQC-FILE
# module:   tests
# owner:    arda            second: aysu
# story:    S6, S1
# contract: 02#5.5 write_report, 02#6.2
# depends:  report.writer, graph.audit.audit_programme, tests.synthetic.generate_programme
# status:   stable
"""S6 kabul testi: Summary sayfası her kontrolü değeri, eşiği ve sonucuyla gösterir.

Proposal'daki kabul ölçütü (S6): "Given a checked programme When I open the report Then the summary
sheet shows each check with its value, threshold and pass, fail or not applicable."
S1'in rapor tarafı: okunan aktivite ve ilişki sayıları Summary'nin üstünde görünür.

Programlar Mehmet'in üretecinden gelir (sonuçları bilinir); rapor openpyxl ile yeniden açılır ve
hücreler AuditReport'la ve beklenen sonuçlarla karşılaştırılır. Excel dosyaları yalnızca tmp_path altındadır.
"""

from __future__ import annotations

import dataclasses
from pathlib import Path

import pytest
from openpyxl import load_workbook

from graph.audit import INDEX_CHECKS, SHAPES_FILES, audit_programme
from graph.metrics import FAIL, NOT_APPLICABLE, PASS
from graph.models import AuditReport
from report.writer import SHEET_NAMES, SUMMARY_HEADERS, write_report
from tests.synthetic.generator import generate_programme

CHECKS = (*range(1, 12), 14)


def _summary_rows(path: Path) -> tuple[dict[str, object], dict[int, dict[str, object]], object]:
    """Summary sayfasını okur: üst bilgi (etiket -> değer), kontrol satırları (numara -> sütun -> hücre)."""
    workbook = load_workbook(path)
    sheet = workbook[SHEET_NAMES[0]]
    details: dict[str, object] = {}
    rows: dict[int, dict[str, object]] = {}
    header_row = None
    for row in sheet.iter_rows(min_row=1, max_row=sheet.max_row):
        values = [cell.value for cell in row]
        if header_row is None:
            if tuple(values[: len(SUMMARY_HEADERS)]) == SUMMARY_HEADERS:
                header_row = row[0].row
            elif values[0] is not None and len(values) > 1:
                details[values[0]] = values[1]
            continue
        if values[0] is None:
            continue
        rows[values[0]] = {"cells": row, **dict(zip(SUMMARY_HEADERS, values))}
    assert header_row is not None, "Summary header row not found"
    return details, rows, workbook


@pytest.fixture(scope="module")
def seeded_report() -> AuditReport:
    """Kontrol 2'de (eşik %0) bir negatif lag tohumlanmış program: kontrol 2 Fail, diğerleri Pass."""
    project, _ = generate_programme(60, seed=3, defects={2: 1})
    return audit_programme(project)


@pytest.fixture(scope="module")
def no_baseline_report() -> AuditReport:
    """Baseline Finish sütunu bomboş program: kontrol 11 ve 14 uygulanamaz (Absent senaryosu)."""
    project, _ = generate_programme(60, seed=4)
    project.activities = [dataclasses.replace(a, baseline_finish=None) for a in project.activities]
    return audit_programme(project)


def test_s6_summary_shows_value_threshold_and_result_for_every_check(tmp_path, seeded_report):
    path = write_report(seeded_report, tmp_path / "programme_audit.xlsx")
    _, rows, _ = _summary_rows(path)

    assert sorted(rows) == sorted(CHECKS)
    for number, result in seeded_report.check_results.items():
        row = rows[number]
        assert row["Name"] == result.check_name
        assert row["Value"] == pytest.approx(result.measured_value)
        assert row["Threshold"] == pytest.approx(result.threshold)
        assert row["Result"] == result.status
        assert row["Offending"] == result.offending_count
        assert row["Applicable"] == result.total_applicable

    # Bilinen sonuç: tohumlanan tek negatif lag kontrol 2'yi düşürür, temiz kalan kontroller geçer.
    assert rows[2]["Result"] == FAIL
    assert rows[2]["Offending"] == 1
    assert {rows[n]["Result"] for n in CHECKS if n != 2} == {PASS}


def test_s6_summary_marks_checks_11_and_14_not_applicable_without_baseline(tmp_path, no_baseline_report):
    path = write_report(no_baseline_report, tmp_path / "no_baseline_audit.xlsx")
    _, rows, _ = _summary_rows(path)

    for number in (11, 14):
        assert rows[number]["Result"] == NOT_APPLICABLE
        assert rows[number]["Value"] is None  # boş hücre; "0" ya da "Pass" değil


def test_s6_summary_formats_percentages_and_the_index(tmp_path, seeded_report):
    path = write_report(seeded_report, tmp_path / "formats_audit.xlsx")
    _, rows, _ = _summary_rows(path)

    for number in CHECKS:
        value_cell = rows[number]["cells"][2]
        threshold_cell = rows[number]["cells"][3]
        comparison = seeded_report.check_results[number].comparison
        assert comparison in threshold_cell.number_format
        if number in INDEX_CHECKS:
            assert "%" not in value_cell.number_format
        else:
            assert "%" in value_cell.number_format


def test_s1_summary_shows_project_and_counts(tmp_path, seeded_report):
    path = write_report(seeded_report, tmp_path / "counts_audit.xlsx")
    details, _, _ = _summary_rows(path)
    project = seeded_report.project

    assert details["Project"] == project.name
    assert details["Data date"].date() == project.data_date
    assert details["Activities"] == len(project.activities) == 60
    assert details["Relationships"] == len(project.relationships)
    assert details["Generated"] is not None


def test_s6_report_lists_rules_file_names_without_folders(tmp_path, seeded_report):
    path = write_report(seeded_report, tmp_path / "rules_audit.xlsx", shapes_files=SHAPES_FILES)
    details, _, _ = _summary_rows(path)

    assert details["Rules files"] == ", ".join(Path(p).name for p in SHAPES_FILES)
    assert str(Path(SHAPES_FILES[0]).parent) not in details["Rules files"]


def test_s6_write_report_creates_folder_overwrites_and_reopens(tmp_path, seeded_report):
    target = tmp_path / "audit_reports" / "nested" / "programme_audit.xlsx"
    assert write_report(seeded_report, target) == target
    assert write_report(seeded_report, target) == target  # ikinci kez: üzerine yazar, hata vermez

    workbook = load_workbook(target)
    assert workbook.sheetnames[0] == "Summary"
    assert set(workbook.sheetnames) <= set(SHEET_NAMES)


def test_s6_text_starting_with_equals_stays_text(tmp_path, seeded_report):
    project = dataclasses.replace(seeded_report.project, name="=HYPERLINK(\"http://example.com\")")
    report = dataclasses.replace(seeded_report, project=project)
    path = write_report(report, tmp_path / "formula_audit.xlsx")

    sheet = load_workbook(path)[SHEET_NAMES[0]]
    project_cell = next(row[1] for row in sheet.iter_rows() if row[0].value == "Project")
    assert project_cell.data_type == "s"
    assert project_cell.value == project.name
