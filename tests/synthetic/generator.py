# SQC-FILE
# module:   tests.synthetic
# owner:    mehmet          second: ardac
# story:    S1, S7
# contract: 02#5.7 generate_programme, SeededDefect
# depends:  graph.models
# status:   wip
"""Sentetik program üreteci: hatasız bir program kurar ve istenen kontrollere hata tohumlar.

Kim kullanacak?
    - tests/test_generator.py ve diğer üyelerin kabul testleri: "hatasız program" ve "hangi hata nerede"
      bilgisinin tek kaynağı budur.
    - O1 ölçümü (MMS-5, tests/synthetic/measure.py) ve proposal'ın dört senaryosu (MMS-3).

Kurallar tests/synthetic/DESIGN.md'dedir; bölüm numaraları yorumlarda o belgeyi gösterir. Üreteç bir
kontrolün sonucunu kendisi hesaplamaz: yalnızca programı kurar ve beklenen bulgu listesini döndürür.
Kontrollerin gerçekten bu bulguları verdiğini testler graph.audit.audit_programme ile doğrular.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from datetime import date, timedelta

from graph.models import Activity, Project, Relationship

# DESIGN 3.2: sabit data date (pazartesi); sistem saatine bakılmaz.
DATA_DATE = date(2026, 6, 1)
PROJECT_LEAD_WORKDAYS = 60
MIN_ACTIVITIES = 20

# Kontrol 12 ve 13 kapsam dışı (01 bölüm 5); 14'ün anlamı DESIGN bölüm 5'te.
SEEDABLE_CHECKS = (*range(1, 12), 14)

# 02 bölüm 3: kontrol 5 bunları birebir bu yazımla arar.
HARD_CONSTRAINTS = (
    "Must Start On",
    "Must Finish On",
    "Start No Later Than",
    "Finish No Later Than",
    "Mandatory Start",
    "Mandatory Finish",
)
SOFT_CONSTRAINT = "Start No Earlier Than"

# DESIGN 3.3: sınır değerleri. 44 bulgu vermez; tohumlanan hatalar 45'ten başlar.
DAY_LIMIT = 44

# DESIGN 4.2: k tane 11 (b) hatası BEI'yi P / (P + k)'ya indirir. BEI >= 0.95 kalması için k <= P / 19.
# Bu bir eşik hesabı değil, üretecin hangi biçimi seçeceğinin sınırıdır; BEI'yi audit_programme hesaplar.
BEI_DIVISOR = 19

COMPLETE = "Complete"
IN_PROGRESS = "In Progress"
NOT_STARTED = "Not Started"
START_ID = "M0000"
FINISH_ID = "M9999"


# SQC-CONTRACT(02#5.7): alanlar ve sırası sabit.
@dataclass(frozen=True)
class SeededDefect:
    check_number: int       # 1–11 ya da 14
    target_id: str          # Finding.target_id ile aynı biçim


# --- Tarih yardımcıları (DESIGN 3.2: hafta içi günler, tatil yok) ------------

def add_workdays(day: date, count: int) -> date:
    """`day`'den `count` iş günü ileri (negatifse geri) gider."""
    step = 1 if count >= 0 else -1
    remaining = abs(count)
    while remaining:
        day += timedelta(days=step)
        if day.weekday() < 5:
            remaining -= 1
    return day


def _workdays_between(first: date, last: date) -> int:
    """`first`'ten `last`'e kaç iş günü var (first < last)."""
    count, day = 0, first
    while day < last:
        day = add_workdays(day, 1)
        count += 1
    return count


# --- Hatasız program (DESIGN bölüm 3) --------------------------------------

