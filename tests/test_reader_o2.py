# SQC-FILE
# module:   tests
# owner:    aysu            second: esra
# story:    O2
# contract: 02#5.4 read_programme, COLUMNS; 02#5.7 write_template, generate_programme
# depends:  reader.read, reader.template, tests.synthetic.generator, tests.synthetic.writer
# status:   wip
"""O2 ölçümü: reader'ın üreteçle yazılmış şablonlarda kabul ettiği gerekli sütun sayısı (hedef 19/19).

Bir sütun ancak iki koşulun ikisi de sağlanırsa "kabul edilmiş" sayılır:
    1. Okuma: şablon `write_template` ile yazılıp `read_programme` ile okunduğunda o sütunun bütün değerleri
       (her aktivite, her ilişki ya da proje) üretecin `Project`'indeki değerlerle aynıdır.
    2. Denetim: sütun şablondan çıkarıldığında reader durur ve o sütunu adıyla eksik olarak bildirir.
Ölçüm iki başlık biçimiyle yapılır: varsayılan başlıklar ve her sütunun ilk diğer yazımı (`header_style`).
Her seed için iki program okunur: hatasız program ve tohumlanabilen her kontrolden 3 hata içeren program. Hatalı
program, hatasız programda tek değerli kalan sütunlara (ilişki türü, lag, kısıt) farklı değerler getirir; her
sütunda kaç farklı dolu değerin denendiği tabloda görünür.

Çalıştırma (proje klasöründe, .venv aktifken):
    python -m tests.test_reader_o2                 # 5 seed x 200 aktivite, iki başlık biçimi, tabloyu yazar
    python -m pytest -q tests/test_reader_o2.py    # aynı ölçüm, 19/19 değilse test kırılır

Bütün veriler sentetiktir; şablonlar geçici bir klasöre yazılır ve silinir. Sonuç ve yöntem:
docs/analysis/aysu-o2.md.
"""

from __future__ import annotations

import argparse
import sys
import tempfile
from dataclasses import dataclass, field, replace
from datetime import timedelta
from pathlib import Path

import pytest

from graph.models import Project
from reader.errors import TemplateError
from reader.read import read_programme
from reader.template import COLUMNS, Column
from tests.synthetic.generator import SEEDABLE_CHECKS, generate_programme
from tests.synthetic.writer import HEADER_STYLES, write_template

O2_TARGET = 19
DEFAULT_SEEDS = (0, 1, 2, 3, 4)
DEFAULT_SIZE = 200


def _values(project: Project, column: Column) -> list[object]:
    """Bir sütunun `Project`'teki bütün değerleri, satır sırasıyla."""
    if column.sheet == "Project":
        return [getattr(project, column.field)]
    rows = project.activities if column.sheet == "Activities" else project.relationships
    return [getattr(row, column.field) for row in rows]


@dataclass
class ColumnResult:
    column: Column
    read_ok: dict[str, bool] = field(default_factory=dict)       # başlık biçimi -> bütün değerler aynı mı
    detected_when_missing: bool = False
    tried: set[str] = field(default_factory=set)                  # denenen farklı dolu değerler

    @property
    def accepted(self) -> bool:
        return self.detected_when_missing and all(self.read_ok.values())


def measure_o2(
    folder: Path, seeds: tuple[int, ...] = DEFAULT_SEEDS, size: int = DEFAULT_SIZE
) -> list[ColumnResult]:
    """Her gerekli sütun için okuma ve eksik sütun denetimi sonucunu döndürür (sıra COLUMNS'taki gibi)."""
    results = [ColumnResult(c, {style: True for style in HEADER_STYLES}) for c in COLUMNS if c.required]

    all_defects = {check: 3 for check in SEEDABLE_CHECKS}
    for seed in seeds:
        for kind, defects in (("clean", None), ("defects", all_defects)):
            expected, _ = generate_programme(size, seed=seed, defects=defects)
            # Üreteç her seed'de aynı data date'i verir; sütun tek değerle denenmesin diye seed kadar gün kaydırılır.
            expected = replace(expected, data_date=expected.data_date + timedelta(days=seed))
            for result in results:
                result.tried.update(str(v) for v in _values(expected, result.column) if v is not None)
            for style in HEADER_STYLES:
                path = write_template(expected, folder / f"o2_{seed}_{kind}_{style}.xlsx", header_style=style)
                actual = read_programme(path)
                for result in results:
                    if _values(actual, result.column) != _values(expected, result.column):
                        result.read_ok[style] = False

    expected, _ = generate_programme(size, seed=seeds[0])
    for result in results:
        key = (result.column.sheet, result.column.header)
        path = write_template(expected, folder / f"o2_drop_{result.column.field}.xlsx", drop_columns=[key])
        try:
            read_programme(path)
        except TemplateError as error:
            result.detected_when_missing = key in error.missing_columns
    return results


