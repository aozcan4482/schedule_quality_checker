# SQC-FILE
# module:   tests
# owner:    mehmet          second: ardac
# story:    S1, S7
# contract: 02#5.7
# depends:  graph.audit.audit_programme, graph.metrics, tests.synthetic.generator
# status:   wip
"""Sentetik program üretecinin testleri (MMS-1; tests/synthetic/DESIGN.md bölüm 9).

Çalıştırma (proje klasöründe, .venv aktifken):
    python -m pytest tests/test_generator.py -q
    python -m pytest tests/test_generator.py -q -m "not slow"     # yalnızca hızlı olanlar

Üreteç diğer testlerin "beklenen sonuç" kaynağı olduğu için burada kontrollerin kendisi değil,
üretecin söylediği ile audit_programme'ın bulduğunun birebir aynı olduğu doğrulanır.

Süre: audit_programme bugün 100 aktivitede yaklaşık 8 saniye sürüyor (ACI-3 bekleniyor). Bu yüzden
tek-hata testleri küçük programlarla çalışır; 200 aktiviteli hatasız program testi bir kez çalışır,
ek seed'ler @pytest.mark.slow ile işaretli.
"""

from __future__ import annotations

from collections import Counter

import pytest

from graph.audit import audit_programme
from graph.metrics import FAIL, PASS
from tests.synthetic.generator import (
    DATA_DATE,
    MIN_ACTIVITIES,
    SeededDefect,
    generate_programme,
)

DEFECT_CHECKS = list(range(1, 12))
SMALL = 40   # tek-hata testlerinin program büyüklüğü: her biçim için yeterli hedef, kısa süre


def found(report) -> list[tuple[int, str]]:
    return [(f.check_number, f.target_id) for f in report.findings]


def expected(defects: list[SeededDefect]) -> list[tuple[int, str]]:
    return [(d.check_number, d.target_id) for d in defects]


# --- Belirlenimcilik (DESIGN 2) ----------------------------------------------

def test_same_seed_same_programme():
    assert generate_programme(200, seed=7) == generate_programme(200, seed=7)
    assert generate_programme(200, seed=7)[0] != generate_programme(200, seed=8)[0]


def test_defects_change_only_their_targets():
    """Aynı seed'le hatalar yalnızca seçilen hedefleri değiştirir; taban program aynı kalır."""
    clean, _ = generate_programme(200, seed=3)
    seeded, defects = generate_programme(200, seed=3, defects={5: 2, 6: 2, 7: 2, 8: 2, 10: 2})
    targets = {d.target_id for d in defects}

    assert len(targets) == 10
    changed = {a.id for a, b in zip(clean.activities, seeded.activities) if a != b}
    assert changed == targets
    assert clean.relationships == seeded.relationships


def test_one_checks_targets_do_not_depend_on_another_check():
    """Kontrol 3'e hata eklemek kontrol 5'in seçtiği hedefleri değiştirmez (DESIGN 2)."""
    _, alone = generate_programme(200, seed=1, defects={5: 3})
    _, together = generate_programme(200, seed=1, defects={3: 3, 5: 3})
    assert [d for d in together if d.check_number == 5] == alone


# --- Hatasız programın yapısı (DESIGN 3) --------------------------------------

@pytest.mark.parametrize("n, seed", [(MIN_ACTIVITIES, 0), (MIN_ACTIVITIES, 5), (200, 0), (200, 11)])
def test_generated_programme_is_consistent(n, seed):
    project, defects = generate_programme(n, seed=seed)
    acts = {a.id: a for a in project.activities}

    assert defects == []
    assert len(project.activities) == n == len(acts)            # kimlikler benzersiz
    assert all(a.id.isalnum() for a in project.activities)       # IRI'ye uygun
    assert "Synthetic" in project.name and all(a.name.startswith("Synthetic") for a in acts.values())
    assert Counter(a.activity_type for a in acts.values()) == {
        "Task": n - 4, "Milestone": 2, "Level of Effort": 1, "Summary": 1,
    }

    # Bağlantılar var olan aktiviteleri gösteriyor ve ağ döngüsüz (her bağlantı ileri tarihe gider
    # ya da başlangıç milestone'undan çıkar).
    for rel in project.relationships:
        assert rel.predecessor in acts and rel.successor in acts
        assert (rel.relationship_type, rel.lag) == ("FS", 0.0)
        assert acts[rel.predecessor].finish <= acts[rel.successor].start

    # Durum tarihlerden çıkar (DESIGN 3.2 tablosu).
    for a in acts.values():
        if a.activity_type != "Task":
            continue
        if a.finish <= DATA_DATE:
            assert a.status == "Complete"
            assert (a.actual_start, a.actual_finish) == (a.start, a.finish)
            assert a.finish <= a.baseline_finish <= DATA_DATE
        else:
            assert a.status == ("In Progress" if a.start < DATA_DATE else "Not Started")
            assert a.actual_finish is None and a.baseline_finish > DATA_DATE
            assert a.actual_start == (a.start if a.status == "In Progress" else None)
        assert 0 <= a.total_float <= 44 and 3 <= a.duration <= 44 and a.resource

    # BEI'nin paydası en az bir tamamlanmış task içerir (DESIGN 3.2, kontrol 14).
    assert any(a.activity_type == "Task" and a.status == "Complete" for a in acts.values())


