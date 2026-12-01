# SQC-FILE
# module:   tests
# owner:    burak           second: eylem
# story:    S5
# contract: 02#5.2, 02#7
# depends:  graph.audit, graph.models, graph.ratios.compute_ratios, tests.test_dcma_1_5
# status:   stable
"""12 kontrolün tek giriş noktası (graph/audit.py) için testler.

Çalıştırma (proje klasöründe, .venv aktifken):
    pytest tests/test_audit.py -v

Bu testler kontrollerin KENDİSİNİ değil, giriş noktasının SÖZLEŞMESİNİ test eder:
    - 12 kontrolün hepsi tek çağrıda, numara sırasıyla geliyor mu?
    - Hepsi aynı sınıfta (graph.models.CheckResult) ve aynı sonuç metinleriyle mi?
    - Bulgular iki modülden de geliyor ve Summary'deki sayılarla tutuyor mu?
    - Eşikler iki kural dosyasından da okunuyor mu (Story 5)?
Kontrollerin tek tek doğruluğu test_dcma_1_5.py, test_ratios.py, test_s4.py ve
test_review_6_11.py'de.
"""

from datetime import date

import pytest
from rdflib import Graph, Literal
from rdflib.namespace import SH

from graph.audit import SHAPES_FILES, audit_programme, run_all_checks
from graph.metrics import FAIL, NOT_APPLICABLE, PASS
from graph.models import Activity, AuditReport, CheckResult, Project, Relationship, programme_to_graph
from graph.ratios import compute_ratios
from tests.test_dcma_1_5 import SCHED, SHAPES_FILE, load_programme

ALL_CHECKS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 14]
DATA_DATE = date(2026, 11, 1)


# --- Yardımcı fonksiyonlar -------------------------------------------------

def task(id_, **fields):
    """Sorunsuz bir task; testte sadece incelenen alan değiştirilir."""
    values = dict(
        name=id_, activity_type="Task", status="Not Started", duration=10,
        start=date(2026, 11, 10), finish=date(2026, 11, 20),
        total_float=5, resource="Crew", baseline_finish=date(2026, 11, 20),
    )
    values.update(fields)
    return Activity(id=id_, **values)


def small_project(**t2_fields) -> Project:
    """Başlangıç -> T1 -> T2 -> T3 -> Bitiş zinciri. T2'ye istenen hata konur."""
    acts = [
        Activity("M0", "Başlangıç", activity_type="Milestone", duration=0),
        task("T1"), task("T2", **t2_fields), task("T3"),
        Activity("M9", "Bitiş", activity_type="Milestone", duration=0),
    ]
    rels = [Relationship("M0", "T1"), Relationship("T1", "T2"),
            Relationship("T2", "T3"), Relationship("T3", "M9")]
    return Project("Küçük program", DATA_DATE, acts, rels)


def load_shapes() -> tuple[Graph, Graph]:
    """İki kural dosyasını belleğe yükler (testte değiştirip geçici dosyaya yazmak için)."""
    return Graph().parse(SHAPES_FILES[0]), Graph().parse(SHAPES_FILES[1])


def save(tmp_path, shapes_1_5: Graph, shapes_6_11: Graph) -> list:
    """Değiştirilmiş kural dosyalarını geçici klasöre yazar, yollarını döndürür."""
    paths = [tmp_path / "dcma_1_5.ttl", tmp_path / "float_date_resource_shapes.ttl"]
    shapes_1_5.serialize(paths[0], format="turtle")
    shapes_6_11.serialize(paths[1], format="turtle")
    return paths


# --- Sözleşme: 12 sonuç, tek sınıf ------------------------------------------

def test_on_iki_kontrol_tek_cagrida_numara_sirasiyla_gelir():
    results, _findings = run_all_checks(load_programme())
    assert list(results) == ALL_CHECKS
    assert [r.check_number for r in results.values()] == ALL_CHECKS


def test_butun_sonuclar_ayni_sinif_ve_ayni_sonuc_metinleri():
    """Rapor yazıcı 12 satırı tek tip okuyabilmeli."""
    results, _ = run_all_checks(load_programme())
    assert all(type(r) is CheckResult for r in results.values())
    assert {r.status for r in results.values()} <= {PASS, FAIL, NOT_APPLICABLE}
    assert all(r.comparison in ("<=", ">=") for r in results.values())


def test_kontrol_1_5_sonuclari_tek_basina_calistirmayla_ayni():
    """Giriş noktası 1–5 sonuçlarını değiştirmeden almalı."""
    data = load_programme()
    alone = {r.check_number: r for r in compute_ratios(data, Graph().parse(SHAPES_FILE))}
    together, _ = run_all_checks(data)
    assert {n: together[n] for n in range(1, 6)} == alone


# --- Bulgular ----------------------------------------------------------------

def test_bulgular_iki_modulden_de_gelir():
    """T2'de iki hata: ardılı yok (kontrol 1) ve float 61 (kontrol 6)."""
    project = small_project(total_float=61)
    project.relationships = [r for r in project.relationships if r.predecessor != "T2"]
    report = audit_programme(project)
    found = {(f.check_number, f.target_id) for f in report.findings}
    assert (1, "T2") in found
    assert (6, "T2") in found


