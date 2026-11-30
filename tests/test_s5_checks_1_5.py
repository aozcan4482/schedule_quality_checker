# SQC-FILE
# module:   tests
# owner:    burak           second: eylem
# story:    S5
# contract: 02#5.2 audit_programme, 02#7
# depends:  graph.audit.audit_programme, graph.audit.SHAPES_FILES
# status:   stable
"""Story S5 kabul testi, kontrol 1–5 tarafı (BRK-2).

Proposal'daki story: planlama mühendisi, kontroller firmanın kendi sınırlarını
izlesin diye kural dosyasındaki bir eşiği değiştirebilmek ister. Kontrol 6–11
tarafı tests/test_s5.py'dedir (Arda Çiftçi); bu dosya kontrol 1 ve 3'ün oran
eşiğini (sched:thresholdPercent) dener.

Test, mühendisin yapacağını yapar: dcma_1_5.ttl'in geçici bir KOPYASINDA eşik
satırını metin olarak değiştirir ve aracı o kopyayla çalıştırır. Kod değişmez,
asıl kural dosyasına dokunulmaz.

Çalıştırma (proje klasöründe, .venv aktifken):
    pytest tests/test_s5_checks_1_5.py -v
"""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pytest

from graph.audit import SHAPES_FILES, audit_programme
from graph.metrics import FAIL, PASS
from graph.models import Activity, AuditReport, Project, Relationship

RULES_1_5, RULES_6_11 = SHAPES_FILES

# Kural dosyasında eşiği değiştirilecek satırın hangi kontrole ait olduğunu
# bir üstündeki checkName satırından anlıyoruz.
CHECK_NAMES = {1: "Logic", 3: "Lags"}


# --- Yardımcı fonksiyonlar -------------------------------------------------

def task(id_: str) -> Activity:
    """Kontrol 6–11'e takılmayan sorunsuz bir task."""
    return Activity(
        id=id_, name=id_, activity_type="Task", status="Not Started", duration=10,
        start=date(2026, 11, 10), finish=date(2026, 11, 20), total_float=5,
        resource="Crew", baseline_finish=date(2026, 11, 25),
    )


def programme() -> Project:
    """Kontrol 1 ve 3'ün ikisinde de oranı tam %25 olan program.

    Kontrol 1: 4 task'tan 1'inin (A4) ardılı yok          -> 1/4 = %25
    Kontrol 3: sayılan 4 bağlantıdan 1'inde lag +2 var    -> 1/4 = %25
               (ardılı milestone olan A3 -> M9 sayılmaz)
    """
    activities = [
        Activity("M0", "Başlangıç", activity_type="Milestone", status="Not Started", duration=0,
                 start=date(2026, 11, 10), finish=date(2026, 11, 10)),
        task("A1"), task("A2"), task("A3"), task("A4"),
        Activity("M9", "Bitiş", activity_type="Milestone", status="Not Started", duration=0,
                 start=date(2026, 12, 31), finish=date(2026, 12, 31)),
    ]
    relationships = [
        Relationship("M0", "A1"),
        Relationship("A1", "A2"),
        Relationship("A2", "A3", lag=2),
        Relationship("A1", "A4"),
        Relationship("A3", "M9"),
    ]
    return Project("Story S5", date(2026, 11, 1), activities, relationships)


def rules_copy(folder: Path, check: int, threshold: float) -> list[Path]:
    """dcma_1_5.ttl'in bir kopyasında tek bir kontrolün eşiğini değiştirir.

    Döndürdüğü liste audit_programme'a shapes_files olarak verilir
    (değiştirilmiş kopya + dokunulmamış 6–11 dosyası).
    """
    original = RULES_1_5.read_text(encoding="utf-8")
    old = f'sched:checkName "{CHECK_NAMES[check]}" ;\n    sched:thresholdPercent 5.0 ;'
    new = f'sched:checkName "{CHECK_NAMES[check]}" ;\n    sched:thresholdPercent {threshold} ;'
    # Satır bulunamazsa replace sessizce hiçbir şey yapmaz; test yanlış nedenle geçmesin.
    assert original.count(old) == 1, f"kontrol {check} eşik satırı kural dosyasında bulunamadı"
    copy = folder / f"dcma_1_5_check{check}_{threshold}.ttl"
    copy.write_text(original.replace(old, new), encoding="utf-8")
    return [copy, RULES_6_11]


def findings(report: AuditReport) -> set[tuple[int, str]]:
    return {(f.check_number, f.target_id) for f in report.findings}


# --- Kabul testleri ---------------------------------------------------------

@pytest.mark.parametrize("check", [1, 3])
def test_s5_raising_threshold_in_rules_copy_turns_fail_into_pass(tmp_path: Path, check: int):
    """Varsayılan %5 ile Fail; kopyada eşik %30 olunca aynı program Pass."""
    default = audit_programme(programme()).check_results[check]
    relaxed = audit_programme(programme(), rules_copy(tmp_path, check, 30.0)).check_results[check]

    assert (default.threshold, default.status) == (5.0, FAIL)
    assert (relaxed.threshold, relaxed.status) == (30.0, PASS)
    # Ölçülen değer programa aittir; eşik onu değiştirmez.
    assert default.measured_value == relaxed.measured_value == 25.0


@pytest.mark.parametrize("check", [1, 3])
def test_s5_tightening_threshold_in_rules_copy_turns_pass_into_fail(tmp_path: Path, check: int):
    """Sınır değer: eşik %25 iken %25'lik oran Pass (<=), %24.9 iken Fail."""
    at_limit = audit_programme(programme(), rules_copy(tmp_path, check, 25.0)).check_results[check]
    below = audit_programme(programme(), rules_copy(tmp_path, check, 24.9)).check_results[check]

    assert at_limit.status == PASS
    assert below.status == FAIL


@pytest.mark.parametrize("check", [1, 3])
def test_s5_changed_threshold_affects_only_that_check(tmp_path: Path, check: int):
    """Bir eşiği değiştirmek diğer on bir sonucu ve bulgu listesini değiştirmez."""
    default = audit_programme(programme())
    relaxed = audit_programme(programme(), rules_copy(tmp_path, check, 30.0))

    others = [n for n in default.check_results if n != check]
    assert len(others) == 11
    assert {n: relaxed.check_results[n] for n in others} == {n: default.check_results[n] for n in others}
    # Eşik oranı yargılar; hangi öğelerin kurala uymadığı aynı kalır.
    assert findings(relaxed) == findings(default) == {(1, "A4"), (3, "relationship_3")}


def test_s5_working_on_a_copy_leaves_original_rules_unchanged(tmp_path: Path):
    before = RULES_1_5.read_bytes()
    audit_programme(programme(), rules_copy(tmp_path, 1, 30.0))

    assert RULES_1_5.read_bytes() == before
    assert audit_programme(programme()).check_results[1].status == FAIL
