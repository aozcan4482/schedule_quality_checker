# SQC-FILE
# module:   tests
# owner:    burak           second: eylem
# story:    D5
# contract: 02#5.7 generate_programme, 02#7
# depends:  graph.validator.validate_programme_graph, graph.ratios.compute_ratios, tests.synthetic.generator
# status:   stable
"""D5 performans koruması, kontrol 1–5 tarafı (BRK-4).

D5: 1.000 aktiviteli program 30 saniyenin altında kontrol edilir. Toplam süre Mehmet'in
tests/test_performance.py testinde ölçülür; yavaşlığın büyük kısmı Arda Çiftçi'nin kural
dosyasındaydı (ACI-3). Bu dosya yalnızca benim kural dosyamı (shapes/dcma_1_5.ttl) ve oran
sorgularını (shapes/queries/*.rq) ölçer: 28 Kasım'da 1.000 aktivitede yaklaşık 3 sn'ydi ve
ortak bir değişiklikten (ör. RDFS çıkarımının kapatılması) sonra da öyle kalmalı.

Sınır 10 sn: ölçülen süreden (bir saniye civarı) bol payla yüksek, ama kural dosyasına gömülen bir
"her aktivite için ayrı sorgu" gibi gerçek bir yavaşlamayı (onlarca sn) yakalar. Yavaş bilgisayarda
yanlış alarm vermesin diye sıkı tutulmadı.

Çalıştırma (proje klasöründe, .venv aktifken):
    python -m pytest tests/test_d5_checks_1_5.py -q -s     # -s: ölçülen süreler
"""

from __future__ import annotations

import time

import pytest
from rdflib import Graph

from graph.audit import SHAPES_FILES
from graph.models import programme_to_graph
from graph.ratios import compute_ratios
from graph.validator import validate_programme_graph
from tests.synthetic import generate_programme

RULES_1_5 = SHAPES_FILES[0]
N_ACTIVITIES = 1000
TIME_LIMIT_SECONDS = 10.0
SEEDED = {1: 5, 2: 5, 3: 5, 4: 5, 5: 5}     # kontrol başına tohumlanan hata


@pytest.mark.slow
def test_d5_checks_1_5_validation_and_ratios_on_1000_activities_are_fast():
    project, defects = generate_programme(N_ACTIVITIES, seed=0, defects=SEEDED)
    data = programme_to_graph(project)       # grafiği kurmak ölçüme girmez

    start = time.perf_counter()
    findings = validate_programme_graph(data, [RULES_1_5])
    shacl_seconds = time.perf_counter() - start

    start = time.perf_counter()
    results = compute_ratios(data, Graph().parse(RULES_1_5))
    ratios_seconds = time.perf_counter() - start

    print(f"\nD5 (1-5): {len(project.activities)} activities, SHACL {shacl_seconds:.2f} s, "
          f"ratios {ratios_seconds:.2f} s (limit {TIME_LIMIT_SECONDS:.0f} s each)")

    # Süre gerçek iş için ölçülmüş olmalı: tohumlanan hatalar bulunmuş, beş kontrol de dönmüş.
    assert {(f.check_number, f.target_id) for f in findings} == {(d.check_number, d.target_id) for d in defects}
    assert [r.check_number for r in results] == [1, 2, 3, 4, 5]

    assert shacl_seconds < TIME_LIMIT_SECONDS, f"SHACL validation of checks 1-5 took {shacl_seconds:.1f} s"
    assert ratios_seconds < TIME_LIMIT_SECONDS, f"ratio queries of checks 1-5 took {ratios_seconds:.1f} s"
