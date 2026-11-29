# SQC-FILE
# module:   tests
# owner:    aysu            second: esra
# story:    S1, S2
# contract: 02#5.4 template.py, clean.py
# depends:  graph.models
# status:   wip
"""Reader'ın şablon tanımı (`reader/template.py`) ve temizleme kuralları (`reader/clean.py`) için testler.

Görev AYS-1'in kabul ölçütü: her temizleme kuralının bir testi var ve `COLUMNS` 19 gerekli sütun içeriyor.
Beklenen değerler `reader/TEMPLATE.md` bölüm 4'ten gelir. Veriler sentetiktir.
"""

from __future__ import annotations

import dataclasses
from datetime import date, datetime

import pytest

from graph.models import Activity, Project, Relationship
from reader.clean import (
    clean_activity_id,
    normalise_constraint,
    normalise_relationship_type,
    normalise_status,
    normalise_type,
    parse_date,
    parse_duration,
    parse_number,
)
from reader.template import COLUMNS, SHEETS, Column, header_key


# --- template.py --------------------------------------------------------------------------------

def test_sheets_are_the_three_template_sheets_in_order():
    assert SHEETS == ("Project", "Activities", "Relationships")


def test_columns_has_19_required_columns():
    assert len(COLUMNS) == 19
    assert all(column.required for column in COLUMNS)
    assert all(column.sheet in SHEETS for column in COLUMNS)


def test_columns_per_sheet_match_02_section_6_1():
    per_sheet = {sheet: [c.header for c in COLUMNS if c.sheet == sheet] for sheet in SHEETS}
    assert per_sheet["Project"] == ["Project Name", "Data Date"]
    assert len(per_sheet["Activities"]) == 13
    assert per_sheet["Relationships"] == ["Predecessor", "Successor", "Relationship Type", "Lag"]


def test_column_fields_are_dataclass_fields_of_graph_models():
    # Reader'ın çıktısı Eylem'in sınıflarıdır; alan adı yanlışsa Project kurulamaz.
    fields = {
        "Project": {f.name for f in dataclasses.fields(Project)},
        "Activities": {f.name for f in dataclasses.fields(Activity)},
        "Relationships": {f.name for f in dataclasses.fields(Relationship)},
    }
    for column in COLUMNS:
        assert column.field in fields[column.sheet], column


def test_fields_are_unique_per_sheet():
    for sheet in SHEETS:
        names = [c.field for c in COLUMNS if c.sheet == sheet]
        assert len(names) == len(set(names)), sheet


def test_no_two_columns_on_a_sheet_share_a_header_or_alias():
    # Aynı başlık iki sütuna eşlenebilseydi reader hangisinin kastedildiğini tahmin etmek zorunda kalırdı.
    for sheet in SHEETS:
        seen: dict[str, str] = {}
        for column in (c for c in COLUMNS if c.sheet == sheet):
            for text in (column.header, *column.aliases):
                key = header_key(text)
                assert key not in seen, f"{sheet}: {text!r} used by {seen.get(key)} and {column.field}"
                seen[key] = column.field


def test_column_is_frozen():
    with pytest.raises(dataclasses.FrozenInstanceError):
        COLUMNS[0].header = "Other"  # type: ignore[misc]
    assert isinstance(COLUMNS[0], Column)


@pytest.mark.parametrize("text", ["Total Float", "total float", "  TOTAL FLOAT ", "Total   Float"])
def test_header_key_ignores_case_and_spaces(text):
    assert header_key(text) == header_key("Total Float")


def test_header_key_treats_turkish_dotted_and_dotless_i_alike():
    assert header_key("İLİŞKİ TÜRÜ") == header_key("İlişki Türü")


# --- parse_duration -----------------------------------------------------------------------------

@pytest.mark.parametrize(
    "value",
    [12, 12.0, "12", "12d", "12 d", "12D", "12 day", "12 days", "12 Days", "12 gün", "12 GÜN", "12 iş günü", " 12 "],
)
def test_parse_duration_accepted_forms(value):
    assert parse_duration(value) == 12.0