def _task(number: int, start: date, rng: random.Random) -> Activity:
    """Bir task'ı tarihleri, durumu ve temiz alanlarıyla kurar (DESIGN 3.2 tablosu ve 3.3)."""
    duration = DAY_LIMIT if rng.random() < 0.1 else rng.randint(3, 20)
    finish = add_workdays(start, duration)
    total_float = DAY_LIMIT if rng.random() < 0.1 else rng.randint(0, 30)
    resource = f"Crew {rng.randint(1, 12):02d}"
    constraint = SOFT_CONSTRAINT if rng.random() < 0.05 else None

    activity = Activity(
        id=f"A{number:04d}",
        name=f"Synthetic activity {number:04d}",
        activity_type="Task",
        duration=float(duration),
        start=start,
        finish=finish,
        total_float=float(total_float),
        constraint_type=constraint,
        resource=resource,
    )
    if finish <= DATA_DATE:
        # Baseline bitişi finish ile data date arasında: iş tamamlanmış ve zamanında (kontrol 11).
        activity.status = COMPLETE
        activity.actual_start, activity.actual_finish = start, finish
        activity.baseline_finish = min(add_workdays(finish, rng.randint(0, 10)), DATA_DATE)
    else:
        # Tamamlanmamış işin baseline'ı data date'ten sonra: vadesi gelmemiştir (kontrol 11 ve 14).
        activity.status = IN_PROGRESS if start < DATA_DATE else NOT_STARTED
        if activity.status == IN_PROGRESS:
            activity.actual_start = start
        activity.baseline_finish = add_workdays(finish, rng.randint(0, 5))
    return activity


