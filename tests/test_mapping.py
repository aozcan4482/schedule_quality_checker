# SQC-FILE
# module:   tests
# owner:    eylem           second: burak
# story:    S1
# contract: 02#3, 02#4, 02#5.1
# depends:  graph.models.programme_to_graph, graph.vocabulary, graph/schedule.ttl, reader.read, tests.synthetic
# status:   stable
"""Mapper'ın (graph.models.programme_to_graph) grafiğe ne yazdığının testleri.

Görev EYL-2. Denetlenenler:
    1. Her Activity alanı doğru özelliğe, doğru değerle ve doğru veri türüyle gidiyor.
    2. Boş alan için üçlü yazılmıyor (kontrol 11 ve 14'ün Not Applicable kararı buna dayanır, 02 bölüm 4).
    3. IncompleteActivity ve PositiveDurationActivity türleri K-002'ye uygun.
    4. relationship_<n> sırası Project.relationships sırası; predecessor ve successor aktivite IRI'si.
    5. Mapper'ın yazdığı her değerin türü graph/schedule.ttl'deki rdfs:range ile aynı
       (PR #20 review'u, Burak'ın 2. notu).
    6. S1'in grafik tarafı (EYL-3): 200 aktiviteli sentetik program Excel'e yazılıp reader'dan okununca
       grafikteki sched:Activity ve sched:Relationship sayıları programdakiyle aynı.

Bütün veriler sentetiktir.

Çalıştırma (proje klasöründe, .venv aktifken):
    python -m pytest -q tests/test_mapping.py
"""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pytest
import rdflib
from rdflib import RDF, RDFS, Graph, Literal, URIRef

from graph.models import Activity, Project, Relationship, programme_to_graph
from graph.vocabulary import (
    ACTIVITY,
    ACTIVITY_ID,
    ACTIVITY_NAME,
    ACTIVITY_TYPE,
    ACTUAL_FINISH,
    ACTUAL_START,
    BASELINE_FINISH,
    CONSTRAINT_TYPE,
    DATA_DATE,
    DURATION,
    FINISH_DATE,
    INCOMPLETE_ACTIVITY,
    LAG,
    POSITIVE_DURATION_ACTIVITY,
    PREDECESSOR,
    PROJECT,
    PROJECT_NAME,
    RELATIONSHIP,
    RELATIONSHIP_TYPE,
    RESOURCE,
    SCHED,
    START_DATE,
    STATUS,
    SUCCESSOR,
    TOTAL_FLOAT,
)
from reader.read import read_programme
from tests.synthetic import generate_programme, write_template

# XSD modül düzeyinde tutulmaz: pytest toplama sırasında her modül nesnesine getattr yapar ve
# rdflib'in XSD ad alanı bilinmeyen adlarda uyarı verir. Bu yüzden yalnızca üç IRI alınır.
XSD_STRING = rdflib.XSD.string
XSD_DECIMAL = rdflib.XSD.decimal
XSD_DATE = rdflib.XSD.date

SCHEDULE_TTL = Path(__file__).resolve().parent.parent / "graph" / "schedule.ttl"
PROJECT_IRI = URIRef(f"{SCHED}project_main")
DATA_DAY = date(2026, 11, 1)


def activity_iri(activity_id: str) -> URIRef:
    return URIRef(f"{SCHED}activity_{activity_id}")


def relationship_iri(n: int) -> URIRef:
    return URIRef(f"{SCHED}relationship_{n}")


def full_activity() -> Activity:
    """Bütün alanları dolu bir aktivite (sentetik)."""
    return Activity(
        id="A100",
        name="Pour slab level 2",
        activity_type="Task",
        status="In Progress",
        duration=12.5,
        start=date(2026, 10, 20),
        finish=date(2026, 11, 10),
        actual_start=date(2026, 10, 21),
        actual_finish=None,
        total_float=-3.0,
        constraint_type="Must Finish On",
        baseline_finish=date(2026, 11, 5),
        resource="Concrete crew",
    )


def finished_activity() -> Activity:
    """actual_finish'i dolu, tamamlanmış bir aktivite (sentetik)."""
    return Activity(
        id="A101",
        name="Formwork level 2",
        activity_type="Task",
        status="Complete",
        duration=5,
        start=date(2026, 10, 10),
        finish=date(2026, 10, 15),
        actual_start=date(2026, 10, 10),
        actual_finish=date(2026, 10, 16),
        total_float=0.0,
        baseline_finish=date(2026, 10, 15),
        resource="Carpenters",
    )