def test_clean_programme_of_200_activities_passes_all_checks():
    """MMS-1 kabul ölçütü: defects=None ile 200 aktivite -> on iki kontrol Pass, bulgu yok."""
    project, defects = generate_programme(200, seed=0)
    report = audit_programme(project)

    assert defects == []
    assert report.findings == []
    assert {n: r.status for n, r in report.check_results.items()} == {
        n: PASS for n in (*range(1, 12), 14)
    }


# --- Hata tohumlama (DESIGN 4) -------------------------------------------------

def check_single_defect(check: int, seed: int) -> None:
    project, defects = generate_programme(SMALL, seed=seed, defects={check: 1})
    report = audit_programme(project)

    assert len(defects) == 1 and defects[0].check_number == check
    assert found(report) == expected(defects)


@pytest.mark.parametrize("check", DEFECT_CHECKS)
def test_single_defect_is_found_by_its_own_check_only(check):
    """MMS-1 kabul ölçütü: her kontrol için tek hata -> bulgular tam olarak SeededDefect listesi."""
    check_single_defect(check, seed=0)


@pytest.mark.slow
@pytest.mark.parametrize("seed", [1, 2])
@pytest.mark.parametrize("check", DEFECT_CHECKS)
def test_single_defect_is_found_by_its_own_check_only_other_seeds(check, seed):
    """Aynı test başka seed'lerle: hata biçimleri seed'e göre seçildiği için her biçim denenir."""
    check_single_defect(check, seed=seed)


def test_many_defects_together_are_all_found():
    """Bütün kontrollere birlikte hata: hatalar birbirini etkilemiyor (DESIGN 4.3)."""
    project, defects = generate_programme(100, seed=4, defects={c: 2 for c in DEFECT_CHECKS})
    report = audit_programme(project)

    assert len(defects) == 2 * len(DEFECT_CHECKS)
    assert found(report) == expected(defects)


# --- Kontrol 14 (DESIGN 4.2 ve 5) ---------------------------------------------

def test_bei_defect_fails_check_14_with_check_11_findings():
    project, defects = generate_programme(100, seed=0, defects={14: 1})
    report = audit_programme(project)

    assert defects and {d.check_number for d in defects} == {11}
    assert found(report) == expected(defects)
    assert report.check_results[14].status == FAIL
    assert report.check_results[11].status == FAIL
    # k > 1 aynı programı verir: hatanın birimi "BEI Fail".
    assert generate_programme(100, seed=0, defects={14: 3}) == (project, defects)


def test_check_11_defects_do_not_fail_bei():
    """11 (b) biçimi BEI'yi düşürür; üreteç onu 4.2'deki sınıra kadar kullanır, kontrol 14 Pass kalır."""
    project, defects = generate_programme(100, seed=0, defects={11: 6})
    report = audit_programme(project)
    status = {a.id: a.status for a in project.activities}

    # Bu seed'de en az bir hata (b) biçiminde: tamamlanmamış işin baseline'ı geçmişte.
    assert any(status[d.target_id] == "In Progress" for d in defects)
    assert found(report) == expected(defects)
    assert report.check_results[14].status == PASS


# --- Hatalı istekler ------------------------------------------------------------

@pytest.mark.parametrize("n, defects", [
    (200, {12: 1}),
    (200, {13: 1}),
    (200, {0: 1}),
    (200, {1: -1}),
    (200, {2: 1.5}),
    (MIN_ACTIVITIES, {9: 50}),          # In Progress / Not Started işlerden fazlası
    (MIN_ACTIVITIES, {1: 50}),          # zincir ve bağlantı sayısından fazlası
    (MIN_ACTIVITIES - 1, None),
])
def test_unknown_check_or_too_many_defects_raises(n, defects):
    with pytest.raises(ValueError):
        generate_programme(n, seed=0, defects=defects)
