# SQC-FILE
# module:   tests.synthetic
# owner:    mehmet          second: ardac
# story:    O1
# contract: 02#5.7 generate_programme, SeededDefect
# depends:  graph.audit.audit_programme, graph.metrics, tests.synthetic.generator
# status:   wip
"""O1 ölçümü: tohumlanan hataların Findings'te görünme oranı (MMS-5, DESIGN bölüm 8).

Kural:
    - Kontrol 1–11: her seed'de `defects={c: 3}` üretilir. Oran = Findings'te görünen tohumlanmış hata /
      tohumlanan hata. Başka bir kontrolde ya da tohumlanmamış bir hedefte çıkan bulgular "fazla" sütununda
      ayrıca sayılır; orana girmez ama O1'in yorumlanmasında görünür kalsın diye yazılır.
    - Kontrol 14: `defects={14: 1}`. Oran = kontrol 14'ün Fail olduğu seed / seed sayısı (DESIGN bölüm 5).
    - Her kontrolün oranı ayrı raporlanır; O1, her kontrolde oran ≥ %95 ise sağlanır.

Çalıştırma (proje klasöründe, .venv aktifken):
    python -m tests.synthetic.measure                       # 20 seed, 200 aktivite (uzun sürer)
    python -m tests.synthetic.measure --seeds 2 --size 60   # hızlı deneme
    python -m tests.synthetic.measure --checks 1 5 14

Çıkış kodu: O1 sağlanırsa 0, sağlanmazsa 1.

Süre: audit_programme bugün 200 aktivitede yaklaşık 16 saniye sürüyor (ACI-3 bekleniyor); varsayılan ölçüm
12 kontrol × 20 seed = 240 denetimdir. Bütün veriler sentetiktir; dosyaya bir şey yazılmaz.
"""

from __future__ import annotations

import argparse
import sys
import time
from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass

from graph.audit import audit_programme
from graph.metrics import FAIL
from tests.synthetic.generator import MIN_ACTIVITIES, SEEDABLE_CHECKS, generate_programme

O1_TARGET = 0.95
DEFECTS_PER_SEED = 3
BEI_CHECK = 14
DEFAULT_SEEDS = 20
DEFAULT_SIZE = 200


@dataclass(frozen=True)
class CheckMeasurement:
    """Bir kontrolün ölçümü. Kontrol 14'te `seeded` seed sayısı, `found` Fail olan seed sayısıdır."""

    check_number: int
    seeded: int
    found: int
    extra: int      # tohumlanmamış (kontrol, hedef) bulguları; kontrol 14'te her zaman 0

    @property
    def rate(self) -> float:
        return self.found / self.seeded if self.seeded else 0.0

    @property
    def meets_target(self) -> bool:
        return self.seeded > 0 and self.rate >= O1_TARGET


def measure_check(
    check: int,
    seeds: Iterable[int],
    size: int = DEFAULT_SIZE,
    *,
    audit: Callable = audit_programme,
) -> CheckMeasurement:
    """Tek bir kontrol için verilen seed'lerle ölçüm yapar."""
    if check not in SEEDABLE_CHECKS:
        raise ValueError(f"Check {check} cannot be seeded; choose from {SEEDABLE_CHECKS}")

    seeded = found = extra = 0
    for seed in seeds:
        count = 1 if check == BEI_CHECK else DEFECTS_PER_SEED
        project, defects = generate_programme(size, seed=seed, defects={check: count})
        report = audit(project)

        if check == BEI_CHECK:
            seeded += 1
            found += report.check_results[BEI_CHECK].status == FAIL
            continue

        expected = {(d.check_number, d.target_id) for d in defects}
        reported = {(f.check_number, f.target_id) for f in report.findings}
        seeded += len(expected)
        found += len(expected & reported)
        extra += len(reported - expected)

    return CheckMeasurement(check, seeded, found, extra)


def measure(
    seeds: int = DEFAULT_SEEDS,
    size: int = DEFAULT_SIZE,
    checks: Sequence[int] = SEEDABLE_CHECKS,
    *,
    audit: Callable = audit_programme,
    progress: Callable[[str], None] | None = None,
) -> list[CheckMeasurement]:
    """Seed'ler 0..seeds-1'dir; her kontrol ayrı ölçülür."""
    if seeds < 1:
        raise ValueError("seeds must be at least 1")
    results = []
    for check in checks:
        started = time.perf_counter()
        results.append(measure_check(check, range(seeds), size, audit=audit))
        if progress:
            progress(f"check {check}: done in {time.perf_counter() - started:.1f} s")
    return results


def format_table(results: Sequence[CheckMeasurement]) -> str:
    lines = [f"{'Check':>5}  {'Seeded':>6}  {'Found':>5}  {'Rate':>7}  {'Extra':>5}  Result"]
    for r in results:
        result = "ok" if r.meets_target else "BELOW TARGET"
        lines.append(f"{r.check_number:>5}  {r.seeded:>6}  {r.found:>5}  {r.rate:>7.1%}  {r.extra:>5}  {result}")
    missing = [r.check_number for r in results if not r.meets_target]
    if missing:
        lines.append(f"O1 not met (rate < {O1_TARGET:.0%}): checks {', '.join(map(str, missing))}")
    else:
        lines.append(f"O1 met: every check >= {O1_TARGET:.0%}")
    return "\n".join(lines)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m tests.synthetic.measure", description=__doc__.splitlines()[0])
    parser.add_argument("--seeds", type=int, default=DEFAULT_SEEDS, help="number of seeds (default 20)")
    parser.add_argument("--size", type=int, default=DEFAULT_SIZE, help="activities per programme (default 200)")
    parser.add_argument("--checks", type=int, nargs="+", default=list(SEEDABLE_CHECKS),
                        help="checks to measure (default 1-11 and 14)")
    args = parser.parse_args(argv)

    if args.size < MIN_ACTIVITIES:
        parser.error(f"--size must be at least {MIN_ACTIVITIES}")
    unknown = [c for c in args.checks if c not in SEEDABLE_CHECKS]
    if unknown:
        parser.error(f"unknown checks {unknown}; choose from {list(SEEDABLE_CHECKS)}")
    if args.seeds < 1:
        parser.error("--seeds must be at least 1")

    def progress(message: str) -> None:
        print(message, file=sys.stderr, flush=True)

    results = measure(args.seeds, args.size, args.checks, progress=progress)
    print(f"O1 measurement: {args.seeds} seeds, {args.size} activities")
    print(format_table(results))
    return 0 if all(r.meets_target for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