def bare_activity() -> Activity:
    """Yalnızca zorunlu alanları dolu bir aktivite (sentetik)."""
    return Activity(id="A200", name="Bare task", activity_type="Task", status="Not Started", duration=4)


def project_of(*activities: Activity, relationships: list[Relationship] | None = None) -> Project:
    return Project(
        name="Synthetic mapping project",
        data_date=DATA_DAY,
        activities=list(activities),
        relationships=relationships or [],
    )


def only_literal(graph: Graph, subject: URIRef, prop: URIRef) -> Literal:
    values = list(graph.objects(subject, prop))
    assert len(values) == 1, f"{prop}: tek bir değer beklenirken {len(values)} bulundu"
    assert isinstance(values[0], Literal)
    return values[0]


# --- 1. Her alan doğru özelliğe, değere ve veri türüne -----------------------

@pytest.fixture(scope="module")
def full_graph() -> Graph:
    return programme_to_graph(project_of(full_activity(), finished_activity()))


@pytest.mark.parametrize(
    ("prop", "expected", "datatype"),
    [
        (ACTIVITY_ID, "A100", XSD_STRING),
        (ACTIVITY_NAME, "Pour slab level 2", XSD_STRING),
        (ACTIVITY_TYPE, "Task", XSD_STRING),
        (STATUS, "In Progress", XSD_STRING),
        (DURATION, 12.5, XSD_DECIMAL),
        (START_DATE, date(2026, 10, 20), XSD_DATE),
        (FINISH_DATE, date(2026, 11, 10), XSD_DATE),
        (ACTUAL_START, date(2026, 10, 21), XSD_DATE),
        (TOTAL_FLOAT, -3.0, XSD_DECIMAL),
        (CONSTRAINT_TYPE, "Must Finish On", XSD_STRING),
        (BASELINE_FINISH, date(2026, 11, 5), XSD_DATE),
        (RESOURCE, "Concrete crew", XSD_STRING),
        (DATA_DATE, DATA_DAY, XSD_DATE),
    ],
)
def test_s1_activity_field_goes_to_its_property(full_graph, prop, expected, datatype):
    literal = only_literal(full_graph, activity_iri("A100"), prop)
    assert literal.datatype == datatype
    value = literal.toPython()
    if isinstance(expected, float):
        assert float(value) == expected
    else:
        assert value == expected


def test_s1_actual_finish_goes_to_its_property(full_graph):
    literal = only_literal(full_graph, activity_iri("A101"), ACTUAL_FINISH)
    assert literal.datatype == XSD_DATE
    assert literal.toPython() == date(2026, 10, 16)


def test_s1_activity_iri_and_type(full_graph):
    for activity_id in ("A100", "A101"):
        assert (activity_iri(activity_id), RDF.type, ACTIVITY) in full_graph


def test_s1_project_triples():
    graph = programme_to_graph(project_of(bare_activity()))
    assert (PROJECT_IRI, RDF.type, PROJECT) in graph
    assert only_literal(graph, PROJECT_IRI, PROJECT_NAME).toPython() == "Synthetic mapping project"
    data_date = only_literal(graph, PROJECT_IRI, DATA_DATE)
    assert data_date.datatype == XSD_DATE and data_date.toPython() == DATA_DAY
    assert len(set(graph.subjects(RDF.type, PROJECT))) == 1


def test_s1_constraint_and_resource_are_stripped():
    activity = full_activity()
    activity.constraint_type = "  Must Finish On  "
    activity.resource = " Concrete crew "
    graph = programme_to_graph(project_of(activity))
    assert only_literal(graph, activity_iri("A100"), CONSTRAINT_TYPE).toPython() == "Must Finish On"
    assert only_literal(graph, activity_iri("A100"), RESOURCE).toPython() == "Concrete crew"


# --- 2. Boş alan için üçlü yok -----------------------------------------------

OPTIONAL_PROPERTIES = [
    TOTAL_FLOAT,
    START_DATE,
    FINISH_DATE,
    ACTUAL_START,
    ACTUAL_FINISH,
    BASELINE_FINISH,
    CONSTRAINT_TYPE,
    RESOURCE,
]


