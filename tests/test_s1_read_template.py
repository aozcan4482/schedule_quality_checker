# SQC-FILE
# module:   tests
# owner:    aysu            second: esra
# story:    S1
# contract: 02#5.4 read_programme
# depends:  reader.read, reader.template, graph.models
# status:   wip
"""S1 kabul testi: bütün sütunları olan şablon okunur, sayılar beklenenle aynıdır, ilişki sırası korunur.

Şablonlar bu dosyadaki `write_workbook` ile `tmp_path`'e yazılır; veriler sentetiktir. Mehmet'in üreteci
(`tests.synthetic.write_template`, MMS-2) main'e girince S1'in 200 aktiviteli testi onunla da çalıştırılacak.
"""

from __future__ import annotations

from datetime import date, datetime
from pathlib import Path

import pytest

from graph.models import Activity, Project, Relationship
from reader.read import read_programme
from reader.template import COLUMNS, SHEETS

# Sütun sırası COLUMNS'taki gibidir; testler satırları alan adlarıyla yazar.
FIELDS = {sheet: [c.field for c in COLUMNS if c.sheet == sheet] for sheet in SHEETS}


def headers(sheet: str, style: str = "default") -> list[str]:
    """Bir sayfanın başlıkları: varsayılan başlıklar ya da her sütunun ilk diğer yazımı."""
    return [c.header if style == "default" else c.aliases[0] for c in COLUMNS if c.sheet == sheet]


def write_workbook(
    path: Path,
    project: dict | None = None,
    activities: list[dict] | None = None,
    relationships: list[dict] | None = None,
    *,
    style: str = "default",
    drop: tuple[tuple[str, str], ...] = (),
    drop_sheets: tuple[str, ...] = (),
    project_layout: str = "horizontal",
) -> Path:
    """Test şablonu yazar. Satırlar alan adı -> değer sözlükleridir; eksik alan boş hücre olur.

    `drop` (sayfa, alan) çiftlerinin sütunlarını yazmaz; `drop_sheets` sayfaları yazmaz.
    """
    from openpyxl import Workbook

    project = project if project is not None else {"name": "Synthetic project", "data_date": datetime(2026, 11, 1)}
    data = {
        SHEETS[0]: [project],
        SHEETS[1]: activities or [],
        SHEETS[2]: relationships or [],
    }
    workbook = Workbook()
    workbook.remove(workbook.active)
    for sheet in SHEETS:
        if sheet in drop_sheets:
            continue
        ws = workbook.create_sheet(sheet)
        kept = [
            (field, header)
            for field, header in zip(FIELDS[sheet], headers(sheet, style))
            if (sheet, field) not in drop
        ]
        if sheet == SHEETS[0] and project_layout == "vertical":
            for field, header in kept:
                ws.append([header, project.get(field)])
            continue
        ws.append([header for _, header in kept])
        for row in data[sheet]:
            ws.append([row.get(field) for field, _ in kept])
    workbook.save(path)
    return path


def activity_row(n: int, **overrides) -> dict:
    """n. sentetik aktivite: bütün 19 sütunun Activities kısmı dolu."""
    row = {
        "id": f"A{n:04d}",
        "name": f"Activity {n}",
        "activity_type": "Task",
        "status": "Not Started",
        "duration": 5,
        "start": datetime(2026, 11, 2),
        "finish": datetime(2026, 11, 6),
        "actual_start": None,
        "actual_finish": None,
        "total_float": 10,
        "constraint_type": None,
        "baseline_finish": datetime(2026, 11, 6),
        "resource": "Crew 1",
    }
    row.update(overrides)
    return row


def chain(count: int) -> tuple[list[dict], list[dict]]:
    """count aktivitelik zincir: A0001 -> A0002 -> ... (FS, lag 0)."""
    activities = [activity_row(n) for n in range(1, count + 1)]
    links = [
        {"predecessor": f"A{n:04d}", "successor": f"A{n + 1:04d}", "relationship_type": "FS", "lag": 0}
        for n in range(1, count)
    ]
    return activities, links


# --- S1: bütün sütunları olan şablon ----------------------------------------------------------

def test_s1_200_activity_template_counts_match(tmp_path):
    activities, links = chain(200)
    path = write_workbook(tmp_path / "programme.xlsx", activities=activities, relationships=links)

    project = read_programme(path)

    assert isinstance(project, Project)
    assert project.name == "Synthetic project"
    assert project.data_date == date(2026, 11, 1)
    assert len(project.activities) == 200
    assert len(project.relationships) == 199


def test_s1_relationship_order_is_kept(tmp_path):
    activities, links = chain(30)
    links.reverse()
    path = write_workbook(tmp_path / "programme.xlsx", activities=activities, relationships=links)

    project = read_programme(path)

    assert [(r.predecessor, r.successor) for r in project.relationships] == [
        (row["predecessor"], row["successor"]) for row in links
    ]
    assert [a.id for a in project.activities] == [row["id"] for row in activities]


