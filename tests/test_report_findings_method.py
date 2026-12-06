# SQC-FILE
# module:   tests
# owner:    arda            second: aysu
# story:    S6, S5
# contract: 02#5.5 write_report, 02#6.2, 02#5.3
# depends:  report.writer, graph.audit, graph.validator.load_check_definitions, tests.synthetic.generate_programme
# status:   stable
"""ARD-4 kabul testi: Findings ve Method sayfaları; O3 (üç sayfa elle düzenlemesiz).

- Findings: her bulgu bir satır; ilişki bulgusu "predecessor → successor (tür, lag)", aktivite bulgusu
  "Activity ID - ad"; bulgu yoksa yalnızca başlık satırı (D8: her bulgu kuralına ve hedefine izlenir).
- Method: on iki kontrolün eşiği ve sayım kuralı kural dosyasından; --shapes ile verilen bir kopyadaki
  eşik Method'da görünür (S5'in rapor tarafı).
Programlar Mehmet'in üretecinden gelir; Excel dosyaları yalnızca tmp_path altındadır.
"""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest
from openpyxl import load_workbook

from graph.audit import SHAPES_FILES, audit_programme
from graph.models import AuditReport
from graph.validator import load_check_definitions, load_shapes_graph
from report.writer import FINDINGS_HEADERS, METHOD_HEADERS, METHOD_NOTE, SHEET_NAMES, write_report
from tests.synthetic.generator import generate_programme

CHECKS = (*range(1, 12), 14)


def _rows(path: Path, sheet_name: str) -> list[tuple]:
    sheet = load_workbook(path)[sheet_name]
    return [tuple(cell.value for cell in row) for row in sheet.iter_rows()]


@pytest.fixture(scope="module")
def seeded():
    """Aktivite (kontrol 1, 5, 6) ve ilişki (kontrol 2) bulguları olan program."""
    project, defects = generate_programme(80, seed=11, defects={1: 1, 2: 1, 5: 1, 6: 1})
    return audit_programme(project), defects


@pytest.fixture(scope="module")
def clean_report() -> AuditReport:
    project, _ = generate_programme(60, seed=12)
    return audit_programme(project)


def test_o3_report_has_the_three_sheets_in_order(tmp_path, seeded):
    path = write_report(seeded[0], tmp_path / "o3_audit.xlsx")
    assert load_workbook(path).sheetnames == list(SHEET_NAMES)


def test_findings_sheet_has_one_row_per_finding_in_audit_order(tmp_path, seeded):
    report, defects = seeded
    rows = _rows(write_report(report, tmp_path / "findings_audit.xlsx"), "Findings")

    assert rows[0] == FINDINGS_HEADERS
    body = rows[1:]
    assert len(body) == len(report.findings) >= len(defects)
    for row, finding in zip(body, report.findings):
        assert row[0] == finding.check_number
        assert row[1] == report.check_results[finding.check_number].check_name
        assert row[5] == finding.message


def test_findings_sheet_shows_relationship_as_predecessor_to_successor(tmp_path, seeded):
    report, _ = seeded
    rows = _rows(write_report(report, tmp_path / "rel_audit.xlsx"), "Findings")[1:]

    relationship_findings = [f for f in report.findings if f.target_id.startswith("relationship_")]
    assert relationship_findings, "the seeded negative lag must produce a relationship finding"
    for finding in relationship_findings:
        rel = report.project.relationships[int(finding.target_id.split("_")[1]) - 1]
        expected = f"{rel.predecessor} → {rel.successor} ({rel.relationship_type}, {rel.lag:g})"
        row = next(r for r in rows if r[0] == finding.check_number and r[3] == expected)
        assert row[2] == "Relationship"
        assert row[4] == pytest.approx(rel.lag)  # ölçülen değer sayı olarak yazılır


def test_findings_sheet_shows_activity_id_and_name(tmp_path, seeded):
    report, _ = seeded
    rows = _rows(write_report(report, tmp_path / "act_audit.xlsx"), "Findings")[1:]
    names = {a.id: a.name for a in report.project.activities}

    activity_findings = [f for f in report.findings if not f.target_id.startswith("relationship_")]
    assert activity_findings
    targets = {(r[0], r[3]) for r in rows if r[2] == "Activity"}
    for finding in activity_findings:
        assert (finding.check_number, f"{finding.target_id} - {names[finding.target_id]}") in targets


def test_findings_sheet_has_only_the_header_without_findings(tmp_path, clean_report):
    assert clean_report.findings == []  # Nominal senaryo: hatasız programda bulgu yok
    rows = _rows(write_report(clean_report, tmp_path / "clean_audit.xlsx"), "Findings")
    assert rows == [FINDINGS_HEADERS]


def test_method_sheet_lists_rules_from_the_rules_files(tmp_path, seeded):
    report, _ = seeded
    rows = _rows(write_report(report, tmp_path / "method_audit.xlsx"), "Method")
    definitions = {c.number: c for c in load_check_definitions(load_shapes_graph(SHAPES_FILES))}

    assert rows[0] == METHOD_HEADERS
    checks = [r for r in rows[1:] if isinstance(r[0], int)]
    assert [r[0] for r in checks] == list(CHECKS)
    for number, name, threshold, comparison, rule in checks:
        assert name == definitions[number].name
        assert threshold == pytest.approx(definitions[number].threshold)
        assert comparison == report.check_results[number].comparison
        assert rule == definitions[number].counting_rule and rule

    flat = [value for row in rows for value in row]
    assert METHOD_NOTE in flat
    assert "Data date" in flat


def test_s5_threshold_from_a_rules_copy_appears_in_method_and_summary(tmp_path):
    """Firma kendi eşiğini kural dosyasının kopyasında tutar (S5): kontrol 1'in eşiği %5 → %2."""
    copies = []
    for source in SHAPES_FILES:
        copy = tmp_path / "rules" / Path(source).name
        copy.parent.mkdir(exist_ok=True)
        shutil.copy(source, copy)
        copies.append(copy)
    text = copies[0].read_text(encoding="utf-8")
    marker = "sched:Check1 a sched:Check ;"
    head, tail = text.split(marker, 1)
    copies[0].write_text(head + marker + tail.replace("sched:thresholdPercent 5.0", "sched:thresholdPercent 2.0", 1),
                         encoding="utf-8")

    project, _ = generate_programme(60, seed=13)
    report = audit_programme(project, shapes_files=copies)
    path = write_report(report, tmp_path / "copy_audit.xlsx", shapes_files=copies)

    method = {r[0]: r for r in _rows(path, "Method") if isinstance(r[0], int)}
    assert method[1][2] == pytest.approx(2.0)
    summary = {r[0]: r for r in _rows(path, "Summary") if isinstance(r[0], int)}
    assert summary[1][3] == pytest.approx(2.0)


def test_broken_rules_file_writes_no_report(tmp_path, seeded):
    target = tmp_path / "broken_audit.xlsx"
    with pytest.raises(FileNotFoundError):
        write_report(seeded[0], target, shapes_files=[tmp_path / "missing.ttl"])
    assert not target.exists()
