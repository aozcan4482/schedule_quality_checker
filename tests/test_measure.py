# SQC-FILE
# module:   tests
# owner:    mehmet          second: ardac
# story:    O1
# contract: 02#5.7
# depends:  tests.synthetic.measure, graph.audit.audit_programme
# status:   wip
"""O1 ölçüm betiğinin testleri (MMS-5; DESIGN bölüm 8).

Tam ölçüm (20 seed × 12 kontrol, 200 aktivite) burada çalıştırılmaz; o `python -m tests.synthetic.measure`
ile ayrıca yapılır. Burada betiğin sayımı ve çıktısı küçük programlarla denetlenir.

Çalıştırma (proje klasöründe, .venv aktifken):
    python -m pytest tests/test_measure.py -q
"""

from __future__ import annotations

from types import SimpleNamespace

import pytest

from graph.metrics import FAIL, PASS
from tests.synthetic import measure as m

SMALL = 40


def _report(findings=(), bei_status=PASS):
    return SimpleNamespace(findings=list(findings), check_results={14: SimpleNamespace(status=bei_status)})


def _finding(check, target):
    return SimpleNamespace(check_number=check, target_id=target)


# --- Gerçek denetimle ------------------------------------------------------------

@pytest.mark.parametrize("check", [3, 10])
def test_seeded_defects_are_all_found(check):
    result = m.measure_check(check, seeds=[0], size=SMALL)
    assert (result.seeded, result.found, result.extra) == (m.DEFECTS_PER_SEED, m.DEFECTS_PER_SEED, 0)
    assert result.rate == 1.0 and result.meets_target


def test_bei_is_measured_by_fail_per_seed():
    result = m.measure_check(14, seeds=[0], size=SMALL)
    assert (result.seeded, result.found, result.extra) == (1, 1, 0)
    assert result.meets_target


# --- Sayım (sahte denetimle) -------------------------------------------------------

def test_missed_and_extra_findings_are_counted():
    """Bir hata bulunmazsa oran düşer; tohumlanmamış bulgu 'extra'ya gider, orana girmez."""

    def audit(project):
        # İlk tohumlanmış hedefi kaçır, bir de tohumlanmamış bulgu ekle.
        _, defects = m.generate_programme(SMALL, seed=0, defects={5: m.DEFECTS_PER_SEED})
        kept = [_finding(d.check_number, d.target_id) for d in defects[1:]]
        return _report([*kept, _finding(7, "NOT_SEEDED")])

    result = m.measure_check(5, seeds=[0], size=SMALL, audit=audit)
    assert (result.seeded, result.found, result.extra) == (3, 2, 1)
    assert result.rate == pytest.approx(2 / 3)
    assert not result.meets_target


def test_bei_pass_counts_as_miss():
    seen = iter([FAIL, PASS])
    result = m.measure_check(14, seeds=[0, 1], size=SMALL, audit=lambda p: _report(bei_status=next(seen)))
    assert (result.seeded, result.found) == (2, 1)
    assert not result.meets_target


def test_target_boundary_is_inclusive():
    assert m.CheckMeasurement(1, seeded=20, found=19, extra=0).meets_target          # tam %95
    assert not m.CheckMeasurement(1, seeded=60, found=56, extra=0).meets_target      # %93.3
    assert not m.CheckMeasurement(1, seeded=0, found=0, extra=0).meets_target


# --- Çıktı ve komut satırı -----------------------------------------------------------

def test_table_names_checks_below_target():
    table = m.format_table([
        m.CheckMeasurement(1, 60, 60, 0),
        m.CheckMeasurement(5, 60, 50, 2),
        m.CheckMeasurement(14, 20, 20, 0),
    ])
    lines = table.splitlines()
    assert len(lines) == 5
    assert lines[2].split()[:5] == ["5", "60", "50", "83.3%", "2"] and "BELOW TARGET" in lines[2]
    assert lines[-1] == "O1 not met (rate < 95%): checks 5"


def test_table_reports_o1_met():
    assert m.format_table([m.CheckMeasurement(1, 3, 3, 0)]).splitlines()[-1] == "O1 met: every check >= 95%"


def test_main_runs_and_returns_zero(capsys):
    assert m.main(["--seeds", "1", "--size", str(SMALL), "--checks", "2"]) == 0
    out = capsys.readouterr().out
    assert "O1 measurement: 1 seeds, 40 activities" in out
    assert "O1 met" in out


@pytest.mark.parametrize("argv", [
    ["--checks", "12"],
    ["--size", "5"],
    ["--seeds", "0"],
])
def test_main_rejects_bad_arguments(argv):
    with pytest.raises(SystemExit) as raised:
        m.main(argv)
    assert raised.value.code == 2
