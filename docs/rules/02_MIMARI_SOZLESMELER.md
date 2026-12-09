# 02 — Mimari ve sabit sözleşmeler

Kural seti sürüm 1.3 · 2026-12-09

Bu dosyanın tek amacı: **hangi kodun nerede duracağını, kimin olduğunu ve modüllerin birbirine hangi
sabit arayüzlerle bağlandığını** tanımlamak. Yedi ayrı araçla yazılan kodun birleşince çalışması bu
dosyaya bağlıdır. Buradaki bir adı, imzayı, sütunu ya da sayfa adını kendi başına değiştirme (bölüm 10).

## 1. Teknoloji yığını

| Katman | Seçim |
| --- | --- |
| Dil | Python ≥ 3.11 (CI: 3.12). Paketler repo kökünde; komutlar repo kökünden `python -m <paket>` ile çalışır |
| Excel okuma ve yazma | openpyxl |
| Değer temizleme | `re` (düzenli ifadeler) |
| Dosya ve klasörler | `pathlib` |
| Paralellik | `concurrent.futures.ThreadPoolExecutor` (klasör modu) |
| Bilgi grafiği | RDFLib |
| Doğrulama | SHACL, pySHACL (**her zaman `advanced=True`**; yoksa SPARQL hedefleri sessizce boş kalır) |
| Oranlar ve BEI | SPARQL 1.1, `shapes/queries/*.rq` ve `graph/metrics.py` içinde |
| Testler | pytest (mevcut `unittest` tarzı testler de pytest ile çalışır) |

Bağımlılıklar repo kökündeki `pyproject.toml`'da tutulur: `dependencies = rdflib, pyshacl, openpyxl`,
`[project.optional-dependencies] dev = pytest`. Paket listesi `[tool.setuptools] packages` altında açıkça
yazılır (`reader`, `graph`, `report`, `cli`); otomatik keşif kullanılmaz. Dosyanın sahibi Arda Çiftçi'dir.
Yeni bir kütüphaneye ihtiyaç varsa kendi branch'inde `pyproject.toml`'u düzenleme; `04_GIT_AKISI.md`
bölüm 8'deki ortak dosya talebini kullan. Ağa bağlanan bir kütüphane (HTTP istemcisi, bulut SDK'sı,
dil modeli istemcisi) eklenmez (`01` bölüm 5).

## 2. Klasörler, dosyalar ve sahiplik

Bir dosyanın sahibi olmayan üye ve onun aracı, o dosyayı oluşturmaz ve değiştirmez. `graph/` ve `tests/`
klasörleri **dosya dosya** bölünmüştür; yeni bir dosya, satırında "yeni dosyalar" yazan üyenindir.

