# SQC-FILE
# module:   tests
# owner:    mehmet          second: ardac
# story:    S1, S2, S4
# contract: 02#5.2 audit_programme, 02#5.4 read_programme, 02#5.6 main, 02#5.7
# depends:  tests.synthetic, reader.read, reader.errors, graph.audit, graph.metrics, cli
# status:   wip
"""Proposal'ın dört zorunlu test senaryosu (MMS-3, TEST_PLAN bölüm 2, DESIGN bölüm 6).

Dördü de kullanıcının yolundan geçer: üreteç programı Excel şablonu olarak yazar, reader okur,
audit_programme denetler. Programı üreteç kurar; senaryonun istediği değişiklik test içinde yapılır
(üretece parametre eklenmez, sözleşme sabit).

    Nominal    hatasız 200 aktivite                    -> on iki kontrol Pass, Findings boş
    Rejection  Relationships'te Predecessor sütunu yok -> TemplateError, CLI çıkış 1, rapor yok
    Boundary   total float tam 44 gün                  -> kontrol 6 bulgu vermez; 45 günde verir
    Absent     Baseline finish sütunu boş              -> kontrol 11 ve 14 Not Applicable, Pass değil

Çalıştırma (proje klasöründe, .venv aktifken):
    pytest tests/test_scenarios.py -v
"""

from __future__ import annotations

import pytest

from cli.__main__ import main as cli_main
from graph.audit import audit_programme
from graph.metrics import NOT_APPLICABLE, PASS
from reader.errors import TemplateError
from reader.read import read_programme
from tests.synthetic import generate_programme, write_template

N_ACTIVITIES = 200
SEED = 0
ALL_CHECKS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 14]
DAY_LIMIT = 44          # kural dosyasındaki sh:maxInclusive; burada yalnızca senaryonun girdisi


def clean_programme():
    project, seeded = generate_programme(N_ACTIVITIES, seed=SEED)
    assert seeded == [], "hatasız program istendi ama üreteç hata tohumladı"
    return project


def audit_excel(project, tmp_path, **write_options):
    """Project -> Excel şablonu -> read_programme -> audit_programme."""
    path = write_template(project, tmp_path / "programme.xlsx", **write_options)
    return audit_programme(read_programme(path))


def counted_task_ids(project) -> list[str]:
    """Kontrol 6'nın saydığı aktiviteler: tamamlanmamış task'lar."""
    return [a.id for a in project.activities
            if a.activity_type == "Task" and a.status != "Complete"]


# --- Nominal ------------------------------------------------------------------

def test_nominal_200_activities_all_checks_pass(tmp_path):
    project = clean_programme()
    report = audit_excel(project, tmp_path)

    assert len(report.project.activities) == N_ACTIVITIES
    assert len(report.project.relationships) == len(project.relationships)
    assert report.findings == []
    assert {n: r.status for n, r in report.check_results.items()} == {n: PASS for n in ALL_CHECKS}


# --- Rejection ----------------------------------------------------------------

MISSING = ("Relationships", "Predecessor")


def test_rejection_missing_predecessor_column_raises_template_error(tmp_path):
    path = write_template(clean_programme(), tmp_path / "programme.xlsx", drop_columns=[MISSING])

    with pytest.raises(TemplateError) as raised:
        read_programme(path)

    assert raised.value.missing_columns == [MISSING]
    assert raised.value.missing_sheets == []
    assert "Missing column: Predecessor (sheet Relationships)" in str(raised.value)


def test_rejection_missing_predecessor_column_writes_no_report(tmp_path, capsys):
    path = write_template(clean_programme(), tmp_path / "programme.xlsx", drop_columns=[MISSING])
    out_dir = tmp_path / "reports"

    exit_code = cli_main([str(path), "--out", str(out_dir)])

    captured = capsys.readouterr()
    assert exit_code == 1
    assert "Predecessor" in captured.err
    assert captured.out == ""                      # rapor yolu yazılmadı
    assert not out_dir.exists() or not any(out_dir.iterdir())


# --- Boundary -----------------------------------------------------------------

def test_boundary_float_44_no_finding_45_finding(tmp_path):
    project = clean_programme()
    at_limit = [a for a in project.activities
                if a.id in counted_task_ids(project) and a.total_float == DAY_LIMIT]
    assert len(at_limit) >= 2, "hatasız programda sınırda (44 gün) sayılan task yok; senaryo bir şey denemiyor"

    over = at_limit[0]
    over.total_float = DAY_LIMIT + 1
    report = audit_excel(project, tmp_path)

    check6 = {f.target_id for f in report.findings if f.check_number == 6}
    assert check6 == {over.id}                                   # 45 gün bulgu verir
    assert check6.isdisjoint(a.id for a in at_limit[1:])         # 44 gün vermez
    assert {(f.check_number, f.target_id) for f in report.findings} == {(6, over.id)}
    assert report.check_results[6].offending_count == 1


# --- Absent -------------------------------------------------------------------

def test_absent_baseline_checks_11_and_14_not_applicable(tmp_path):
    project = clean_programme()
    for activity in project.activities:
        activity.baseline_finish = None
    report = audit_excel(project, tmp_path)

    assert all(a.baseline_finish is None for a in report.project.activities)
    for check in (11, 14):
        result = report.check_results[check]
        assert result.status == NOT_APPLICABLE
        assert result.measured_value is None
        assert result.total_applicable == 0
    assert report.findings == []
    assert {n: r.status for n, r in report.check_results.items() if n not in (11, 14)} == \
           {n: PASS for n in ALL_CHECKS if n not in (11, 14)}
