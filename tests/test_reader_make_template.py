# SQC-FILE
# module:   tests
# owner:    aysu            second: esra
# story:    S1
# contract: 02#5.4 make_template
# depends:  reader.make_template, reader.read, reader.template
# status:   wip
"""Boş şablon üreticisi (`python -m reader.make_template`) için testler. Dosyalar `tmp_path`'e yazılır."""

from __future__ import annotations

from datetime import date, datetime

import pytest
from openpyxl import load_workbook

from reader.errors import TemplateError
from reader.make_template import main, write_empty_template
from reader.read import read_programme
from reader.template import COLUMNS, SHEETS


def test_empty_template_has_three_sheets_and_19_headers(tmp_path):
    path = write_empty_template(tmp_path / "template.xlsx")

    workbook = load_workbook(path)
    assert workbook.sheetnames == list(SHEETS)
    written = [(ws.title, cell.value) for ws in workbook.worksheets for cell in ws[1]]
    assert written == [(c.sheet, c.header) for c in COLUMNS]
    assert len(written) == 19
    assert all(ws.max_row == 1 for ws in workbook.worksheets)


def test_reader_finds_every_column_of_the_empty_template(tmp_path):
    # Boş şablonda başlık eksiği yoktur; yalnızca Project değerleri boş olduğu için hücre hatası çıkar.
    path = write_empty_template(tmp_path / "template.xlsx")

    with pytest.raises(TemplateError) as info:
        read_programme(path)

    assert info.value.missing_sheets == []
    assert info.value.missing_columns == []
    assert {(c.sheet, c.column) for c in info.value.cell_errors} == {
        ("Project", "Project Name"), ("Project", "Data Date"),
    }


def test_filled_template_is_read(tmp_path):
    path = write_empty_template(tmp_path / "template.xlsx")
    workbook = load_workbook(path)
    workbook["Project"].append(["Example project", datetime(2026, 11, 1)])
    workbook["Activities"].append(
        ["A1", "Example activity", "Task", "Not Started", 5, None, None, None, None, None, None, None, None]
    )
    workbook.save(path)

    project = read_programme(path)

    assert (project.name, project.data_date) == ("Example project", date(2026, 11, 1))
    assert [a.id for a in project.activities] == ["A1"]
    assert project.relationships == []


def test_existing_file_is_not_overwritten(tmp_path):
    path = tmp_path / "template.xlsx"
    path.write_bytes(b"keep me")

    with pytest.raises(FileExistsError):
        write_empty_template(path)
    assert path.read_bytes() == b"keep me"


def test_command_writes_the_template(tmp_path, capsys):
    path = tmp_path / "template.xlsx"

    assert main([str(path)]) == 0
    assert path.exists()
    assert "Template written" in capsys.readouterr().out


def test_command_refuses_existing_file_and_wrong_suffix(tmp_path, capsys):
    existing = tmp_path / "template.xlsx"
    existing.write_bytes(b"keep me")

    assert main([str(existing)]) == 1
    assert main([str(tmp_path / "template.csv")]) == 2
    assert existing.read_bytes() == b"keep me"
    assert "Error" in capsys.readouterr().err
