# SQC-FILE
# module:   tests
# owner:    aysu            second: esra
# story:    S2
# contract: 02#5.4 read_programme, errors.py
# depends:  reader.read, reader.errors, tests.test_s1_read_template
# status:   wip
"""S2 kabul testi: eksik sütun ya da okunamayan hücre açıkça bildirilir ve hiçbir Project dönmez (K-010).

Şablonlar `tests.test_s1_read_template.write_workbook` ile yazılır; veriler sentetiktir.
"""

from __future__ import annotations

import pytest

from reader.errors import CellError, TemplateError
from reader.read import read_programme
from tests.test_s1_read_template import activity_row, chain, write_workbook


def read_error(path) -> TemplateError:
    with pytest.raises(TemplateError) as info:
        read_programme(path)
    return info.value


# --- Eksik sayfa ve başlık ---------------------------------------------------------------------

def test_s2_missing_predecessor_column_is_named(tmp_path):
    activities, links = chain(5)
    path = write_workbook(
        tmp_path / "programme.xlsx", activities=activities, relationships=links,
        drop=(("Relationships", "predecessor"),),
    )

    error = read_error(path)

    assert ("Relationships", "Predecessor") in error.missing_columns
    assert error.missing_sheets == []
    assert error.cell_errors == []
    assert "Missing column: Predecessor (sheet Relationships)" in str(error)


def test_s2_all_missing_columns_and_sheets_are_reported_together(tmp_path):
    activities, links = chain(3)
    path = write_workbook(
        tmp_path / "programme.xlsx", activities=activities, relationships=links,
        drop=(("Activities", "total_float"), ("Activities", "baseline_finish"), ("Project", "data_date")),
        drop_sheets=("Relationships",),
    )

    error = read_error(path)

    assert error.missing_sheets == ["Relationships"]
    assert set(error.missing_columns) == {
        ("Activities", "Total Float"), ("Activities", "Baseline Finish"), ("Project", "Data Date"),
    }


def test_s2_rows_are_not_read_when_a_column_is_missing(tmp_path):
    # Okunamayan bir hücre de var; başlık eksikken satırlar okunmadığı için o hücre bildirilmez.
    activities, links = chain(3)
    activities[1]["duration"] = "abc"
    path = write_workbook(
        tmp_path / "programme.xlsx", activities=activities, relationships=links,
        drop=(("Relationships", "predecessor"),),
    )

    error = read_error(path)

    assert error.missing_columns == [("Relationships", "Predecessor")]
    assert error.cell_errors == []


def test_s2_two_headers_for_the_same_column_is_an_error(tmp_path):
    from openpyxl import load_workbook

    activities, links = chain(2)
    path = write_workbook(tmp_path / "programme.xlsx", activities=activities, relationships=links)
    workbook = load_workbook(path)
    ws = workbook["Activities"]
    ws.cell(row=1, column=ws.max_column + 1, value="Original Duration")
    workbook.save(path)

    error = read_error(path)

    assert len(error.cell_errors) == 1
    assert error.cell_errors[0].sheet == "Activities"
    assert error.cell_errors[0].row == 1
    assert "Duration" in error.cell_errors[0].message


# --- Okunamayan hücre --------------------------------------------------------------------------

def test_s2_unreadable_cell_is_reported_with_sheet_row_and_column(tmp_path):
    activities, links = chain(3)
    activities[1]["duration"] = "12 hours"          # Excel satırı 3 (başlık 1, ilk aktivite 2)
    path = write_workbook(tmp_path / "programme.xlsx", activities=activities, relationships=links)

    error = read_error(path)

    assert error.missing_columns == []
    assert len(error.cell_errors) == 1
    cell = error.cell_errors[0]
    assert isinstance(cell, CellError)
    assert (cell.sheet, cell.row, cell.column, cell.value) == ("Activities", 3, "Duration", "12 hours")
    assert "hours" in cell.message


def test_s2_all_unreadable_cells_are_collected(tmp_path):
    activities, links = chain(4)
    activities[0]["start"] = "01/11/2026"
    activities[2]["status"] = "Suspended"
    activities[3]["id"] = "A/4"
    links[0]["relationship_type"] = "XX"
    path = write_workbook(tmp_path / "programme.xlsx", activities=activities, relationships=links)

    error = read_error(path)

    places = {(c.sheet, c.row, c.column) for c in error.cell_errors}
    assert ("Activities", 2, "Start") in places
    assert ("Activities", 4, "Status") in places
    assert ("Activities", 5, "Activity ID") in places
    assert ("Relationships", 2, "Relationship Type") in places