def test_s1_every_field_is_read_and_cleaned(tmp_path):
    activities = [
        activity_row(
            1, id=" A 0001 ", name="Excavation", activity_type="Task Dependent", status="Completed",
            duration="12 gün", start="01.11.2026", finish="16-Nov-26 A", actual_start=datetime(2026, 11, 1, 8, 0),
            actual_finish="2026-11-16", total_float="-3d", constraint_type="Start On", baseline_finish="NA",
            resource="  Crew 1 ",
        ),
        activity_row(2, activity_type="Finish Milestone", duration=0, total_float=None, resource=None),
    ]
    links = [{"predecessor": "A0001", "successor": "A0002", "relationship_type": "PR_SS", "lag": "2d"}]
    path = write_workbook(tmp_path / "programme.xlsx", activities=activities, relationships=links)

    project = read_programme(path)

    assert project.activities[0] == Activity(
        id="A0001", name="Excavation", activity_type="Task", status="Complete", duration=12.0,
        start=date(2026, 11, 1), finish=date(2026, 11, 16), actual_start=date(2026, 11, 1),
        actual_finish=date(2026, 11, 16), total_float=-3.0, constraint_type="Must Start On",
        baseline_finish=None, resource="Crew 1",
    )
    second = project.activities[1]
    assert (second.activity_type, second.duration) == ("Milestone", 0.0)
    assert (second.total_float, second.resource) == (None, None)
    assert project.relationships == [Relationship("A0001", "A0002", "SS", 2.0)]


def test_s1_empty_lag_is_zero(tmp_path):
    activities, links = chain(2)
    links[0]["lag"] = None
    path = write_workbook(tmp_path / "programme.xlsx", activities=activities, relationships=links)

    assert read_programme(path).relationships[0].lag == 0.0


def test_s1_blank_rows_are_skipped(tmp_path):
    activities, links = chain(3)
    path = write_workbook(
        tmp_path / "programme.xlsx",
        activities=[activities[0], {}, activities[1], {}, activities[2]],
        relationships=[links[0], {}, links[1]],
    )

    project = read_programme(path)

    assert [a.id for a in project.activities] == ["A0001", "A0002", "A0003"]
    assert len(project.relationships) == 2


def test_s1_headers_ignore_case_and_spaces(tmp_path):
    from openpyxl import load_workbook

    activities, links = chain(3)
    path = write_workbook(tmp_path / "programme.xlsx", activities=activities, relationships=links)
    workbook = load_workbook(path)
    for ws in workbook.worksheets:
        for cell in ws[1]:
            if isinstance(cell.value, str):
                cell.value = f"  {cell.value.upper()} "
    workbook.save(path)

    project = read_programme(path)

    assert len(project.activities) == 3
    assert project.name == "Synthetic project"


def test_s1_extra_columns_and_sheets_are_ignored(tmp_path):
    from openpyxl import load_workbook

    activities, links = chain(3)
    path = write_workbook(tmp_path / "programme.xlsx", activities=activities, relationships=links)
    workbook = load_workbook(path)
    ws = workbook["Activities"]
    ws.cell(row=1, column=ws.max_column + 1, value="WBS")
    workbook.create_sheet("Notes")["A1"] = "anything"
    workbook.save(path)

    assert len(read_programme(path).activities) == 3


def test_s1_alternative_headers_give_the_same_project(tmp_path):
    activities, links = chain(5)
    default = read_programme(write_workbook(tmp_path / "a.xlsx", activities=activities, relationships=links))
    aliases = read_programme(
        write_workbook(tmp_path / "b.xlsx", activities=activities, relationships=links, style="aliases")
    )
    assert aliases == default


def test_s1_vertical_project_sheet(tmp_path):
    activities, links = chain(2)
    path = write_workbook(
        tmp_path / "programme.xlsx", activities=activities, relationships=links, project_layout="vertical"
    )

    project = read_programme(path)

    assert (project.name, project.data_date) == ("Synthetic project", date(2026, 11, 1))


def test_s1_reader_does_not_change_the_file(tmp_path):
    activities, links = chain(5)
    path = write_workbook(tmp_path / "programme.xlsx", activities=activities, relationships=links)
    before = path.read_bytes()

    read_programme(path)

    assert path.read_bytes() == before
    assert sorted(p.name for p in tmp_path.iterdir()) == ["programme.xlsx"]


@pytest.mark.parametrize("as_text", [True, False])
def test_s1_accepts_path_and_string(tmp_path, as_text):
    activities, links = chain(2)
    path = write_workbook(tmp_path / "programme.xlsx", activities=activities, relationships=links)
    assert len(read_programme(str(path) if as_text else path).activities) == 2