@pytest.mark.parametrize("value, expected", [("12.5", 12.5), ("12,5", 12.5), (0, 0.0), ("0d", 0.0)])
def test_parse_duration_decimals_and_zero(value, expected):
    assert parse_duration(value) == expected


@pytest.mark.parametrize(
    "value",
    ["", None, "-3", -1, "12h", "96 hours", "12 saat", "12 ed", "12 edays", "2w", "1 mo",
     "12?", "12 days?", "twelve", "1.200", True, datetime(2026, 11, 1)],
)
def test_parse_duration_rejects_unreadable_values(value):
    with pytest.raises(ValueError):
        parse_duration(value)


def test_parse_duration_hours_message_names_the_problem():
    with pytest.raises(ValueError, match="hours"):
        parse_duration("12h")


# --- parse_number (total float, lag) ------------------------------------------------------------

@pytest.mark.parametrize(
    "value, expected",
    [("-3", -3.0), ("-3d", -3.0), ("-3 gün", -3.0), (-2.5, -2.5), ("5 gün", 5.0), ("44", 44.0), ("+2d", 2.0)],
)
def test_parse_number_accepts_negative_and_units(value, expected):
    assert parse_number(value) == expected


@pytest.mark.parametrize("value", [None, "", "   "])
def test_parse_number_blank_is_none(value):
    assert parse_number(value) is None


@pytest.mark.parametrize("value", ["abc", "8h", "3 weeks", "NA"])
def test_parse_number_rejects_unreadable_values(value):
    with pytest.raises(ValueError):
        parse_number(value)


# --- parse_date ---------------------------------------------------------------------------------

@pytest.mark.parametrize(
    "value",
    [
        datetime(2026, 11, 1, 8, 0),       # openpyxl tarih hücresini datetime olarak verir
        date(2026, 11, 1),
        "2026-11-01",
        "2026-11-01 08:00",
        "01.11.2026",
        "1.11.2026",
        "01-Nov-26",
        "01-Nov-2026",
        "01-nov-26 08:00",
        "01-Nov-26 A",
        "01-Nov-26*",
        "01-Nov-26 08:00 A",
    ],
)
def test_parse_date_accepted_forms(value):
    assert parse_date(value) == date(2026, 11, 1)


@pytest.mark.parametrize("value", [None, "", "  ", "NA", "N/A", "na", "-"])
def test_parse_date_blank_is_none(value):
    assert parse_date(value) is None


@pytest.mark.parametrize(
    "value", ["01/11/2026", "11/01/2026", "31.02.2026", "2026-13-01", "01-Abc-26", "tomorrow", 46000, 46000.0]
)
def test_parse_date_rejects_unreadable_or_ambiguous_values(value):
    with pytest.raises(ValueError):
        parse_date(value)


def test_parse_date_slash_message_says_ambiguous():
    with pytest.raises(ValueError, match="ambiguous"):
        parse_date("01/11/2026")


# --- Kanonik tür, durum, ilişki türü ------------------------------------------------------------

@pytest.mark.parametrize(
    "value, expected",
    [
        ("Task", "Task"), ("task", "Task"), ("Task Dependent", "Task"), ("Resource Dependent", "Task"),
        ("Görev", "Task"),
        ("Milestone", "Milestone"), ("Start Milestone", "Milestone"), ("Finish Milestone", "Milestone"),
        ("Kilometre Taşı", "Milestone"), ("KILOMETRE TAŞI", "Milestone"),
        ("Level of Effort", "Level of Effort"), ("LOE", "Level of Effort"),
        ("Summary", "Summary"), ("WBS Summary", "Summary"), ("Özet", "Summary"),
    ],
)
def test_normalise_type(value, expected):
    assert normalise_type(value) == expected


