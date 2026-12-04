# SQC-FILE
# module:   graph
# owner:    burak           second: eylem
# story:    S5
# contract: 02#5.2 audit_programme, run_all_checks, 02#7
# depends:  graph.models, graph.validator, graph.metrics, graph.ratios.compute_ratios
# status:   stable
"""12 DCMA kontrolünü tek çağrıyla çalıştıran giriş noktası (kontrol 1–11 ve BEI).

Kim kullanacak?
    - Esra'nın CLI'si (cli/): her Excel dosyası için audit_programme(project).
    - Arda Özcan'ın rapor yazıcısı (report/): dönen AuditReport'tan
      Summary (check_results) ve Findings (findings) sayfalarını yazar.

Ne yapar? (proposal'daki sıra: Mapper -> Validator -> Metrics)
    1. İki kural dosyasını BİRLİKTE yükler:
         shapes/dcma_1_5.ttl                 kontrol 1–5   (Burak)
         shapes/float_date_resource_shapes.ttl  kontrol 6–11, 14 (Arda Çiftçi)
    2. pySHACL'ı BİR KEZ çalıştırır -> bulgular (Findings), kontrol numarasıyla.
    3. Oranları hesaplar:
         kontrol 1–5   -> graph/ratios.py   (shapes/queries/*.rq sorguları)
         kontrol 6–14  -> graph/metrics.py  (Arda'nın fonksiyonları)
    4. Hepsini numara sırasıyla tek sözlükte birleştirir: {1: ..., 11: ..., 14: ...}

Neden iki ayrı oran modülü?
    1–5 ve 6–11 farklı zamanlarda, farklı kalıplarla yazıldı. Teslimden önce
    birini diğerine taşımak riskli; bu dosya ikisini olduğu gibi birleştirir.
    Dışarıya tek bir arayüz (bu dosya) ve tek bir sonuç sınıfı
    (graph.models.CheckResult) görünür. İçeride sonradan birleştirilebilir.

Eşikler nereden gelir? (Story 5)
    Hepsi kural dosyalarından: oran eşikleri sched:CheckN düğümlerinden,
    6 ve 8'in gün sınırı (44) shape'lerdeki sh:maxInclusive'den. Kodda eşik yok.

Kural dosyası hatalıysa?
    Hesaptan önce dosyalar denetlenir; eksik sonuç ya da koddaki bir yedek
    eşikle sonuç dönmez:
        dosya yoksa                              -> FileNotFoundError
        Turtle yazımı bozuksa                    -> ValueError
        on iki kontrolden biri eksik/hatalıysa   -> ValueError (hepsi birden yazılır)
    CLI (Esra) --shapes için bu iki hata türünü yakalayıp mesajı gösterebilir.

Kendin dene (proje klasöründe, .venv aktifken):
    python -m graph.audit tests/data/ornek_program.ttl
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Iterable

from rdflib import RDF, Graph

from graph.metrics import evaluate_checks_6_to_11_and_bei
from graph.models import AuditReport, CheckResult, Finding, Project, programme_to_graph
from graph.ratios import compute_ratios
from graph.validator import (
    SH,
    load_ratio_thresholds,
    validate_programme_graph,
)
from graph.vocabulary import SCHED

ROOT = Path(__file__).resolve().parent.parent

# Varsayılan kural dosyaları. Firma kendi eşikleriyle bir kopya kullanmak
# isterse shapes_files parametresiyle başka dosyalar verebilir.
SHAPES_FILES = (
    ROOT / "shapes" / "dcma_1_5.ttl",
    ROOT / "shapes" / "float_date_resource_shapes.ttl",
)

# BEI bir indeks (0.95), diğerleri yüzde (5.0 = %5). Sadece ekrana yazarken
# fark eder; CheckResult içinde ikisi de düz sayı.
INDEX_CHECKS = {14}

# Bir kural dosyası takımında bulunması gereken kontroller (02#7).
_CHECK_NUMBERS = (*range(1, 12), 14)

# 6 ve 8'in gün sınırı sched:CheckN düğümünde değil, shape'in içindedir.
_DAY_LIMIT_SHAPES = {6: SCHED.Check6_HighFloatShape, 8: SCHED.Check8_HighDurationShape}


# --- Kural dosyalarını yükle ve denetle -------------------------------------

def _load_rules(paths: list[Path]) -> Graph:
    """Kural dosyalarını tek grafikte toplar; okunamayan dosyayı adıyla söyler."""
    missing = [str(p) for p in paths if not p.is_file()]
    if missing:
        raise FileNotFoundError(f"Rules file not found: {', '.join(missing)}")

    rules = Graph()
    for path in paths:
        try:
            rules.parse(str(path), format="turtle")
        except (SyntaxError, UnicodeDecodeError) as error:
            raise ValueError(f"Rules file is not valid Turtle: {path}\n{error}") from error
    return rules


def _field_problem(values: set, field: str) -> str | None:
    """Bir alanın tam olarak bir değeri olmalı."""
    if not values:
        return f"{field} is missing"
    if len(values) > 1:
        # "5,0" Turtle'da iki ayrı değerdir; hangisinin seçileceği belirsiz kalır.
        found = ", ".join(sorted(str(v) for v in values))
        return f"{field} has more than one value ({found})"
    return None


def _is_number(value: object) -> bool:
    try:
        float(str(value))
    except ValueError:
        return False
    return True


def _day_limit_values(rules: Graph, shape) -> set:
    """Bir shape'in içindeki sh:maxInclusive değerleri (kontrol 6 ve 8'in gün sınırı)."""
    return {
        limit
        for prop in rules.objects(shape, SH.property)
        for limit in rules.objects(prop, SH.maxInclusive)
    }


def _rule_problems(rules: Graph) -> list[str]:
    """On iki kontrolün tanımındaki bütün sorunlar; sorun yoksa boş liste.

    İlk sorunda durmaz: kural dosyasını elle düzenleyen planlama mühendisi
    hepsini bir kerede görsün. sched:countingRule zorunlu değildir (02#7:
    eksikse rapordaki hücre boş kalır, hesabı etkilemez).
    """
    nodes: dict[int, set] = {}
    for node in rules.subjects(RDF.type, SCHED.Check):
        for number in rules.objects(node, SCHED.checkNumber):
            if _is_number(number):
                nodes.setdefault(int(float(str(number))), set()).add(node)

    problems = []
    for number in _CHECK_NUMBERS:
        found = nodes.get(number, set())
        if len(found) != 1:
            reason = "no sched:Check node" if not found else "defined by more than one sched:Check node"
            problems.append(f"Check {number}: {reason}")
            continue
        node = next(iter(found))

        threshold = SCHED.thresholdIndex if number in INDEX_CHECKS else SCHED.thresholdPercent
        fields = {
            "sched:checkName": (SCHED.checkName, False),
            f"sched:{threshold.split('#')[-1]}": (threshold, True),
            "sched:comparison": (SCHED.comparison, False),
        }
        if number <= 5:
            # graph/ratios.py oran sorgusunu bu alandan bulur.
            fields["sched:ratioQuery"] = (SCHED.ratioQuery, False)

        for label, (predicate, numeric) in fields.items():
            values = set(rules.objects(node, predicate))
            problem = _field_problem(values, label)
            if problem is None and numeric and not all(_is_number(v) for v in values):
                problem = f"{label} is not a number"
            if problem:
                problems.append(f"Check {number}: {problem}")

    for number, shape in _DAY_LIMIT_SHAPES.items():
        values = _day_limit_values(rules, shape)
        label = f"sh:maxInclusive of sched:{shape.split('#')[-1]}"
        problem = _field_problem(values, label)
        if problem is None and not all(_is_number(v) for v in values):
            problem = f"{label} is not a number"
        if problem:
            problems.append(f"Check {number}: {problem}")

    return problems


def _load_complete_rules(paths: list[Path]) -> Graph:
    rules = _load_rules(paths)
    problems = _rule_problems(rules)
    if problems:
        files = ", ".join(str(p) for p in paths) or "(no files given)"
        lines = "\n".join(f"  - {problem}" for problem in problems)
        raise ValueError(f"Incomplete or invalid rules in: {files}\n{lines}")
    return rules


# --- Denetim ---------------------------------------------------------------

# SQC-CONTRACT(02#5.2): imza sabit; CLI ve rapor buna dayanır.

def run_all_checks(
    data: Graph,
    shapes_files: Iterable[str | Path] = SHAPES_FILES,
) -> tuple[dict[int, CheckResult], list[Finding]]:
    """Bir programın grafiğinde 12 kontrolü çalıştırır.

    Döndürür:
        sonuçlar  {kontrol numarası: CheckResult}, numara sırasıyla (1–11, 14)
        bulgular  [Finding, ...] — her ihlal bir satır, kontrol numarasıyla

    Kural dosyası yoksa FileNotFoundError; okunamıyorsa ya da on iki
    kontrolün tanımı tam değilse ValueError.
    """
    shapes_files = [Path(p) for p in shapes_files]
    shapes = _load_complete_rules(shapes_files)

    # 1) SHACL: tek tek bulgular (iki dosya birlikte, advanced=True ile).
    findings = validate_programme_graph(data, shapes_files)

    # 2) Kontrol 1–5 oranları. compute_ratios sadece sched:ratioQuery'si
    #    olan kontrolleri çalıştırır; Arda'nın 6–14 düğümlerinde bu alan
    #    yok, o yüzden birleşik kural grafiğinde de sadece 1–5'i alır.
    results = {r.check_number: r for r in compute_ratios(data, shapes)}

    # 3) Kontrol 6–11 ve BEI. Eşikler kural dosyasından (Arda'nın
    #    run_float_date_resource_audit'teki adımların aynısı).
    #    Gün sınırları denetimden geçti: her birinin tam bir değeri var, yedek gerekmez.
    max_float, max_duration = (
        float(str(_day_limit_values(shapes, _DAY_LIMIT_SHAPES[n]).pop())) for n in (6, 8)
    )
    results.update(
        evaluate_checks_6_to_11_and_bei(
            data,
            max_float=max_float,
            max_duration=max_duration,
            thresholds=load_ratio_thresholds(shapes),
        )
    )

    return dict(sorted(results.items())), findings


# SQC-CONTRACT(02#5.2): imza sabit; CLI ve rapor buna dayanır.
def audit_programme(
    project: Project,
    shapes_files: Iterable[str | Path] = SHAPES_FILES,
) -> AuditReport:
    """Reader'dan gelen Project'i grafiğe çevirir ve 12 kontrolü çalıştırır.

    CLI ve rapor yazıcı bunu çağıracak.
    """
    results, findings = run_all_checks(programme_to_graph(project), shapes_files)
    return AuditReport(project=project, check_results=results, findings=findings)


# --- Komut satırından deneme -----------------------------------------------

def format_summary(results: dict[int, CheckResult]) -> str:
    """Summary sayfasının terminaldeki karşılığı."""
    lines = [f"{'Check':<36} {'Value':>7}  {'Threshold':<9}  {'Result':<14}  Findings"]
    for n, r in results.items():
        if n in INDEX_CHECKS:
            value = "-" if r.measured_value is None else f"{r.measured_value:.2f}"
            threshold = f"{r.comparison} {r.threshold:g}"
        else:
            value = "-" if r.measured_value is None else f"{r.measured_value:.1f}%"
            threshold = f"{r.comparison} {r.threshold:g}%"
        lines.append(
            f"{n:<3}{r.check_name:<33} {value:>7}  {threshold:<9}  "
            f"{r.status:<14}  {r.offending_count}/{r.total_applicable}"
        )
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print("usage: python -m graph.audit <programme.ttl>")
        return 2
    results, findings = run_all_checks(Graph().parse(argv[0]))
    print(format_summary(results))
    print(f"\n{len(findings)} findings")
    for f in findings:
        print(f"  Check {f.check_number:<3} {f.target_id:<16} {f.message}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