@pytest.mark.parametrize("prop", OPTIONAL_PROPERTIES)
def test_s1_empty_field_writes_no_triple(prop):
    graph = programme_to_graph(project_of(bare_activity()))
    assert list(graph.objects(activity_iri("A200"), prop)) == []


@pytest.mark.parametrize("blank", ["", "   "])
def test_s1_blank_constraint_and_resource_write_no_triple(blank):
    activity = bare_activity()
    activity.constraint_type = blank
    activity.resource = blank
    graph = programme_to_graph(project_of(activity))
    assert list(graph.objects(activity_iri("A200"), CONSTRAINT_TYPE)) == []
    assert list(graph.objects(activity_iri("A200"), RESOURCE)) == []


def test_s1_required_fields_are_always_written():
    graph = programme_to_graph(project_of(bare_activity()))
    for prop in (ACTIVITY_ID, ACTIVITY_NAME, ACTIVITY_TYPE, STATUS, DURATION, DATA_DATE):
        only_literal(graph, activity_iri("A200"), prop)


def test_s1_zero_float_is_written_not_dropped():
    """0 bir değerdir, boş değil: kontrol 7 ve 6 için yazılmalı."""
    graph = programme_to_graph(project_of(finished_activity()))
    assert float(only_literal(graph, activity_iri("A101"), TOTAL_FLOAT).toPython()) == 0.0


# --- 3. K-002: IncompleteActivity ve PositiveDurationActivity ----------------

@pytest.mark.parametrize(
    ("activity_type", "status", "duration", "incomplete", "positive"),
    [
        ("Task", "Not Started", 5, True, True),
        ("Task", "In Progress", 5, True, True),
        ("Task", "Not Started", 0, True, False),
        ("Task", "Complete", 5, False, False),
        ("Task", "Completed", 5, False, False),
        ("Milestone", "Not Started", 0, False, False),
        ("Level of Effort", "In Progress", 20, False, False),
        ("Summary", "In Progress", 30, False, False),
    ],
)
def test_s1_k002_mapper_types(activity_type, status, duration, incomplete, positive):
    activity = Activity(id="K1", name="K-002 case", activity_type=activity_type, status=status, duration=duration)
    graph = programme_to_graph(project_of(activity))
    assert ((activity_iri("K1"), RDF.type, INCOMPLETE_ACTIVITY) in graph) is incomplete
    assert ((activity_iri("K1"), RDF.type, POSITIVE_DURATION_ACTIVITY) in graph) is positive
    assert (activity_iri("K1"), RDF.type, ACTIVITY) in graph


# --- 4. İlişkiler: sıra ve aktivite IRI'leri ---------------------------------

def test_s1_relationship_order_and_links():
    activities = [Activity(id=f"R{i}", name=f"Task {i}", status="Not Started", duration=1) for i in range(1, 5)]
    relationships = [
        Relationship(predecessor="R3", successor="R4", relationship_type="SS", lag=2.0),
        Relationship(predecessor="R1", successor="R2", relationship_type="FS", lag=0.0),
        Relationship(predecessor="R2", successor="R3", relationship_type="FF", lag=-1.5),
    ]
    graph = programme_to_graph(project_of(*activities, relationships=relationships))

    assert len(set(graph.subjects(RDF.type, RELATIONSHIP))) == 3
    for n, rel in enumerate(relationships, start=1):
        iri = relationship_iri(n)
        assert (iri, RDF.type, RELATIONSHIP) in graph
        assert graph.value(iri, PREDECESSOR) == activity_iri(rel.predecessor)
        assert graph.value(iri, SUCCESSOR) == activity_iri(rel.successor)
        rel_type = only_literal(graph, iri, RELATIONSHIP_TYPE)
        assert rel_type.datatype == XSD_STRING and rel_type.toPython() == rel.relationship_type
        lag = only_literal(graph, iri, LAG)
        assert lag.datatype == XSD_DECIMAL and float(lag.toPython()) == rel.lag


def test_s1_relationship_ends_are_activity_nodes():
    activities = [Activity(id="P1", name="First", duration=1), Activity(id="P2", name="Second", duration=1)]
    graph = programme_to_graph(project_of(*activities, relationships=[Relationship("P1", "P2")]))
    for end in (graph.value(relationship_iri(1), PREDECESSOR), graph.value(relationship_iri(1), SUCCESSOR)):
        assert isinstance(end, URIRef)
        assert (end, RDF.type, ACTIVITY) in graph