@pytest.mark.parametrize(
    "value, expected",
    [
        ("Not Started", "Not Started"), ("not started", "Not Started"), ("Başlamadı", "Not Started"),
        ("In Progress", "In Progress"), ("In-Progress", "In Progress"), ("Started", "In Progress"),
        ("Devam Ediyor", "In Progress"),
        ("Complete", "Complete"), ("Completed", "Complete"), ("COMPLETED", "Complete"), ("Tamamlandı", "Complete"),
        ("TAMAMLANDI", "Complete"),
    ],
)
def test_normalise_status(value, expected):
    assert normalise_status(value) == expected


@pytest.mark.parametrize(
    "value, expected",
    [
        ("FS", "FS"), ("fs", "FS"), ("PR_FS", "FS"), ("Finish to Start", "FS"), ("Finish-to-Start", "FS"), ("BB", "FS"),
        ("SS", "SS"), ("PR_SS", "SS"), ("Start to Start", "SS"),
        ("FF", "FF"), ("PR_FF", "FF"), ("Finish to Finish", "FF"),
        ("SF", "SF"), ("PR_SF", "SF"), ("Start to Finish", "SF"),
    ],
)
def test_normalise_relationship_type(value, expected):
    assert normalise_relationship_type(value) == expected


@pytest.mark.parametrize(
    "function, value",
    [
        (normalise_type, "Hammock"), (normalise_type, ""), (normalise_type, None),
        (normalise_status, "Suspended"), (normalise_status, "50%"), (normalise_status, None),
        (normalise_relationship_type, "XX"), (normalise_relationship_type, ""),
    ],
)
def test_unknown_canonical_value_raises(function, value):
    with pytest.raises(ValueError):
        function(value)


# --- Kısıtlar -----------------------------------------------------------------------------------

HARD_CONSTRAINTS = [
    "Must Start On", "Must Finish On", "Start No Later Than",
    "Finish No Later Than", "Mandatory Start", "Mandatory Finish",
]


@pytest.mark.parametrize("value", HARD_CONSTRAINTS)
def test_hard_constraints_keep_exact_spelling(value):
    # Kontrol 5'in düzenli ifadesi büyük/küçük harfe duyarlıdır; yazım birebir 02 bölüm 3'teki gibi olmalı.
    assert normalise_constraint(value) == value


@pytest.mark.parametrize(
    "value, expected",
    [
        ("must start on", "Must Start On"), ("  MUST FINISH ON ", "Must Finish On"),
        ("Start On", "Must Start On"), ("Finish On", "Must Finish On"),
        ("Start On or Before", "Start No Later Than"), ("Finish On or Before", "Finish No Later Than"),
        ("mandatory   start", "Mandatory Start"),
    ],
)
def test_hard_constraint_spellings_become_canonical(value, expected):
    assert normalise_constraint(value) == expected


@pytest.mark.parametrize(
    "value, expected",
    [("  Start On or After ", "Start On or After"), ("As Soon As Possible", "As Soon As Possible")],
)
def test_other_constraints_are_kept_trimmed(value, expected):
    assert normalise_constraint(value) == expected


@pytest.mark.parametrize("value", [None, "", "  ", "NA", "None"])
def test_no_constraint_is_none(value):
    assert normalise_constraint(value) is None


# --- Activity ID --------------------------------------------------------------------------------

@pytest.mark.parametrize(
    "value, expected",
    [("A1020", "A1020"), (" A 1020 ", "A1020"), (1020, "1020"), (1020.0, "1020"), ("WP-1.2_a", "WP-1.2_a")],
)
def test_clean_activity_id(value, expected):
    assert clean_activity_id(value) == expected


@pytest.mark.parametrize("value", [None, "", "   ", "A/1020", "A#1", "Ağ1", "A&B", True])
def test_clean_activity_id_rejects_unusable_values(value):
    with pytest.raises(ValueError):
        clean_activity_id(value)
