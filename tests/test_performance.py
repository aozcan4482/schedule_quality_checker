# SQC-FILE
# module:   tests
# owner:    mehmet          second: ardac
# story:    D5
# contract: 02#5.7
# depends:  graph.audit.audit_programme, tests.synthetic.generator
# status:   wip
"""D5 performans testi (MMS-4; tests/TEST_PLAN.md bölüm 3).

Hedef: 1.000 aktiviteli program 30 saniyenin altında kontrol edilir. Yalnızca audit_programme süresi
ölçülür; programın üretilmesi dahil değildir.

28 Kasım ölçümü yaklaşık 80 sn (graph/ARCHITECTURE.md R1). ACI-3 bitene kadar test xfail(strict=True):
süre aşılırsa XFAIL, ACI-3 sonrası süre hedefin altına inerse XPASS olur ve strict yüzünden takım kırılır.
O zaman xfail işareti kaldırılır.

xfail yalnızca SlowAudit hatasına bağlıdır (raises=SlowAudit). Üreteç ya da kontrollerde başka bir hata
çıkarsa test XFAIL'e saklanmaz, gerçekten kırılır.

Çalıştırma (proje klasöründe, .venv aktifken):
    python -m pytest tests/test_performance.py -q -rxX -s     # -s: aktivite ve ilişki sayısı, süre
"""

from __future__ import annotations

import time

import pytest

from graph.audit import audit_programme
from tests.synthetic import generate_programme

N_ACTIVITIES = 1000
TIME_LIMIT_SECONDS = 30.0
CHECK_NUMBERS = {*range(1, 12), 14}


class SlowAudit(AssertionError):
    """audit_programme D5 süre hedefini aştı."""


@pytest.mark.slow
@pytest.mark.xfail(
    raises=SlowAudit,
    strict=True,
    reason="D5: 28 Kas ölçümü ~80 sn; ACI-3 (ardac) bitince xfail kaldırılır",
)
def test_d5_audit_1000_activities_under_30_seconds():
    project, defects = generate_programme(N_ACTIVITIES, seed=0)
    assert defects == []

    start = time.perf_counter()
    report = audit_programme(project)
    elapsed = time.perf_counter() - start

    print(f"\nD5: {len(project.activities)} activities, {len(project.relationships)} relationships, "
          f"audit_programme {elapsed:.1f} s (limit {TIME_LIMIT_SECONDS:.0f} s)")

    # Ölçülen süre gerçekten on iki kontrolün tamamı olmalı: hiçbir kontrol atlanmadı.
    assert set(report.check_results) == CHECK_NUMBERS
    if elapsed >= TIME_LIMIT_SECONDS:
        raise SlowAudit(f"audit_programme took {elapsed:.1f} s for {N_ACTIVITIES} activities; "
                        f"D5 target is under {TIME_LIMIT_SECONDS:.0f} s")