def test_s1_default_lag_is_written_as_zero():
    activities = [Activity(id="P1", name="First", duration=1), Activity(id="P2", name="Second", duration=1)]
    graph = programme_to_graph(project_of(*activities, relationships=[Relationship("P1", "P2")]))
    lag = only_literal(graph, relationship_iri(1), LAG)
    assert float(lag.toPython()) == 0.0


# --- 5. Mapper çıktısı ile schedule.ttl'deki rdfs:range ----------------------

def test_mapper_values_match_vocabulary_ranges():
    """Mapper'ın yazdığı her sched: değeri, schedule.ttl'deki rdfs:range'e uyar.

    Literal'in veri türü range ile aynı olmalı; IRI ise range sınıfının bir örneği olmalı.
    PR #20 review'u: range'i yanlış bir türe değiştirmek bu testi kırar.
    """
    activities = [full_activity(), finished_activity()]
    relationships = [Relationship("A101", "A100", relationship_type="FS", lag=1.0)]
    graph = programme_to_graph(project_of(*activities, relationships=relationships))
    vocabulary = Graph().parse(SCHEDULE_TTL, format="turtle")

    checked = set()
    for subject, prop, value in graph:
        if prop == RDF.type:
            continue
        expected = vocabulary.value(prop, RDFS.range)
        assert expected is not None, f"{prop}: schedule.ttl'de rdfs:range yok"
        if isinstance(value, Literal):
            assert value.datatype == expected, f"{prop}: {value.datatype} yazıldı, range {expected}"
        else:
            assert (value, RDF.type, expected) in graph, f"{prop}: {value} bir {expected} değil"
        checked.add(prop)

    # Bu programda mapper'ın yazabildiği 19 özelliğin hepsi denetlenmiş olmalı (Check özellikleri hariç).
    assert len(checked) == 19, sorted(checked)


# --- 6. S1'in grafik tarafı: Excel'den gelen 200 aktiviteli program (EYL-3) ---

S1_ACTIVITIES = 200


@pytest.fixture(scope="module")
def s1_programme(tmp_path_factory):
    """Üreteç → write_template → read_programme → programme_to_graph zinciri (S1, sentetik, seed 0)."""
    generated, defects = generate_programme(S1_ACTIVITIES, seed=0)
    assert defects == []
    assert generated.relationships, "üreteç ilişki üretmedi; sayı testleri bir şey denemiyor"
    path = write_template(generated, tmp_path_factory.mktemp("s1") / "s1_200_activities.xlsx")
    project = read_programme(path)
    return generated, project, programme_to_graph(project)


def test_s1_graph_has_one_activity_node_per_programme_activity(s1_programme):
    generated, project, graph = s1_programme
    activity_nodes = set(graph.subjects(RDF.type, ACTIVITY))

    assert len(generated.activities) == len(project.activities) == S1_ACTIVITIES
    assert len(activity_nodes) == S1_ACTIVITIES
    assert activity_nodes == {activity_iri(a.id) for a in generated.activities}


def test_s1_graph_has_one_relationship_node_per_programme_relationship(s1_programme):
    generated, project, graph = s1_programme
    relationship_nodes = set(graph.subjects(RDF.type, RELATIONSHIP))

    assert len(project.relationships) == len(generated.relationships)
    assert len(relationship_nodes) == len(generated.relationships)
    assert relationship_nodes == {relationship_iri(n) for n in range(1, len(generated.relationships) + 1)}


def test_s1_graph_relationships_keep_the_programme_order(s1_programme):
    """relationship_<n>, üretecin n. ilişkisi: Excel'e yazma ve okuma sırayı değiştirmez."""
    generated, _, graph = s1_programme
    for n, rel in enumerate(generated.relationships, start=1):
        assert graph.value(relationship_iri(n), PREDECESSOR) == activity_iri(rel.predecessor)
        assert graph.value(relationship_iri(n), SUCCESSOR) == activity_iri(rel.successor)


def test_s1_graph_has_a_single_project(s1_programme):
    generated, _, graph = s1_programme
    assert set(graph.subjects(RDF.type, PROJECT)) == {PROJECT_IRI}
    assert only_literal(graph, PROJECT_IRI, DATA_DATE).toPython() == generated.data_date