@pytest.mark.parametrize(
    "t2_fields",
    [{}, {"total_float": 61, "resource": None}, {"total_float": -3, "duration": 50},
     {"constraint_type": "Must Start On", "baseline_finish": date(2026, 10, 20)}],
    ids=["temiz", "float_ve_kaynak", "negatif_float_ve_sure", "kisit_ve_gecikme"],
)
def test_bulgu_sayisi_ozetteki_sayiyla_tutar(t2_fields):
    """Findings sayfasındaki öğe sayısı = Summary'deki bulgu sayısı (kontrol 1–11)."""
    report = audit_programme(small_project(**t2_fields))
    per_check = {n: set() for n in range(1, 12)}
    for f in report.findings:
        per_check[f.check_number].add(f.target_id)
    assert {n: len(ids) for n, ids in per_check.items()} == \
           {n: report.check_results[n].offending_count for n in range(1, 12)}


# --- audit_programme (CLI'nin çağıracağı fonksiyon) -------------------------

def test_audit_programme_reader_ciktisini_alip_audit_report_dondurur():
    project = small_project()
    report = audit_programme(project)
    assert isinstance(report, AuditReport)
    assert report.project is project
    assert list(report.check_results) == ALL_CHECKS
    assert report.findings == []          # small_project() hatasız


# --- Eşikler iki kural dosyasından da okunur (Story 5) ----------------------

def test_esikler_iki_kural_dosyasindan_da_okunur(tmp_path):
    """Planlama mühendisi iki dosyada da eşik değiştirebilmeli; kod değişmeden:
      - kontrol 3'ün oran eşiği %5 -> %25 (dcma_1_5.ttl)
      - kontrol 6'nın gün sınırı 44 -> 30 (float_date_resource_shapes.ttl)
    """
    shapes_1_5, shapes_6_11 = load_shapes()
    shapes_1_5.set((SCHED.Check3, SCHED.thresholdPercent, Literal(25.0)))
    float_rule = shapes_6_11.value(SCHED.Check6_HighFloatShape, SH.property)
    shapes_6_11.set((float_rule, SH.maxInclusive, Literal(30)))
    paths = save(tmp_path, shapes_1_5, shapes_6_11)

    # Kontrol 3: örnek programda %20 lag -> varsayılan eşikte Fail, %25'te Pass.
    default, _ = run_all_checks(load_programme())
    changed, _ = run_all_checks(load_programme(), paths)
    assert (default[3].status, changed[3].status) == (FAIL, PASS)

    # Kontrol 6: 35 gün float -> 44'te sorun değil, 30'da bulgu (hem SHACL hem oran).
    data = programme_to_graph(small_project(total_float=35))
    default, default_findings = run_all_checks(data)
    changed, changed_findings = run_all_checks(data, paths)
    assert (default[6].offending_count, changed[6].offending_count) == (0, 1)
    assert (6, "T2") not in {(f.check_number, f.target_id) for f in default_findings}
    assert (6, "T2") in {(f.check_number, f.target_id) for f in changed_findings}


# --- Hatalı kural dosyası: açık hata, eksik sonuç yok (BRK-3, S5) ------------
# CLI'nin --shapes seçeneği (Esra) bu davranışa dayanır.

def broken_copy(tmp_path, change) -> list:
    """İki kural dosyasının kopyasını alır; change(1-5 grafiği, 6-11 grafiği) bozar."""
    shapes_1_5, shapes_6_11 = load_shapes()
    change(shapes_1_5, shapes_6_11)
    return save(tmp_path, shapes_1_5, shapes_6_11)


def test_s5_bozulmamis_kopya_varsayilan_dosyalarla_ayni_sonucu_verir(tmp_path):
    """Aşağıdaki testlerdeki hata kopyalamadan değil, yapılan değişiklikten gelmeli."""
    paths = broken_copy(tmp_path, lambda a, b: None)
    assert run_all_checks(load_programme(), paths) == run_all_checks(load_programme())


def test_s5_olmayan_kural_dosyasi_adiyla_bildirilir(tmp_path):
    missing = tmp_path / "firma_kurallari.ttl"
    with pytest.raises(FileNotFoundError, match="Rules file not found: .*firma_kurallari.ttl"):
        audit_programme(small_project(), [SHAPES_FILES[0], missing])


def test_s5_bozuk_turtle_dosyasi_adiyla_bildirilir(tmp_path):
    broken = tmp_path / "bozuk.ttl"
    broken.write_text("this is not turtle", encoding="utf-8")
    with pytest.raises(ValueError, match="not valid Turtle: .*bozuk.ttl"):
        audit_programme(small_project(), [broken, SHAPES_FILES[1]])