def _clean_programme(n_activities: int, seed: int) -> tuple[Project, list[list[str]]]:
    """Hatasız programı ve zincirleri (task kimlikleri, sırasıyla) döndürür."""
    rng = random.Random(seed)
    project_start = add_workdays(DATA_DATE, -PROJECT_LEAD_WORKDAYS)

    # Dört aktivite task değil: başlangıç ve bitiş milestone'u, bir LOE, bir summary.
    task_count = n_activities - 4
    chain_count = max(2, task_count // 10)
    base, extra = divmod(task_count, chain_count)

    tasks: list[Activity] = []
    chains: list[list[str]] = []
    for chain_no in range(chain_count):
        size = base + (1 if chain_no < extra else 0)
        cursor = add_workdays(project_start, rng.randint(0, 20))
        chain = []
        for _ in range(size):
            task = _task(len(tasks) + 1, cursor, rng)
            tasks.append(task)
            chain.append(task.id)
            cursor = add_workdays(task.finish, 1)
        chains.append(chain)

    end = add_workdays(max([t.finish for t in tasks] + [DATA_DATE]), 5)
    start_milestone = Activity(
        START_ID, "Synthetic start", activity_type="Milestone", status=COMPLETE, duration=0.0,
        start=project_start, finish=project_start, actual_start=project_start,
        actual_finish=project_start, baseline_finish=project_start,
    )
    finish_milestone = Activity(
        FINISH_ID, "Synthetic finish", activity_type="Milestone", status=NOT_STARTED, duration=0.0,
        start=end, finish=end, baseline_finish=add_workdays(end, 5),
    )
    # LOE ve summary: bağlantısız, In Progress. Kontrol 1 ve 6–10 yalnızca Task'ı, 11 ve 14 bunlar
    # dışındakileri saydığı için bulgu vermemeleri gerekir (DESIGN 3.1).
    span = float(_workdays_between(project_start, end))
    others = [
        Activity(identifier, name, activity_type=kind, status=IN_PROGRESS, duration=span,
                 start=project_start, finish=end, actual_start=project_start, baseline_finish=end,
                 resource="Crew 01")
        for identifier, name, kind in (
            ("L0001", "Synthetic level of effort", "Level of Effort"),
            ("S0001", "Synthetic summary", "Summary"),
        )
    ]

    relationships = []
    for chain in chains:
        ids = [START_ID, *chain, FINISH_ID]
        relationships.extend(Relationship(pred, succ) for pred, succ in zip(ids, ids[1:]))

    project = Project(
        name=f"Synthetic programme (seed {seed})",
        data_date=DATA_DATE,
        activities=[start_milestone, *tasks, *others, finish_milestone],
        relationships=relationships,
    )
    return project, chains


# --- Hata tohumlama (DESIGN bölüm 4 ve 5) -----------------------------------

class _Seeder:
    """Hataları hatasız programın üzerine uygular ve beklenen bulguları biriktirir.

    Bir hedef (aktivite ya da bağlantı) yalnızca bir hata alır (DESIGN 4.3). Bağlantı hedefleri önce
    hatasız listedeki sıralarıyla tutulur; relationship_<n> numarası bütün hatalardan sonra, silinen
    bağlantılar çıkarılmış son listeden hesaplanır.
    """

    def __init__(self, project: Project, chains: list[list[str]], seed: int) -> None:
        self.project = project
        self.seed = seed
        self.acts = {a.id: a for a in project.activities}
        self.rels = list(project.relationships)
        self.used: set[object] = set()       # aktivite kimlikleri ve ("rel", sıra)
        self.deleted: set[int] = set()
        self.found: list[tuple[int, str | int]] = []   # (kontrol, aktivite kimliği | bağlantı sırası)
        self.bei_form_count = 0

        tasks = [a for a in project.activities if a.activity_type == "Task"]
        counted = [a.id for a in tasks if a.status != COMPLETE]
        in_progress = [a.id for a in tasks if a.status == IN_PROGRESS]
        last_of_chain = {chain[-1] for chain in chains}

        # Vadesi gelen işler (BEI paydası): LOE ve summary dışında baseline'ı data date'te ya da önce olanlar.
        self.planned = sum(
            1 for a in project.activities
            if a.activity_type not in ("Level of Effort", "Summary")
            and a.baseline_finish is not None and a.baseline_finish <= DATA_DATE
        )
        counted_rels = [i for i, r in enumerate(self.rels) if r.successor in counted]

        # Her biçimin aday listesi hatasız programdan bir kez çıkarılır.
        self.candidates: dict[str, list] = {
            "1a": [i for i, r in enumerate(self.rels)
                   if r.successor == FINISH_ID and r.predecessor in last_of_chain
                   and r.predecessor in counted],
            "1b": [i for i, r in enumerate(self.rels)
                   if self.acts[r.predecessor].activity_type == "Task"
                   and self.acts[r.predecessor].status == COMPLETE and r.successor in counted],
            "rel": counted_rels,
            "task": counted,
            "9a": [a.id for a in tasks if a.status == NOT_STARTED],
            "in_progress": in_progress,
            "11a": [a.id for a in tasks if a.status == COMPLETE],
        }

    # Seçim: her biçimin adayları kontrolün kendi akışıyla bir kez karıştırılır, kullanılmamış ilk aday
    # alınır. Böylece bir kontrolün seçimi, başka bir kontrolün hedefiyle çakışmadıkça değişmez (DESIGN 2).
    def _pool(self, rng: random.Random, form: str) -> list:
        pool = list(self.candidates[form])
        rng.shuffle(pool)
        return pool

    def _key(self, form: str, item: object) -> object:
        return ("rel", item) if form in ("1a", "1b", "rel") else item

    def _take(self, pools: dict[str, list], form: str) -> object | None:
        pool = pools[form]
        while pool:
            item = pool.pop(0)
            key = self._key(form, item)
            if key in self.used:
                continue
            if form in ("1a", "1b"):
                # Silinen bağlantının iki ucu da kullanılmamış olmalı (bitiş milestone'u hariç).
                rel = self.rels[item]
                if ({rel.predecessor, rel.successor} - {FINISH_ID}) & self.used:
                    continue
            self.used.add(key)
            return item
        return None

    def seed_check(self, check: int, count: int) -> None:
        rng = random.Random(f"{self.seed}:{check}")
        forms = {
            1: ["1a", "1b"], 2: ["rel"], 3: ["rel"], 4: ["rel"], 5: ["task"], 6: ["task"], 7: ["task"],
            8: ["task"], 9: ["9a", "9b", "9c"], 10: ["task"], 11: ["11a", "11b"],
        }
        if check == 14:
            # DESIGN 5: BEI'yi 0.95'in altına indiren en az sayıda 11 (b) hatası; k > 1 aynı programı verir.
            count = self.planned // BEI_DIVISOR + 1 if count else 0
            forms[14] = ["14"]
        pool_of = {"9b": "in_progress", "9c": "in_progress", "11b": "in_progress", "14": "in_progress"}
        pools = {form: self._pool(rng, pool_of.get(form, form)) for form in forms[check]}

        for number in range(count):
            available = [f for f in forms[check] if pools[f]]
            if check == 11 and self.bei_form_count >= self.planned // BEI_DIVISOR and "11b" in available:
                available.remove("11b")
            item = None
            while available and item is None:
                form = rng.choice(available)
                item = self._take(pools, form)
                if item is None:
                    available.remove(form)
            if item is None:
                raise ValueError(
                    f"Not enough targets to seed {count} defects for check {check} "
                    f"(seeded {number}); use a larger programme or fewer defects."
                )
            self._apply(check, form, item, rng)

    def _apply(self, check: int, form: str, item: object, rng: random.Random) -> None:
        if form in ("1a", "1b"):
            # DESIGN 4.1: bağlantı silinir; ardılı (sayılan task) öncülsüz ya da ardılsız kalır.
            rel = self.rels[item]
            self.deleted.add(item)
            target = rel.predecessor if form == "1a" else rel.successor
            self.used.update({rel.predecessor, rel.successor} - {FINISH_ID})
            self.found.append((1, target))
            return
        if form == "rel":
            rel = self.rels[item]
            if check == 2:
                rel.lag = float(-rng.randint(1, 5))
            elif check == 3:
                rel.lag = float(rng.randint(1, 10))
            else:
                rel.relationship_type = rng.choice(("SS", "FF", "SF"))
            self.found.append((check, item))
            return

        act = self.acts[item]
        if check == 5:
            act.constraint_type = rng.choice(HARD_CONSTRAINTS)
        elif check == 6:
            act.total_float = float(rng.randint(DAY_LIMIT + 1, 120))
        elif check == 7:
            act.total_float = float(-rng.randint(1, 20))
        elif check == 8:
            act.duration = float(rng.randint(DAY_LIMIT + 1, 120))   # tarihler bilerek değişmez
        elif form == "9a":
            act.start = add_workdays(DATA_DATE, -rng.randint(1, 10))
        elif form == "9b":
            act.finish = add_workdays(DATA_DATE, -rng.randint(1, 5))
        elif form == "9c":
            act.actual_start = add_workdays(DATA_DATE, rng.randint(1, 5))
        elif check == 10:
            act.resource = None
        elif form == "11a":
            act.baseline_finish = add_workdays(act.finish, -rng.randint(1, 10))
        elif form in ("11b", "14"):
            act.baseline_finish = add_workdays(DATA_DATE, -rng.randint(1, 10))
            if form == "11b":
                self.bei_form_count += 1
        # Kontrol 14'ün bulgusu yoktur; bulgular kontrol 11'dedir (DESIGN 5).
        self.found.append((11 if check == 14 else check, item))

    def finish(self) -> list[SeededDefect]:
        kept = [(i, r) for i, r in enumerate(self.rels) if i not in self.deleted]
        number_of = {i: n for n, (i, _) in enumerate(kept, start=1)}
        self.project.relationships = [r for _, r in kept]

        defects = [
            SeededDefect(check, f"relationship_{number_of[item]}" if isinstance(item, int) else item)
            for check, item in self.found
        ]
        # audit_programme'ın findings sırasıyla aynı (graph/validator.py).
        return sorted(defects, key=lambda d: (d.check_number, d.target_id))


# SQC-CONTRACT(02#5.7): imza sabit; diğer üyelerin kabul testleri ve O1 ölçümü buna dayanır.
def generate_programme(n_activities: int = 200, *, seed: int = 0,
                       defects: dict[int, int] | None = None) -> tuple[Project, list[SeededDefect]]:
    """Sentetik bir program ve ona tohumlanmış hataların listesini döndürür.

    defects: {kontrol numarası: hata sayısı}; None ya da {} hatasız program verir (on iki kontrol Pass).
    Dönen liste beklenen bulgu listesinin kendisidir: (check_number, target_id) sırasıyla.
    Aynı seed her zaman aynı programı verir. Uygun hedef yetmezse üreteç sessizce daha az hata
    tohumlamaz, ValueError verir.
    """
    if n_activities < MIN_ACTIVITIES:
        raise ValueError(f"n_activities must be at least {MIN_ACTIVITIES}, got {n_activities}")
    defects = dict(defects or {})
    for check, count in defects.items():
        if check not in SEEDABLE_CHECKS:
            raise ValueError(f"Cannot seed defects for check {check}; seedable checks are 1-11 and 14")
        if not isinstance(count, int) or count < 0:
            raise ValueError(f"Defect count for check {check} must be a non-negative integer, got {count!r}")

    project, chains = _clean_programme(n_activities, seed)
    seeder = _Seeder(project, chains, seed)
    for check in sorted(defects):
        seeder.seed_check(check, defects[check])
    return project, seeder.finish()