def format_table(results: list[ColumnResult]) -> str:
    styles = list(HEADER_STYLES)
    lines = [
        "| Sayfa | Sütun | Denenen farklı değer | " + " | ".join(f"Okuma ({s})" for s in styles)
        + " | Eksikse bildirilir | Kabul |",
        "| --- | --- | ---: | " + " | ".join("---" for _ in styles) + " | --- | --- |",
    ]
    for r in results:
        cells = [r.column.sheet, r.column.header, str(len(r.tried))]
        cells += ["evet" if r.read_ok[s] else "HAYIR" for s in styles]
        cells += ["evet" if r.detected_when_missing else "HAYIR", "evet" if r.accepted else "HAYIR"]
        lines.append("| " + " | ".join(cells) + " |")
    accepted = sum(r.accepted for r in results)
    lines.append("")
    lines.append(f"O2: {accepted}/{len(results)} gerekli sütun kabul edildi (hedef {O2_TARGET}).")
    return "\n".join(lines)


# --- Testler ------------------------------------------------------------------------------------

@pytest.fixture(scope="module")
def o2_results(tmp_path_factory):
    return measure_o2(tmp_path_factory.mktemp("o2"))


def test_o2_measures_19_required_columns(o2_results):
    assert len(o2_results) == O2_TARGET


@pytest.mark.parametrize("index", range(O2_TARGET), ids=[f"{c.sheet}:{c.header}" for c in COLUMNS])
def test_o2_column_is_accepted(o2_results, index):
    result = o2_results[index]
    assert result.read_ok == {style: True for style in HEADER_STYLES}, result.column.header
    assert result.detected_when_missing, result.column.header


def test_o2_every_column_is_tried_with_several_values(o2_results):
    # Tek bir değerle denenen sütun "doğru okundu" sayılırsa ölçüm zayıf kalır.
    assert all(len(r.tried) >= 2 for r in o2_results), [r.column.header for r in o2_results if len(r.tried) < 2]


def test_o2_target_is_met(o2_results):
    assert sum(r.accepted for r in o2_results) == O2_TARGET


def test_o2_measurement_notices_a_wrongly_read_column(tmp_path, monkeypatch):
    # Ölçümün kendisi de doğrulanır: reader bir sütunu yanlış okusaydı ölçüm onu "kabul edilmedi" saymalı.
    import tests.test_reader_o2 as module

    real = module.read_programme

    def wrong_resource(path):
        project = real(path)
        for activity in project.activities:
            activity.resource = "wrong"
        return project

    monkeypatch.setattr(module, "read_programme", wrong_resource)
    results = measure_o2(tmp_path, seeds=(0,), size=DEFAULT_SIZE)

    rejected = [r.column.field for r in results if not r.accepted]
    assert rejected == ["resource"]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m tests.test_reader_o2", description="O2 measurement")
    parser.add_argument("--seeds", type=int, default=len(DEFAULT_SEEDS), help="number of seeds (default 5)")
    parser.add_argument("--size", type=int, default=DEFAULT_SIZE, help="activities per programme (default 200)")
    args = parser.parse_args(argv)
    with tempfile.TemporaryDirectory() as folder:
        results = measure_o2(Path(folder), seeds=tuple(range(args.seeds)), size=args.size)
    print(format_table(results))
    return 0 if sum(r.accepted for r in results) == O2_TARGET else 1


if __name__ == "__main__":
    sys.exit(main())