| Yol | İçerik | Sahip | İkinci (reviewer) |
| --- | --- | --- | --- |
| `reader/` | Şablon okuyucu: sütun kontrolü, değer temizleme, `Project` üretimi, boş şablon üretici | aysu | esra |
| `graph/__init__.py`, `graph/vocabulary.py`, `graph/models.py` | Program sözlüğü, veri sınıfları, Excel'den RDF'e eşleme (`programme_to_graph`) | eylem | burak |
| `graph/schedule.ttl`, `graph/ARCHITECTURE.md` | Sözlüğün RDFS hâli, mimari belgesi (yeni) | eylem | burak |
| `graph/ratios.py`, `graph/audit.py` | Kontrol 1–5 oranları; 12 kontrolün tek giriş noktası | burak | eylem |
| `shapes/dcma_1_5.ttl`, `shapes/queries/` | Kontrol 1–5 shape'leri, eşikleri ve SPARQL oran sorguları | burak | eylem |
| `graph/metrics.py`, `graph/validator.py`, `graph/GUIDE_TR_EN.md` | Kontrol 6–11 ve BEI oranları; pySHACL doğrulayıcı; modül kılavuzu | ardac | burak |
| `shapes/float_date_resource_shapes.ttl` | Kontrol 6–11 shape'leri, kontrol 6–14 eşikleri | ardac | burak |
| `report/` | Excel audit raporu: Summary, Findings, Method | arda | aysu |
| `cli/` | Komut satırı, klasör modu, klasör özet tablosu | esra | arda |
| `tests/synthetic/`, `tests/conftest.py`, `tests/__init__.py`, `tests/TEST_PLAN.md`, `tests/test_generator.py`, `tests/test_scenarios.py`, `tests/test_performance.py` | Sentetik program üreteci, ortak test düzeni, proposal senaryoları, performans testi | mehmet | ardac |
| `tests/test_dcma_1_5.py`, `tests/test_ratios.py`, `tests/test_audit.py`, `tests/test_uctan_uca.py`, `tests/test_review_6_11.py`, `tests/test_s3.py`, `tests/data/ornek_program.ttl` | Kontrol 1–5 ve giriş noktası testleri (mevcut) | burak | eylem |
| `tests/test_s4.py`, `tests/test_s5.py`, `tests/test_integration_compat.py` | Kontrol 6–11 testleri (mevcut) | ardac | burak |
| `tests/test_cli.py`, `tests/test_s7_*.py` | CLI testleri | esra | arda |
| `tests/test_reader_*.py`, `tests/test_s1_*.py`, `tests/test_s2_*.py` | Reader testleri | aysu | esra |
| `tests/test_mapping.py`, `tests/test_vocabulary.py` | Sözlük ve mapper testleri | eylem | burak |
| `tests/test_report_*.py`, `tests/test_s6_*.py` | Rapor testleri | arda | aysu |
| `tests/data/` (yeni dosyalar) | Sentetik test verisi (yalnızca metin: `.ttl`, `.csv`; `.xlsx` testte üretilir) | mehmet | ardac |
| `proposal/` | Proposal dosyaları ve work log zinciri | arda | aysu |
| `AGENTS.md`, `docs/rules/` | Kural seti | arda | herhangi bir üye |
| `README.md`, `pyproject.toml`, `.gitignore`, `.gitattributes`, `.github/` | Ortak yapılandırma, CI, PR şablonu | ardac | arda |
| `docs/guide/` | Kullanıcı kılavuzu (şablona aktarma, çalıştırma, raporu okuma) | aysu | esra |
| `docs/customer/`, `docs/validation/` | Müşteri görüşmeleri, planlama ekibiyle doğrulama | arda | aysu |
| `docs/reports/` | Test raporu | mehmet | eylem |
| `docs/minutes/` | Haftalık toplantı notları | burak | aysu |
| `docs/analysis/<slug>-<konu>.md` | Üyenin analiz ve inceleme belgeleri | o üye | modülünün ikincisi |
| `docs/worklog/<slug>.md` | Üyenin work log taslakları ve devir notu | o üye | — |

