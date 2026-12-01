# SQC-FILE
# module:   tests
# owner:    eylem           second: burak
# story:    -
# contract: 02#3, 02#4
# depends:  graph.vocabulary, graph.models.programme_to_graph, graph.audit.SHAPES_FILES
# status:   stable
"""Program sözlüğü (graph/schedule.ttl) ile graph/vocabulary.py'nin uyumu.

Görev EYL-R2. Denetlenenler:
    1. vocabulary.py'deki her terim schedule.ttl'de tanımlı, ve tersi.
    2. Her sınıfın ve özelliğin etiketi ve açıklaması var; her özelliğin değer türü
       (rdfs:range) ve, sched:dataDate dışında, sınıfı (rdfs:domain) var.
    3. Sözlük RDFS çıkarımıyla birlikte kullanılsa bile proje bir aktivite sayılmaz
       ve sayılar değişmez (ARCHITECTURE.md, R4). Bu yüzden sched:dataDate'in
       domain'i bilerek yoktur.
    4. schedule.ttl doğrulamada kullanılan kural dosyalarından biri değildir.

Çalıştırma (proje klasöründe, .venv aktifken):
    python -m pytest -q tests/test_vocabulary.py
"""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pytest
from owlrl import DeductiveClosure, RDFS_Semantics
from rdflib import RDF, RDFS, Graph, Namespace, URIRef

import graph.vocabulary as vocabulary
from graph.audit import SHAPES_FILES
from graph.models import Activity, Project, Relationship, programme_to_graph
from graph.vocabulary import ACTIVITY, DATA_DATE, PROJECT, RELATIONSHIP, SCHED

SCHEDULE_TTL = Path(__file__).resolve().parent.parent / "graph" / "schedule.ttl"

# Bilerek rdfs:domain'i olmayan özellikler ve nedeni (schedule.ttl'deki yorum).
NO_DOMAIN = {DATA_DATE}


def vocabulary_terms() -> set[URIRef]:
    """vocabulary.py'de tanımlı bütün sched: terimleri (SCHED'in kendisi hariç)."""
    return {
        value
        for value in vars(vocabulary).values()
        if isinstance(value, URIRef) and not isinstance(value, Namespace) and value.startswith(str(SCHED))
    }


@pytest.fixture(scope="module")
def schedule() -> Graph:
    return Graph().parse(SCHEDULE_TTL, format="turtle")


def classes(schedule: Graph) -> set[URIRef]:
    return {s for s in schedule.subjects(RDF.type, RDFS.Class) if str(s).startswith(str(SCHED))}


def properties(schedule: Graph) -> set[URIRef]:
    return {s for s in schedule.subjects(RDF.type, RDF.Property) if str(s).startswith(str(SCHED))}


# --- 1. İki yönlü eşleşme ----------------------------------------------------

def test_every_vocabulary_term_is_defined_in_schedule_ttl(schedule):
    missing = vocabulary_terms() - classes(schedule) - properties(schedule)
    assert not missing, f"schedule.ttl'de tanımı olmayan terimler: {sorted(missing)}"


def test_every_schedule_ttl_term_is_in_vocabulary(schedule):
    extra = (classes(schedule) | properties(schedule)) - vocabulary_terms()
    assert not extra, f"vocabulary.py'de olmayan terimler: {sorted(extra)}"


def test_no_term_is_both_a_class_and_a_property(schedule):
    assert not classes(schedule) & properties(schedule)


def test_vocabulary_has_the_terms_of_the_data_model():
    """02 bölüm 4: 8 sınıf ve 26 özellik. Biri silinir ya da eklenirse sözleşme değişmiştir."""
    terms = vocabulary_terms()
    local_names = {str(t).split("#")[-1] for t in terms}
    assert len([n for n in local_names if n[0].isupper()]) == 8
    assert len([n for n in local_names if n[0].islower()]) == 26


# --- 2. Etiket, açıklama, domain ve range -----------------------------------

def test_every_term_has_a_label_and_a_comment(schedule):
    for term in classes(schedule) | properties(schedule):
        assert schedule.value(term, RDFS.label) is not None, f"{term}: rdfs:label yok"
        assert schedule.value(term, RDFS.comment) is not None, f"{term}: rdfs:comment yok"


def test_every_property_has_a_range(schedule):
    for prop in properties(schedule):
        assert len(list(schedule.objects(prop, RDFS.range))) == 1, f"{prop}: tek bir rdfs:range olmalı"


def test_every_property_has_one_domain_except_data_date(schedule):
    for prop in properties(schedule) - NO_DOMAIN:
        domains = list(schedule.objects(prop, RDFS.domain))
        assert len(domains) == 1, f"{prop}: tek bir rdfs:domain olmalı, bulunan {domains}"
        assert domains[0] in classes(schedule), f"{prop}: domain sözlükteki bir sınıf değil"


def test_data_date_has_no_domain(schedule):
    """R4: domain yazılırsa RDFS çıkarımı projeyi bir aktivite sayar."""
    assert list(schedule.objects(DATA_DATE, RDFS.domain)) == []


def test_mapper_types_are_subclasses_of_activity(schedule):
    assert (vocabulary.INCOMPLETE_ACTIVITY, RDFS.subClassOf, ACTIVITY) in schedule
    assert (vocabulary.POSITIVE_DURATION_ACTIVITY, RDFS.subClassOf, vocabulary.INCOMPLETE_ACTIVITY) in schedule


# --- 3. Sözlük RDFS çıkarımıyla birlikte güvenli mi (R4) ---------------------

def small_project() -> Project:
    """Sentetik: iki task, bir milestone, iki ilişki."""
    return Project(
        name="Synthetic vocabulary project",
        data_date=date(2026, 11, 1),
        activities=[
            Activity(id="A1", name="Start", activity_type="Milestone", status="Complete", duration=0),
            Activity(id="A2", name="Task two", status="In Progress", duration=5, resource="Crew"),
            Activity(id="A3", name="Task three", status="Not Started", duration=10, resource="Crew"),
        ],
        relationships=[
            Relationship(predecessor="A1", successor="A2"),
            Relationship(predecessor="A2", successor="A3", lag=2.0),
        ],
    )


def count_instances(data: Graph, cls: URIRef) -> int:
    return len(set(data.subjects(RDF.type, cls)))


def test_rdfs_inference_with_the_vocabulary_keeps_the_counts():
    data = programme_to_graph(small_project())
    before = {cls: count_instances(data, cls) for cls in (PROJECT, ACTIVITY, RELATIONSHIP)}

    data.parse(SCHEDULE_TTL, format="turtle")
    DeductiveClosure(RDFS_Semantics).expand(data)

    project = URIRef(f"{SCHED}project_main")
    assert (project, RDF.type, ACTIVITY) not in data
    assert (project, RDF.type, RELATIONSHIP) not in data
    assert {cls: count_instances(data, cls) for cls in before} == before == {PROJECT: 1, ACTIVITY: 3, RELATIONSHIP: 2}


# --- 4. Sözlük kural dosyası değildir ----------------------------------------

def test_schedule_ttl_is_not_a_rules_file():
    """Doğrulamaya verilirse domain/range kuralları veri grafiğine tür ekleyebilir (R4)."""
    assert SCHEDULE_TTL.resolve() not in {Path(p).resolve() for p in SHAPES_FILES}