def test_s2_relationship_to_unknown_activity_is_a_cell_error(tmp_path):
    activities, links = chain(3)
    links.append({"predecessor": "A0003", "successor": "Z9999", "relationship_type": "FS", "lag": 0})
    path = write_workbook(tmp_path / "programme.xlsx", activities=activities, relationships=links)

    error = read_error(path)

    assert len(error.cell_errors) == 1
    cell = error.cell_errors[0]
    assert (cell.sheet, cell.row, cell.column, cell.value) == ("Relationships", 4, "Successor", "Z9999")
    assert "Z9999" in cell.message


def test_s2_relationship_to_activity_with_a_bad_cell_is_not_reported_as_unknown(tmp_path):
    # A0002'nin süresi okunamıyor; ilişkiler A0002'yi gösterdiği için ikinci bir "bulunamadı" hatası çıkmamalı.
    activities, links = chain(3)
    activities[1]["duration"] = "abc"
    path = write_workbook(tmp_path / "programme.xlsx", activities=activities, relationships=links)

    error = read_error(path)

    assert [(c.sheet, c.column) for c in error.cell_errors] == [("Activities", "Duration")]


def test_s2_duplicate_activity_id_is_a_cell_error(tmp_path):
    activities, links = chain(3)
    activities.append(activity_row(2))
    path = write_workbook(tmp_path / "programme.xlsx", activities=activities, relationships=links)

    error = read_error(path)

    assert [(c.sheet, c.row, c.column) for c in error.cell_errors] == [("Activities", 5, "Activity ID")]


@pytest.mark.parametrize("field", ["id", "name", "activity_type", "status", "duration"])
def test_s2_required_activity_cell_left_empty(tmp_path, field):
    activities, links = chain(2)
    activities[0][field] = None
    path = write_workbook(tmp_path / "programme.xlsx", activities=activities, relationships=links)

    error = read_error(path)

    assert any(c.row == 2 and c.sheet == "Activities" for c in error.cell_errors)


def test_s2_empty_data_date_is_a_cell_error(tmp_path):
    activities, links = chain(2)
    path = write_workbook(
        tmp_path / "programme.xlsx", project={"name": "P", "data_date": None},
        activities=activities, relationships=links,
    )

    error = read_error(path)

    assert [(c.sheet, c.row, c.column) for c in error.cell_errors] == [("Project", 2, "Data Date")]


def test_s2_vertical_project_sheet_error_names_its_row(tmp_path):
    activities, links = chain(2)
    path = write_workbook(
        tmp_path / "programme.xlsx", project={"name": "P", "data_date": "31.02.2026"},
        activities=activities, relationships=links, project_layout="vertical",
    )

    error = read_error(path)

    assert [(c.sheet, c.row, c.column) for c in error.cell_errors] == [("Project", 2, "Data Date")]


def test_s2_no_partial_project_and_no_file_written(tmp_path):
    activities, links = chain(3)
    activities[2]["total_float"] = "lots"
    path = write_workbook(tmp_path / "programme.xlsx", activities=activities, relationships=links)
    before = path.read_bytes()

    with pytest.raises(TemplateError):
        read_programme(path)

    assert path.read_bytes() == before
    assert sorted(p.name for p in tmp_path.iterdir()) == ["programme.xlsx"]


def test_s2_message_lists_every_problem(tmp_path):
    activities, links = chain(3)
    activities[0]["duration"] = "x"
    activities[1]["duration"] = "y"
    path = write_workbook(tmp_path / "programme.xlsx", activities=activities, relationships=links)

    text = str(read_error(path))

    assert text.startswith("The programme template cannot be read; no report was written.")
    assert text.count("Unreadable cell:") == 2


# --- Bozuk dosya (TEST_PLAN bölüm 5, madde 7) ---------------------------------------------------

def _zip_without_workbook(path):
    import zipfile

    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("notes.txt", "not a workbook")


@pytest.mark.parametrize("kind", ["empty", "text", "zip_without_workbook"])
def test_s2_corrupt_xlsx_is_a_template_error(tmp_path, kind):
    path = tmp_path / "programme.xlsx"
    if kind == "empty":
        path.write_bytes(b"")
    elif kind == "text":
        path.write_text("Activity ID;Activity Name", encoding="utf-8")
    else:
        _zip_without_workbook(path)

    error = read_error(path)

    assert error.missing_sheets == [] and error.missing_columns == []
    assert len(error.cell_errors) == 1
    cell = error.cell_errors[0]
    assert (cell.row, cell.value) == (0, "programme.xlsx")
    assert "not a readable Excel workbook" in str(error)
    assert "Unreadable file: programme.xlsx is not a readable Excel workbook" in str(error)
    assert path.exists()
