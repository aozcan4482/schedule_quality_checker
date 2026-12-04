# SQC-FILE
# module:   tests
# owner:    mehmet          second: ardac
# story:    S1, S2
# contract: 02#5.4 read_programme, 02#5.7 write_template
# depends:  tests.synthetic.writer, tests.synthetic.generator, reader.read, reader.template
# status:   wip
"""`write_template`'in testleri (MMS-2; TEST_PLAN bölüm 4, DESIGN bölüm 7).

Çalıştırma (proje klasöründe, .venv aktifken):
    python -m pytest tests/test_write_template.py -q

Dosyalar yalnızca `tmp_path` altında üretilir. Bütün veriler sentetiktir.
"""

from __future__ import annotations

from datetime import date

import pytest
from openpyxl import load_workbook

from graph.models import Activity, Project, Relationship
from reader.errors import TemplateError
from reader.read import read_programme
from reader.template import COLUMNS, SHEETS
from tests.synthetic import generate_programme, write_template

ALL_DEFECTS = {**{c: 2 for c in range(1, 12)}, 14: 1}


def _rows(path, sheet):
    workbook = load_workbook(path)
    try:
        return [list(r) for r in workbook[sheet].iter_rows()]
    finally:
        workbook.close()


# --- Gidiş-dönüş ---------------------------------------------------------------

def test_write_template_round_trip(tmp_path):
    """TEST_PLAN 4: write_template -> read_programme aynı Project'i verir (200 aktivite, hatasız)."""
    project, _ = generate_programme(200, seed=0)
    path = write_template(project, tmp_path / "nominal.xlsx")
    assert read_programme(path) == project


@pytest.mark.parametrize("seed", [1, 2])
def test_write_template_round_trip_with_seeded_defects(tmp_path, seed):
    """Tohumlanmış hatalar (boş kaynak, kısıt, 45+ gün, eksik tarihler...) da dosyada aynen korunur."""
    project, _ = generate_programme(200, seed=seed, defects=ALL_DEFECTS)
    path = write_template(project, tmp_path / f"defects_{seed}.xlsx")
    assert read_programme(path) == project


def test_write_template_alias_headers_are_read(tmp_path):
    """TEST_PLAN 4: header_style="aliases" ile yazılan şablon da okunur."""
    project, _ = generate_programme(60, seed=3)
    path = write_template(project, tmp_path / "aliases.xlsx", header_style="aliases")

    for sheet in SHEETS:
        expected = [c.aliases[0] for c in COLUMNS if c.sheet == sheet]
        assert [cell.value for cell in _rows(path, sheet)[0]] == expected
    assert read_programme(path) == project


# --- Eksik sütun -----------------------------------------------------------------

def test_write_template_drop_columns_raises_template_error(tmp_path):
    """TEST_PLAN 4 ve S2: Predecessor sütunu yok -> TemplateError, eksik sütun adıyla."""
    project, _ = generate_programme(40, seed=0)
    path = write_template(
        project, tmp_path / "no_predecessor.xlsx", drop_columns=[("Relationships", "Predecessor")]
    )

    assert "Predecessor" not in [cell.value for cell in _rows(path, "Relationships")[0]]
    with pytest.raises(TemplateError) as raised:
        read_programme(path)
    assert raised.value.missing_columns == [("Relationships", "Predecessor")]
    assert raised.value.missing_sheets == []


def test_write_template_drop_columns_with_aliases(tmp_path):
    """drop_columns varsayılan başlıkla verilir; aliases biçiminde de o sütun yazılmaz."""
    project, _ = generate_programme(40, seed=0)
    path = write_template(
        project, tmp_path / "x.xlsx", header_style="aliases", drop_columns=[("Activities", "Resource")]
    )
    with pytest.raises(TemplateError) as raised:
        read_programme(path)
    assert raised.value.missing_columns == [("Activities", "Resource")]


# --- Hücre biçimi (DESIGN 7) -------------------------------------------------------

def _small_project() -> Project:
    return Project(
        name="Synthetic writer project",
        data_date=date(2026, 6, 1),
        activities=[
            Activity(id="A1", name="First", status="Complete", duration=5,
                     start=date(2026, 5, 4), finish=date(2026, 5, 8),
                     actual_start=date(2026, 5, 4), actual_finish=date(2026, 5, 8),
                     total_float=0.0, baseline_finish=date(2026, 5, 8), resource="Crew 01"),
            Activity(id="A2", name="Second", status="Not Started", duration=3),
        ],
        relationships=[Relationship("A1", "A2")],
    )


def test_write_template_layout_and_cells(tmp_path):
    path = write_template(_small_project(), tmp_path / "small.xlsx")

    workbook = load_workbook(path)
    try:
        assert workbook.sheetnames == list(SHEETS)

        # Project sayfası yatay: 1. satır başlık, 2. satır değer.
        project_rows = list(workbook["Project"].iter_rows())
        assert [c.value for c in project_rows[0]] == ["Project Name", "Data Date"]
        assert project_rows[1][0].value == "Synthetic writer project"
        assert project_rows[1][1].is_date

        headers = [c.value for c in next(workbook["Activities"].iter_rows())]
        a1, a2 = list(workbook["Activities"].iter_rows())[1:]
        by_header = lambda row: dict(zip(headers, row))

        # Tarihler Excel tarihi; None boş hücre.
        assert by_header(a1)["Start"].is_date
        assert by_header(a2)["Start"].value is None
        assert by_header(a2)["Resource"].value is None
        assert by_header(a2)["Total Float"].value is None
        # 0 bir değerdir, boş değil.
        assert by_header(a1)["Total Float"].value == 0

        # Lag 0 olarak yazılır, boş bırakılmaz.
        rel_headers = [c.value for c in next(workbook["Relationships"].iter_rows())]
        rel = dict(zip(rel_headers, list(workbook["Relationships"].iter_rows())[1]))
        assert rel["Lag"].value == 0
    finally:
        workbook.close()


# --- Hatalı çağrı ------------------------------------------------------------------

def test_write_template_rejects_unknown_arguments(tmp_path):
    project = _small_project()
    with pytest.raises(ValueError):
        write_template(project, tmp_path / "a.xlsx", header_style="turkish")
    with pytest.raises(ValueError):
        write_template(project, tmp_path / "b.xlsx", drop_columns=[("Relationships", "Öncül")])
    assert not (tmp_path / "a.xlsx").exists()
    assert not (tmp_path / "b.xlsx").exists()