@pytest.mark.parametrize("check", ALL_CHECKS)
def test_s5_bir_kontrolun_dugumu_eksikse_hata_verir(tmp_path, check):
    """On iki düğümden hangisi silinirse silinsin: o kontrolün numarası hatada yazar."""
    def remove_node(shapes_1_5, shapes_6_11):
        node = SCHED[f"Check{check}"]
        graph = shapes_1_5 if check <= 5 else shapes_6_11
        assert (node, None, None) in graph
        graph.remove((node, None, None))

    with pytest.raises(ValueError, match=rf"Check {check}: no sched:Check node"):
        audit_programme(small_project(), broken_copy(tmp_path, remove_node))


@pytest.mark.parametrize("check, field", [
    (1, "checkName"), (2, "thresholdPercent"), (3, "comparison"), (4, "ratioQuery"),
    (7, "thresholdPercent"), (14, "thresholdIndex"),
])
def test_s5_dugumde_zorunlu_alan_eksikse_hata_verir(tmp_path, check, field):
    """Alan eksikken sonuç koddaki yedek eşikle ya da eksik satırla dönmemeli."""
    def remove_field(shapes_1_5, shapes_6_11):
        graph = shapes_1_5 if check <= 5 else shapes_6_11
        graph.remove((SCHED[f"Check{check}"], SCHED[field], None))

    with pytest.raises(ValueError, match=rf"Check {check}: sched:{field} is missing"):
        audit_programme(small_project(), broken_copy(tmp_path, remove_field))


@pytest.mark.parametrize("check, shape", [
    (6, "Check6_HighFloatShape"), (8, "Check8_HighDurationShape"),
])
def test_s5_gun_siniri_eksikse_44_varsayilmaz(tmp_path, check, shape):
    def remove_limit(_, shapes_6_11):
        rule = shapes_6_11.value(SCHED[shape], SH.property)
        shapes_6_11.remove((rule, SH.maxInclusive, None))

    with pytest.raises(ValueError, match=rf"Check {check}: sh:maxInclusive of sched:{shape} is missing"):
        audit_programme(small_project(), broken_copy(tmp_path, remove_limit))


def test_s5_virgullu_esik_belirsiz_deger_olarak_bildirilir(tmp_path):
    """Elle düzenlemede olası hata: '7,5' Turtle'da iki ayrı değerdir (7 ve 5)."""
    text = SHAPES_FILES[0].read_text(encoding="utf-8")
    old = 'sched:checkName "Lags" ;\n    sched:thresholdPercent 5.0 ;'
    assert text.count(old) == 1
    copy = tmp_path / "virgul.ttl"
    copy.write_text(text.replace(old, old.replace("5.0", "7,5")), encoding="utf-8")

    with pytest.raises(ValueError, match=r"Check 3: sched:thresholdPercent has more than one value \(5, 7\)"):
        audit_programme(small_project(), [copy, SHAPES_FILES[1]])


def test_s5_sayi_olmayan_esik_bildirilir(tmp_path):
    def write_word(shapes_1_5, _):
        shapes_1_5.set((SCHED.Check3, SCHED.thresholdPercent, Literal("five")))

    with pytest.raises(ValueError, match="Check 3: sched:thresholdPercent is not a number"):
        audit_programme(small_project(), broken_copy(tmp_path, write_word))


def test_s5_ayni_kontrol_iki_farkli_esikle_verilirse_hata_verir(tmp_path):
    """Varsayılan dosya ile değiştirilmiş kopyası birlikte verilirse biri sessizce seçilmez."""
    def relax(shapes_1_5, _):
        shapes_1_5.set((SCHED.Check3, SCHED.thresholdPercent, Literal(25.0)))

    changed = broken_copy(tmp_path, relax)
    with pytest.raises(ValueError, match="Check 3: sched:thresholdPercent has more than one value"):
        audit_programme(small_project(), [SHAPES_FILES[0], *changed])


@pytest.mark.parametrize("files, missing", [
    ([SHAPES_FILES[0]], [6, 14]), ([SHAPES_FILES[1]], [1, 5]), ([], [1, 14]),
])
def test_s5_eksik_dosya_listesi_butun_eksik_kontrolleri_birlikte_bildirir(files, missing):
    with pytest.raises(ValueError) as error:
        audit_programme(small_project(), files)
    for check in missing:
        assert f"Check {check}: no sched:Check node" in str(error.value)


# --- Kanonik olmayan eski yazımlar (02#3) ------------------------------------

@pytest.mark.parametrize("canonical, other", [
    (dict(status="Complete"), dict(status="Completed")),
    (dict(activity_type="Level of Effort"), dict(activity_type="LOE")),
])
def test_eski_yazimlar_kanonik_degerle_ayni_sonucu_verir(canonical, other):
    """Testler kanonik değerleri kullanır; kontroller eski yazımları da aynı saymayı sürdürmeli.

    T2'ye her kontrolde bulgu verebilecek alanlar konur: T2 bir yazımda sayılıp
    diğerinde sayılmasaydı sonuçlar farklı çıkardı.
    """
    defects = dict(total_float=61, duration=50, resource=None, constraint_type="Must Finish On")
    expected = audit_programme(small_project(**defects, **canonical))
    actual = audit_programme(small_project(**defects, **other))

    assert actual.check_results == expected.check_results
    assert actual.findings == expected.findings