Mevcut testler başka bir üyenin modülünü de çağırabilir (ör. `test_uctan_uca.py` mapper'ı kullanır);
sahiplik dosyanın kimde olduğuna göredir, test edilen modüle göre değil.

**Repoya girmeyenler** (`.gitignore`): `.venv/`, `__pycache__/`, `*.xlsx`, `*.xlsm`, `*.xls`, `*.xer`,
`*.mpp`, `audit_reports/`, `.env`. Excel dosyaları hiçbir zaman
commit edilmez: test şablonları testin içinde `tmp_path` altında üretilir, boş şablonu `python -m reader.make_template`
üretir. Gerçek programlar repo klasörünün **dışında** tutulur.

Aktivite adımlarının sahipleri (`01_PROJE.md` bölüm 3): 1 ve 8 → `cli/`; 2, 3 → `reader/`; 4 → `graph/models.py`;
5 → `graph/validator.py` (shape'ler: `shapes/`); 6 → `graph/ratios.py`, `graph/metrics.py`; 7 → `report/`
(klasör özeti: `cli/`). Adımları birbirine bağlayan tek yer `graph/audit.py`'dir.

```
cli  ──► reader.read_programme ──► graph.audit.audit_programme ──► report.write_report
                                       │
                                       ├─ graph.models.programme_to_graph      (eylem)
                                       ├─ graph.validator.validate_programme_graph (ardac) ← shapes/*.ttl
                                       ├─ graph.ratios.compute_ratios           (burak) ← shapes/queries/*.rq
                                       └─ graph.metrics.evaluate_checks_6_to_11_and_bei (ardac)
```

## 3. Adlandırma ve kimlikler

**Namespace.** Tek bir yerde tanımlıdır ve Python'da oradan içe aktarılır:

```python
# graph/vocabulary.py
SCHED = Namespace("http://example.org/schedule#")   # K-001
```

Turtle ve SPARQL dosyalarında önek her zaman `sched:` olur ve aynı adresi gösterir. Değişirse
(K-001) bütün `.ttl` ve `.rq` dosyaları ile `graph/validator.py`'deki sorgu aynı PR'da değişir.

**IRI şeması** (`graph/models.py` üretir; değişmez):

| Şey | IRI |
| --- | --- |
| Proje | `sched:project_main` (bir grafikte bir proje) |
| Aktivite | `sched:activity_<Activity ID>` — ör. `sched:activity_A1020` |
| İlişki | `sched:relationship_<n>` — `n`, `Project.relationships` listesindeki 1'den başlayan sıradır |
| Kontrol düğümü | `sched:Check<numara>` — ör. `sched:Check6` (kural dosyalarında) |
| Shape | `sched:Check<numara>_<Ad>Shape` — ör. `sched:Check6_HighFloatShape` |

Activity ID IRI'nin parçası olduğu için reader onu boşluksuz ve IRI'ye uygun karakterlerle teslim eder
(bölüm 5.4). İlişki sırası reader'ın satır sırasıdır: reader boş satırları atlar ama sırayı değiştirmez.

**Yazım.** Python `snake_case`; RDF özellikleri `camelCase` (`sched:totalFloat`); sınıflar `PascalCase`;
tarihler `datetime.date`; süre, float ve lag **iş günü** olarak `float`.

**Sonuç değerleri** (`graph/metrics.py`; bütün modüller bu sabitleri içe aktarır, metni elle yazmaz):

| Sabit | Değer |
| --- | --- |
| `PASS` | `"Pass"` |
| `FAIL` | `"Fail"` |
| `NOT_APPLICABLE` | `"Not Applicable"` |

**Kanonik değerler.** Reader şablondan gelen yazımları aşağıdaki biçimlere çevirir; kontroller büyük/küçük
harfe duyarsız karşılaştırsa da (`LCASE`) başka modüller yalnızca bu biçimlere güvenir:

| Alan | Değerler |
| --- | --- |
| `Activity.activity_type` | `Task`, `Milestone`, `Level of Effort`, `Summary` |
| `Activity.status` | `Not Started`, `In Progress`, `Complete` |
| `Relationship.relationship_type` | `FS`, `SS`, `FF`, `SF` |
| `Activity.constraint_type` (sert kısıtlar) | `Must Start On`, `Must Finish On`, `Start No Later Than`, `Finish No Later Than`, `Mandatory Start`, `Mandatory Finish` — **birebir bu yazımla**; kontrol 5 bunları büyük/küçük harfe duyarlı bir düzenli ifadeyle arar (`shapes/queries/check5_hard_constraints.rq`) |
| `Activity.constraint_type` (diğerleri) | Dışa aktarıldığı gibi, baştaki ve sondaki boşluklar silinmiş; yoksa `None` |

## 4. Veri modeli (sözlük terimleri)

`graph/vocabulary.py` bu terimleri tanımlar; `graph/schedule.ttl` (EYL-R2) aynılarını `rdfs:label` ve
`rdfs:comment` ile yazar. Diğer modüller yalnızca bu adları kullanır.

| Sınıf | Özellikler |
| --- | --- |
| `sched:Project` | `sched:projectName`, `sched:dataDate` |
| `sched:Activity` | `sched:activityId`, `sched:activityName`, `sched:activityType`, `sched:status`, `sched:duration`, `sched:start`, `sched:finish`, `sched:actualStart`, `sched:actualFinish`, `sched:totalFloat`, `sched:constraintType`, `sched:baselineFinish`, `sched:resource`, `sched:dataDate` (projeden kopya) |
| `sched:IncompleteActivity` | Mapper'ın ek türü: türü Task ve durumu Complete olmayan aktivite |
| `sched:PositiveDurationActivity` | Mapper'ın ek türü: yukarıdakilerden süresi > 0 olan |
| `sched:Relationship` | `sched:predecessor` (aktivite IRI'si), `sched:successor` (aktivite IRI'si), `sched:relationshipType`, `sched:lag` |
| `sched:Check` | `sched:checkNumber`, `sched:checkName`, `sched:thresholdPercent` ya da `sched:thresholdIndex`, `sched:comparison` (`<=` / `>=`), `sched:countingRule`, `sched:ratioQuery` (yalnızca 1–5) |
| `sched:Finding`, `sched:AuditReport` | Sözlükte tanımlı; grafiğe yazılmaz, Python'da `graph.models` sınıflarıyla taşınır |

Boş bir hücre için üçlü yazılmaz (ör. baseline finish yoksa `sched:baselineFinish` yok). Kontrol 11 ve 14'ün
"Not Applicable" kararı buna dayanır; boş değeri `0` ya da boş string olarak yazma.

## 5. Python sözleşmeleri

Aşağıdaki adlar ve imzalar sabittir. Bir modül diğerine yalnızca bu adlar üzerinden dokunur; başka bir
paketin burada yazmayan fonksiyonlarını ve alt çizgiyle başlayan adlarını içe aktarma.

### 5.1 `graph/models.py` — sahip: eylem (mevcut kod)

```python
@dataclass
class Activity:
    id: str
    name: str
    activity_type: str = "Task"
    status: str = "Incomplete"          # reader her zaman bölüm 3'teki kanonik değeri verir
    duration: float = 0.0
    start: Optional[date] = None
    finish: Optional[date] = None
    actual_start: Optional[date] = None
    actual_finish: Optional[date] = None
    total_float: Optional[float] = None
    constraint_type: Optional[str] = None
    baseline_finish: Optional[date] = None
    resource: Optional[str] = None

@dataclass
class Relationship:
    predecessor: str                     # Activity.id
    successor: str                       # Activity.id
    relationship_type: str = "FS"
    lag: float = 0.0

@dataclass
class Project:
    name: str
    data_date: date
    activities: list[Activity] = field(default_factory=list)
    relationships: list[Relationship] = field(default_factory=list)

@dataclass
class Check:
    number: int
    name: str
    threshold: float
    counting_rule: str

@dataclass
class CheckResult:
    check_number: int
    check_name: str
    measured_value: Optional[float]      # 1–11: yüzde (5.0 = %5); 14: indeks (0.95); hesaplanamadıysa None
    threshold: float
    status: str                          # PASS | FAIL | NOT_APPLICABLE
    offending_count: int = 0
    total_applicable: int = 0
    comparison: str = "<="

@dataclass
class Finding:
    check_number: int
    target_id: str                       # aktivite için Activity ID ("A1020"); ilişki için "relationship_<n>"
    measured_value: Optional[str]
    message: str

@dataclass
class AuditReport:
    project: Project
    check_results: dict[int, CheckResult] = field(default_factory=dict)
    findings: list[Finding] = field(default_factory=list)

def programme_to_graph(project: Project) -> rdflib.Graph
```

Bu sınıflar `frozen` değildir (mevcut kod). Alan eklemek, adını ya da varsayılanını değiştirmek
sözleşme değişikliğidir (bölüm 10). `Finding.target_id` bir ilişkiyi gösteriyorsa rapor, `n`'inci ilişkiyi
`report.project.relationships[n - 1]` ile bulup "predecessor → successor (tür, lag)" olarak yazar.

### 5.2 `graph/audit.py` — sahip: burak (mevcut kod)

```python
SHAPES_FILES: tuple[Path, Path]          # (shapes/dcma_1_5.ttl, shapes/float_date_resource_shapes.ttl)
INDEX_CHECKS: set[int]                   # {14}: değeri yüzde değil indeks olan kontroller

def audit_programme(project: Project, shapes_files: Iterable[str | Path] = SHAPES_FILES) -> AuditReport
def run_all_checks(data: Graph, shapes_files: Iterable[str | Path] = SHAPES_FILES
                   ) -> tuple[dict[int, CheckResult], list[Finding]]

python -m graph.audit <program.ttl>      # geliştirici için terminal özeti
```

`check_results` anahtarları numara sırasıyla `1`…`11` ve `14`'tür; on iki kontrolün hepsi her zaman
döner. `findings` kontrol numarası ve `target_id` ile sıralıdır. CLI ve rapor **yalnızca** bu modülü çağırır;
`ratios`, `metrics` ve `validator`'a doğrudan gitmez (tek istisna aşağıdaki `load_check_definitions`).

### 5.3 `graph/validator.py` ve `graph/metrics.py` — sahip: ardac (mevcut kod)

```python
# graph/validator.py
def load_shapes_graph(shapes_paths: str | Path | Iterable[str | Path] | None = None) -> Graph
def load_check_definitions(shapes_graph: Graph) -> list[Check]     # 12 kontrolün numara, ad, eşik, sayım kuralı
def validate_programme_graph(data_graph: Graph, shapes_file_path=None) -> list[Finding]

# graph/metrics.py
PASS, FAIL, NOT_APPLICABLE: str
def evaluate_checks_6_to_11_and_bei(graph: Graph, *, max_float=..., max_duration=..., thresholds=...
                                    ) -> dict[int, CheckResult]
```

Rapor, Method sayfası için `load_check_definitions(load_shapes_graph(SHAPES_FILES))` çağırır.
`sched:comparison` değerini `CheckResult.comparison` taşır.

### 5.4 `reader/` — sahip: aysu (yeni)

```python
# reader/template.py
SHEETS: tuple[str, str, str] = ("Project", "Activities", "Relationships")

@dataclass(frozen=True)
class Column:
    sheet: str              # "Activities"
    field: str              # dataclass alanı: "total_float"
    header: str             # şablondaki başlık: "Total Float"
    aliases: tuple[str, ...]  # kabul edilen diğer başlıklar (K-005)
    required: bool          # başlık şablonda olmalı mı

COLUMNS: tuple[Column, ...]                       # 19 gerekli sütun (bölüm 6.1)

# reader/errors.py
@dataclass(frozen=True)
class CellError:
    sheet: str
    row: int                # Excel satır numarası (başlık 1. satır)
    column: str             # şablondaki başlık
    value: str
    message: str            # İngilizce, kullanıcıya gösterilebilir (K-006)

class TemplateError(Exception):
    missing_sheets: list[str]
    missing_columns: list[tuple[str, str]]   # (sayfa, başlık)
    cell_errors: list[CellError]

# reader/clean.py
def parse_duration(value: object) -> float        # 12, "12", "12d", "12 d", "12 days", "12 gün" -> 12.0
def parse_date(value: object) -> date | None      # Excel tarihi, "2026-11-01", "01.11.2026"; boş -> None
def parse_number(value: object) -> float | None   # "-3", "-3d", "5 gün"; boş -> None
def normalise_type(value: object) -> str           # bölüm 3 kanonik değerleri; bilinmeyen -> ValueError
def normalise_status(value: object) -> str
def normalise_relationship_type(value: object) -> str
def normalise_constraint(value: object) -> str | None
def clean_activity_id(value: object) -> str        # boşlukları siler; IRI'ye uymayan karakter -> ValueError

# reader/read.py
def read_programme(path: Path) -> Project

# Boş şablon
python -m reader.make_template <çıktı.xlsx>
```

`read_programme` davranışı (S1, S2):

1. Sayfalar ve başlıklar kontrol edilir. Eksik sayfa ya da gerekli başlık varsa **hepsi birden**
   `TemplateError` ile bildirilir; hiçbir satır okunmaz.
2. Satırlar okunur, her hücre `clean.py` ile temizlenir. Okunamayan hücreler toplanır; en az biri varsa
   bütün liste `TemplateError.cell_errors` ile bildirilir. **Kısmi bir `Project` dönmez**: yanlış bir
   raporun hiç rapor olmamasından kötü olduğu kabul edilir (S2'nin "so that" kısmı).
3. Başlık eşleme büyük/küçük harfe ve baştaki/sondaki boşluğa duyarsızdır.
4. Tamamen boş satırlar atlanır; sıra korunur.
5. Bir ilişki şablonda olmayan bir Activity ID'yi gösteriyorsa bu bir `CellError`'dır.
6. Fonksiyon dosyaya yazmaz, ağa çıkmaz, girdi dosyasını değiştirmez.

### 5.5 `report/` — sahip: arda (yeni)

```python
# report/writer.py
SHEET_NAMES: tuple[str, str, str] = ("Summary", "Findings", "Method")

def write_report(report: AuditReport, out_path: Path,
                 shapes_files: Iterable[str | Path] = SHAPES_FILES) -> Path
```

Yolu döndürür; klasör yoksa oluşturur; dosya varsa üzerine yazar. Sayfaların içeriği bölüm 6.2'dedir.
Rapor yazıcı kontrol hesaplamaz: yalnızca `AuditReport`'u ve kural dosyalarındaki tanımları yazar.

### 5.6 `cli/` — sahip: esra (PR #1'deki `select_workbooks` mevcut)

```python
# cli/__main__.py
def select_workbooks(path: Path) -> list[Path]      # PR #1: tek .xlsx ya da klasördeki .xlsx'ler (~$ hariç)
def main(argv: list[str] | None = None) -> int

# cli/summary.py
def write_folder_summary(rows: list[FolderRow], out_path: Path) -> Path

@dataclass(frozen=True)
class FolderRow:
    file: str
    project: str | None
    data_date: date | None
    report: str | None          # rapor dosyasının adı; hata varsa None
    failed_checks: list[int]
    error: str | None           # TemplateError ya da beklenmeyen hata mesajı
```

Komut satırı:

```
python -m cli <dosya.xlsx | klasör> [--out KLASÖR] [--shapes DOSYA ...] [--workers N]
```

| Durum | Davranış | Çıkış kodu |
| --- | --- | --- |
| Tek dosya, sorunsuz | `<KLASÖR>/<dosya-adı>_audit.xlsx` yazılır, yolu ekrana basılır | 0 |
| Tek dosya, `TemplateError` | Eksik sayfa/sütunlar ve hücre hataları (sayfa, satır) yazılır; **rapor yazılmaz** | 1 |
| Klasör | Her dosya kendi thread'inde; her sorunsuz dosyanın raporu; `<KLASÖR>/folder_summary.xlsx` her dosyayı listeler. Hatalı dosya diğerlerini durdurmaz, özette `error` ile görünür | Hepsi sorunsuzsa 0, en az biri hatalıysa 1 |
| Kural dosyası yok, Turtle değil ya da kontrol düğümleri eksik (K-012) | `audit_programme`'ın hata mesajı yazılır; **rapor yazılmaz**; klasörde dosyanın satırı özette `error` ile | 1 |
| Yol yok, `.xlsx` yok, yanlış argüman | `argparse` hata mesajı | 2 |

`--out` verilmezse rapor girdi dosyasının (ya da klasörün) içinde `audit_reports/` alt klasörüne yazılır.
`--shapes` verilirse `audit_programme(..., shapes_files=...)` ve `write_report(..., shapes_files=...)` bu dosyalarla
çağrılır (S5: firma kendi eşiklerini kendi kopyasında tutar). `--workers` varsayılanı `min(4, dosya sayısı)`.

### 5.7 `tests/synthetic/` — sahip: mehmet (yeni)

```python
# tests/synthetic/generator.py
@dataclass(frozen=True)
class SeededDefect:
    check_number: int       # 1–11 ya da 14
    target_id: str          # Finding.target_id ile aynı biçim

def generate_programme(n_activities: int = 200, *, seed: int = 0,
                       defects: dict[int, int] | None = None) -> tuple[Project, list[SeededDefect]]
# defects: {kontrol numarası: kaç hata}. None -> hatasız program: on iki kontrolün hepsi PASS.
# Aynı seed her zaman aynı programı üretir.

def write_template(project: Project, path: Path, *, drop_columns: Iterable[tuple[str, str]] = (),
                   header_style: str = "default") -> Path
# Programı reader.template.COLUMNS biçiminde üç sayfalı .xlsx olarak yazar.
# drop_columns: (sayfa, başlık) çiftleri; S2 ve Rejection senaryosu için.
# header_style: "default" ya da "aliases" (K-005'teki diğer başlıklarla).

python -m tests.synthetic.measure [--seeds N] [--size N]     # O1 ölçümü
```

`tests/` bir paket olarak içe aktarılır (`tests/__init__.py` mevcut). Üreteç yalnızca testlerde ve ölçümde
kullanılır; ürün kodu (`reader/`, `graph/`, `report/`, `cli/`) `tests` paketini içe aktarmaz.

## 6. Dosya sözleşmeleri

### 6.1 Girdi şablonu (19 gerekli sütun, O2)

Başlıklar kesindir (K-005, 6 Aralık; firmanın onayı). Kabul edilen diğer yazımlar `reader/template.py`'deki
`aliases` listeleridir. Süreler, total float ve lag iş günüdür (`12`, `12d`, `12 days`, `12 gün`, `12 iş günü`);
saat, takvim günü, hafta ve ay kabul edilmez. `field` sütunu değişmez.

| Sayfa | Başlık | `field` | Tür |
| --- | --- | --- | --- |
| Project | Project Name | `name` | metin |
| Project | Data Date | `data_date` | tarih |
| Activities | Activity ID | `id` | metin (IRI'ye uygun) |
| Activities | Activity Name | `name` | metin |
| Activities | Activity Type | `activity_type` | kanonik değer |
| Activities | Status | `status` | kanonik değer |
| Activities | Duration | `duration` | iş günü |
| Activities | Start | `start` | tarih |
| Activities | Finish | `finish` | tarih |
| Activities | Actual Start | `actual_start` | tarih, boş olabilir |
| Activities | Actual Finish | `actual_finish` | tarih, boş olabilir |
| Activities | Total Float | `total_float` | iş günü, negatif olabilir |
| Activities | Constraint Type | `constraint_type` | metin, boş olabilir |
| Activities | Baseline Finish | `baseline_finish` | tarih, boş olabilir |
| Activities | Resource | `resource` | metin, boş olabilir |
| Relationships | Predecessor | `predecessor` | Activity ID |
| Relationships | Successor | `successor` | Activity ID |
| Relationships | Relationship Type | `relationship_type` | kanonik değer |
| Relationships | Lag | `lag` | iş günü, boş → 0 |

"Gerekli" başlığın şablonda bulunması demektir; "boş olabilir" yazan sütunların hücreleri boş kalabilir.
Project sayfası iki biçimde okunur: ilk satır başlık, ikinci satır değer; ya da A sütununda başlık, B sütununda değer.

### 6.2 Rapor (O3)

Sayfa adları ve sırası sabittir: `Summary`, `Findings`, `Method`.

| Sayfa | İçerik |
| --- | --- |
| Summary | Üstte: proje adı, data date, aktivite sayısı, ilişki sayısı (S1), kural dosyalarının adları, raporun oluşturulma zamanı. Altında her kontrol için bir satır, numara sırasıyla: `Check`, `Name`, `Value`, `Threshold`, `Result`, `Offending`, `Applicable`. Değer 1–11'de yüzde, 14'te indeks; `None` ise boş. `Result` hücresi `PASS`/`FAIL`/`NOT_APPLICABLE` metnini taşır |
| Findings | Her bulgu bir satır: `Check`, `Name`, `Target type` (Activity / Relationship), `Target`, `Measured value`, `Message`. İlişki hedefi "predecessor → successor (tür, lag)" biçiminde; aktivite hedefi Activity ID ve adı. Bulgu yoksa yalnızca başlık satırı |
| Method | Her kontrol için: `Check`, `Name`, `Threshold`, `Comparison`, `Counting rule` (kural dosyasındaki `sched:countingRule`). Altında sabit not: değerler dışa aktarıldığı gibi alınmıştır, program yeniden hesaplanmamıştır; data date |

Rapor yalnızca bu üç sayfadır; grafik, makro, dış bağlantı içermez.

### 6.3 Klasör özeti

`folder_summary.xlsx`, tek sayfa `Folder summary`: `File`, `Project`, `Data date`, `Report`, `Failed checks`,
`Error` (`FolderRow` alanları). Dosya adına göre sıralı.

## 7. Kural dosyaları (shape'ler ve eşikler)

- Eşikler **yalnızca** `shapes/*.ttl` dosyalarında durur (S5, K-003): oran eşikleri `sched:CheckN`
  düğümlerinde, kontrol 6 ve 8'in gün sınırı ilgili shape'in `sh:maxInclusive` değerinde. Kodda eşik sabiti olmaz.
- Her `sched:CheckN` düğümünde `sched:checkNumber`, `sched:checkName`, eşik, `sched:comparison` ve
  `sched:countingRule` bulunur. Rapor bunları okur; eksik alan raporda boş hücre üretir, sessiz bir varsayılan değil.
- Kontrol 5'in sert kısıt listesi iki yerde durur (`dcma_1_5.ttl` ve `check5_hard_constraints.rq`) ve
  aynı kalmalıdır; `tests/test_ratios.py` farkı yakalar.
- Kural dosyasının kopyasıyla çalışmak serbesttir (`--shapes`); kopyada da on iki kontrolün düğümü bulunmalıdır.
- pySHACL her zaman `advanced=True` ile çalışır.

## 8. Dış dünya

Araç ağa çıkmaz, ortam değişkeni ya da gizli anahtar kullanmaz, kullanıcı bilgisayarında girdi dosyası ve
rapor klasörü dışında dosya yazmaz. Bunlardan birini gerektiren bir ihtiyaç kapsam değişikliğidir.

## 9. Test sözleşmesi

- Her story'nin kabul testi en az bir testtir ve dosya ya da fonksiyon adında story geçer: `test_s6_...`.
- Proposal'ın dört senaryosu (`01` bölüm 7) `tests/test_scenarios.py`'de; sınır senaryosu `tests/test_s4.py`'de zaten vardır.
- Performans (D5): `tests/test_performance.py`, 1.000 aktiviteli sentetik programda `audit_programme` < 30 sn;
  `@pytest.mark.slow` ile işaretlenir, CI'da çalışır, yerelde `-m "not slow"` ile atlanabilir.
- Repo kökünde `python -m pytest -q` tek komuttur; testler internete çıkmaz.

## 10. Sözleşme değişikliği prosedürü

Bu dosyadaki bir ad, imza, alan, IRI, sütun, sayfa adı ya da komut satırı davranışını değiştirmek gerekiyorsa:

1. Dur. Kendi branch'inde sözleşmenin farklı bir hâlini uygulama.
2. Üyeye ne değişmesi gerektiğini ve hangi modülleri etkilediğini söyle.
3. Üye, etkilenen modüllerin sahiplerine ve Eylem'e (mimar) ekip grubundan bildirir.
4. Kabul edilirse: Arda Özcan bu dosyayı ve `07_KARARLAR.md`'yi bir `docs/rules-...` PR'ıyla günceller,
   Eylem onaylar; sürüm numarası artar (`AGENTS.md` bölüm 7).
5. PR `main`'e girince herkes branch'ini güncelleyip kodunu yeni sözleşmeye göre düzeltir.

Karar çıkana kadar eski sözleşmeyle çalış ve ilgili yere `SQC-TODO` bırak (`03_KOD_KURALLARI.md` bölüm 3).
