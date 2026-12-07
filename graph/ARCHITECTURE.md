# Mimari — Schedule Quality Checker

Sahip: Eylem Sarıbal (`eylem`) · İkinci: Burak Sami Şirin (`burak`) · Görev: EYL-R1, EYL-4 · Process: P04
Kaynak: `proposal/proposal.json` (sıra modeli, sınıf modeli, bileşen modeli), `docs/rules/01`, `02`, `07`
İncelenen kod: `main`, `03557c6` (30 Kasım 2026); bileşen durumu ve riskler `94f83c4` (4 Aralık) ile, son eşitleme
rapor yazıcısının ve CLI seçeneklerinin tamamlandığı `main` (#68, #67, 6 Aralık) ile yapıldı. `v1.0.0` etiketi 9 Aralık 20:00'de atılır (K-011);
bu belge ondan önceki son `main`'i anlatır

Bu belge, proposal'daki mimarinin bugünkü kodla karşılaştırmasıdır. Bölümleri: bileşenler ve
sahipleri, veri akışı, sınırlardaki sözleşmeler, sınıf modeli ve kodla farkları, açık riskler, bu incelemeden
çıkan işler ve final proposal için modeller.
Sözleşmelerin kendisi `docs/rules/02_MIMARI_SOZLESMELER.md`'dedir. Bu belge onları tekrar etmez, yalnızca
nereye bağlandıklarını gösterir. İkisi çelişirse `02` geçerlidir.

Belge EYL-4 görevinde kodla eşitlendi (4 ve 6 Aralık). Final proposal'ın sınıf ve bileşen modelleri 7. bölümdedir.

## 1. Bileşenler ve sahipleri

Proposal'ın bileşen modeli altı parça sayar: CLI, Reader, Mapper, Validator, Metrics ve ReportWriter.
Kodda bunlara bir giriş noktası (`graph/audit.py`) eklenmiştir. Ayrıca Metrics iki modüle bölünmüştür (K-008).

| Bileşen (proposal) | Kod | Sahip | Kütüphane | Durum (6 Ara, `main`) |
| --- | --- | --- | --- | --- |
| CLI | `cli/__main__.py` (`select_workbooks`, `main`), `cli/summary.py` (`FolderRow`, `write_folder_summary`) | esra | argparse, pathlib, ThreadPoolExecutor | Tek dosya modu (ESR-2, #40) ve klasör modu (ESR-3, #55) `main`'de. Seçenekler `--out`, `--shapes` (firmanın kendi kural kopyası, S5) ve `--workers` (#67). Klasörde `--workers` kadar thread (varsayılan `min(4, dosya sayısı)`) dosyaları okur ve raporları yazar; `audit_programme` çağrıları bir kilitle sırayla çalışır (bölüm 5, R8). Geçici yazıcı `cli/_stubs.py` kaldırıldı; CLI yalnızca `report.writer`'ı kullanır |
| Reader | `reader/template.py`, `reader/clean.py`, `reader/errors.py`, `reader/read.py`, `reader/make_template.py` | aysu | openpyxl, re | Hepsi `main`'de (AYS-1, AYS-2 #16, boş şablon üreteci #38) |
| Mapper | `graph/models.py` (`programme_to_graph`), `graph/vocabulary.py` | eylem | RDFLib | `main`'de, testli (PR #2) |
| Validator | `graph/validator.py`, kurallar `shapes/dcma_1_5.ttl` (1–5) ve `shapes/float_date_resource_shapes.ttl` (6–11, 14) | ardac (validator, 6–11 kuralları), burak (1–5 kuralları) | pySHACL (`advanced=True`) | `main`'de |
| Metrics, 1–5 | `graph/ratios.py`, `shapes/queries/check1…5_*.rq` | burak | RDFLib SPARQL | `main`'de |
| Metrics, 6–11 ve BEI | `graph/metrics.py` | ardac | RDFLib SPARQL | `main`'de |
| Giriş noktası (proposal'da yok) | `graph/audit.py` (`audit_programme`, `run_all_checks`) | burak | — | `main`'de; kural dosyaları kontroller çalışmadan önce denetleniyor (BRK-3, #14) |
| ReportWriter | `report/writer.py` (`write_report`, `SHEET_NAMES`) | arda | openpyxl | `main`'de: Summary (ARD-2, #66), Findings ve Method (#68). Kural tanımları önce okunur; kural dosyası okunamazsa yarım rapor yazılmaz (K-012) |
| Sentetik programlar (test) | `tests/synthetic/` (`generate_programme`, `write_template`, `measure.py`) | mehmet | openpyxl | `main`'de: üreteç (#27), Excel yazıcı (#31), O1 ölçümü (#32), proposal'ın dört senaryosu (#49) |

Paketler arası bağımlılık yönü (`03` bölüm 5):

```mermaid
flowchart LR
    cli --> reader
    cli --> audit["graph.audit"]
    cli --> report
    reader --> models["graph.models"]
    report --> audit
    report --> validator["graph.validator"]
    audit --> models
    audit --> validator
    audit --> ratios["graph.ratios"]
    audit --> metrics["graph.metrics"]
    validator --> metrics
    ratios --> metrics
    models --> vocabulary["graph.vocabulary"]
```

Kontrol: `graph/` içindeki hiçbir modül `reader`, `report` ya da `cli`'yi içe aktarmıyor. Ürün kodu `tests`'i
içe aktarmıyor. Kural uygulanıyor.

## 2. Veri akışı

Proposal'ın sıra modeli: mühendis aracı bir yolla çağırır. Reader satırları ya da eksik sütunları döndürür.
Mapper RDF grafiğini kurar. Validator (pySHACL) doğrulama raporunu üretir. Metrics SPARQL ile kontrol
başına bir değer hesaplar. ReportWriter Excel'i yazar. Araç raporun yolunu ekrana basar.

Kodda akış aynı sırayla ilerler. İki fark var. Birincisi, CLI Mapper, Validator ve Metrics'i tek tek çağırmaz;
bu üçünü `graph.audit.audit_programme` tek çağrıda birleştirir (`02` bölüm 2). İkincisi, klasör modunda dosyalar
thread'lerde okunup yazılsa da `audit_programme` çağrıları bir kilitle sırayla çalışır (R8).

```mermaid
sequenceDiagram
    actor PE as Planning engineer
    participant CLI as cli (esra)
    participant R as reader (aysu)
    participant A as graph.audit (burak)
    participant M as graph.models (eylem)
    participant V as graph.validator (ardac)
    participant Q as graph.ratios / graph.metrics
    participant W as report.writer (arda)

    PE->>CLI: python -m cli <dosya | klasör> [--out] [--shapes] [--workers]
    loop her .xlsx (klasörde --workers thread, varsayılan min(4, n); audit_programme kilitle sırayla)
        CLI->>R: read_programme(path)
        alt eksik sayfa/sütun ya da okunamayan hücre
            R-->>CLI: TemplateError (hepsi birden)
            CLI-->>PE: eksikleri yazar, rapor yok (çıkış 1)
        else sorunsuz
            R-->>CLI: Project (kanonik değerler)
            CLI->>A: audit_programme(project, shapes_files)
            A->>M: programme_to_graph(project)
            M-->>A: rdflib.Graph
            A->>V: validate_programme_graph(graph, shapes_files)
            V-->>A: list[Finding]
            A->>Q: compute_ratios (1–5), evaluate_checks_6_to_11_and_bei (6–11, 14)
            Q-->>A: dict[int, CheckResult]
            A-->>CLI: AuditReport
            CLI->>W: write_report(report, out_path, shapes_files)
            W-->>CLI: rapor yolu
        end
    end
    CLI-->>PE: rapor yolları (+ klasörde folder_summary.xlsx)
```

Proposal'daki aktivite modeliyle eşleşme (`01` bölüm 3, `02` bölüm 2): adım 1 ve 8 `cli/`; adım 2 ve 3
`reader/`; adım 4 `graph/models.py`; adım 5 `graph/validator.py` ve `shapes/`; adım 6 `graph/ratios.py` ve
`graph/metrics.py`; adım 7 `report/`. Klasör özetini `cli/` yazar.

## 3. Sınırlardaki sözleşmeler

Her ok, `02`'deki sabit bir sözleşmedir. Bir sınırı değiştirmek `02` bölüm 10'daki prosedürle olur.

| Sınır | Ne geçer | Sözleşme | Kararlar |
| --- | --- | --- | --- |
| Şablon → Reader | Üç sayfalı `.xlsx`, 19 gerekli sütun | `02` 6.1, `reader/TEMPLATE.md` | K-005 (açık) |
| CLI → Reader | `read_programme(path) -> Project`; hata durumunda `TemplateError` (eksik sayfa/sütunlar ve hücre hataları), kısmi `Project` yok | `02` 5.4 | K-010 |
| Reader → Mapper | Kanonik değerli `Project` (`Task`/`Milestone`/…, `Not Started`/`In Progress`/`Complete`, `FS`/`SS`/`FF`/`SF`, sert kısıtlar birebir yazımla), IRI'ye uygun Activity ID, satır sırası korunmuş ilişkiler | `02` 3, 5.1 | K-002 |
| Mapper → Validator ve Metrics | `rdflib.Graph`: IRI şeması (`sched:project_main`, `sched:activity_<id>`, `sched:relationship_<n>`), sözlük terimleri, boş hücre için üçlü yok, `IncompleteActivity` ve `PositiveDurationActivity` ek türleri | `02` 3, 4 | K-001 (açık), K-002 |
| Kural dosyaları → Validator, Metrics, Report | `shapes/*.ttl` içinde shape'ler, `sched:CheckN` düğümleri (numara, ad, eşik, karşılaştırma, sayım kuralı), 1–5 için `sched:ratioQuery` | `02` 7 | K-003 |
| `graph.audit` → CLI ve Report | `audit_programme(project, shapes_files) -> AuditReport`; `check_results` her zaman 12 anahtar (1–11, 14), `findings` sıralı | `02` 5.2 | K-008 |
| Report → Validator | Method sayfası için `load_check_definitions(load_shapes_graph(SHAPES_FILES))` (tek istisna) | `02` 5.3 | — |
| Report → disk | `write_report(report, out_path, shapes_files) -> Path`; sayfalar `Summary`, `Findings`, `Method` | `02` 5.5, 6.2 | K-006 (açık) |
| CLI → disk (klasör) | `write_folder_summary(rows, out_path)`; `FolderRow` | `02` 5.6, 6.3 | K-010 |
| Testler → ürün | `generate_programme`, `write_template` (yalnızca testlerde) | `02` 5.7 | K-007 |

Sonuç metinleri (`Pass`, `Fail`, `Not Applicable`) yalnızca `graph/metrics.py`'de tanımlıdır. `ratios.py` ve
rapor onları oradan içe aktarır (`02` bölüm 3).

## 4. Sınıf modeli ve kodla farkları

Proposal'ın sınıf modeli (`classModel`, `model_Data`): Project, Activity, Relationship, Check, Finding,
AuditReport. Kodda bu altı sınıf `graph/models.py`'de dataclass olarak vardır. Proposal'da olmayan bir yedinci
sınıf, `CheckResult`, de bulunur.

```mermaid
classDiagram
    class Project {
        name: str
        data_date: date
    }
    class Activity {
        id: str
        name: str
        activity_type: str
        status: str
        duration: float
        start, finish: date?
        actual_start, actual_finish: date?
        total_float: float?
        constraint_type: str?
        baseline_finish: date?
        resource: str?
    }
    class Relationship {
        predecessor: str
        successor: str
        relationship_type: str
        lag: float
    }
    class Check {
        number: int
        name: str
        threshold: float
        counting_rule: str
    }
    class CheckResult {
        check_number: int
        check_name: str
        measured_value: float?
        threshold: float
        status: str
        offending_count: int
        total_applicable: int
        comparison: str
    }
    class Finding {
        check_number: int
        target_id: str
        measured_value: str?
        message: str
    }
    class AuditReport
    Project "1" *-- "*" Activity : activities
    Project "1" *-- "*" Relationship : relationships
    Relationship --> Activity : predecessor (id)
    Relationship --> Activity : successor (id)
    AuditReport --> Project : project
    AuditReport "1" *-- "12" CheckResult : check_results
    AuditReport "1" *-- "*" Finding : findings
    Finding ..> Check : check_number
    Finding ..> Activity : target_id
    Finding ..> Relationship : target_id = relationship_n
```

| Sınıf | Proposal | Kod | Fark ve değerlendirme |
| --- | --- | --- | --- |
| Project | Adı ve data date'i var, çok Activity'si var | `name`, `data_date`, `activities`, `relationships` | İlişkiler de Project'te tutuluyor; proposal ilişkinin sahibini söylemiyordu. Uygun. Grafikte proje ile aktiviteler arasında bir bağlantı üçlüsü **yok**: bir grafikte tek proje var (`sched:project_main`) ve her aktivite `sched:dataDate`'in bir kopyasını taşıyor. Tek proje varsayımı klasör modunda da geçerli, çünkü her dosya kendi grafiğini kuruyor (`03` bölüm 5) |
| Activity | id, name, type (task, milestone, level of effort, summary), status, duration, start, finish, actual start, actual finish, total float, constraint type, baseline finish, resource | Aynı 13 alan | Alanlar birebir aynı. **Fark:** `status` varsayılanı `"Incomplete"`, ama bu `02` bölüm 3'teki kanonik değerlerden biri değil. Reader her zaman kanonik değer verdiği için ürün akışında etkisi yok. Elle kurulan test nesnelerinde ise kanonik olmayan bir değer görünür (bölüm 5, R6). Grafikte iki ek tür var (`IncompleteActivity`, `PositiveDurationActivity`) ve `dataDate` kopyası (kontrol 9, 11 ve 14 için) |
| Relationship | Bir predecessor ve bir successor Activity'yi bağlar; türü (FS, SS, FF, SF) ve lag'i var | `predecessor`, `successor` (Activity ID), `relationship_type`, `lag` | Uygun. Grafikte predecessor ve successor aktivite IRI'leridir (kontrol 1'in `sh:inversePath`'i buna dayanır). Relationship'in kendi kimliği yok; IRI'si listedeki sırasından üretiliyor (`relationship_<n>`) |
| Check | Numara, ad, eşik, sayım kuralı | `number`, `name`, `threshold`, `counting_rule` | Proposal'la aynı. Kural dosyasındaki `sched:comparison`, `sched:thresholdIndex` ve `sched:ratioQuery` bu sınıfta taşınmıyor. Raporun Method sayfası `Comparison` sütununu `CheckResult.comparison`'dan alır (`02` 5.3). Eşik yoksa `load_check_definitions` 0.0 döndürüyor (bölüm 5, R5) |
| CheckResult | Yok | 8 alan | Proposal'a eklenmeli (EYL-4): Summary sayfasının satırı budur. Proposal yalnızca "AuditReport holds a result per Check" diyordu |
| Finding | Bir Check'i bir Activity'ye ya da Relationship'e bağlar; ölçülen değer ve mesaj | `check_number`, `target_id`, `measured_value`, `message` | Uygun. Bağlantılar nesne değil kimlik (numara ve `target_id` metni). Finding grafiğe yazılmıyor; sözlükte `sched:Finding` tanımlı ama kullanılmıyor (`02` bölüm 4) |
| AuditReport | Bir Project'e ait; her Check için bir sonuç ve çok Finding | `project`, `check_results` (`dict[int, CheckResult]`), `findings` | Uygun. `sched:AuditReport` sözlükte tanımlı ama grafiğe yazılmıyor |

Mapper'ın grafik tarafı (`programme_to_graph`), bugünkü kodda:

| Alan | Üçlü | Boşsa |
| --- | --- | --- |
| `id`, `name`, `activity_type`, `status` | `xsd:string` | Her zaman yazılıyor; `name` boş string ise boş literal yazılıyor |
| `duration` | `xsd:decimal` | Her zaman yazılıyor (alan zorunlu) |
| `total_float` | `xsd:decimal` | Üçlü yok |
| `start`, `finish`, `actual_start`, `actual_finish`, `baseline_finish` | `xsd:date` | Üçlü yok (kontrol 11 ve 14'ün Not Applicable kararı buna dayanır) |
| `constraint_type`, `resource` | `xsd:string`, baştaki ve sondaki boşluklar silinmiş | Üçlü yok (boş string de yok sayılır) |
| İlişki `lag` | `xsd:decimal` | Her zaman yazılıyor (şablonda boş → 0, `02` 6.1) |

Mapper değer temizlemiyor ve kontrol hesaplamıyor. Tek istisna K-002 filtresi: aktivitenin `IncompleteActivity`
olup olmadığını kendisi belirliyor. Durum karşılaştırması büyük/küçük harfe duyarsız ve `complete` ile
`completed`'ı kabul ediyor.

## 5. Açık riskler

| No | Risk | Etki | Sahibi | Öneri |
| --- | --- | --- | --- | --- |
| R1 | **Performans (D5): Çözüldü (3 Aralık, ACI-3 #33).** 28 Kasım'da 1.000 aktivitede `audit_programme` yaklaşık 80 sn sürüyordu; hedef < 30 sn. Ölçümler (`tests/test_performance.py`, 1.000 aktivite, 1.095 ilişki): mehmet 65.8 sn (#28), eylem 34.7 sn (2 Ara, MacBook Air M4), burak 28.8 ve 27.7 sn (2–3 Ara); #33'ten sonra eylem 3.2 sn (3 Ara, aynı makine) | Yok; D5 karşılanıyor. Klasör modunda süre dosya sayısıyla çarpılır | ardac (ACI-3), burak (BRK-4 koruma testi) | #33 iki adayı uyguladı: (a) kontrol 9 ve 11 artık her aktivite yerine önceden süzülmüş adaylara bakıyor (`InvalidDatesCandidateTarget`, `MissedActivityCandidateTarget`); (c) validator `inference="none"` ile çalışıyor. (b) uygulanmadı, gerek kalmadı; R3'le birlikte açık. Strict xfail kaldırıldı (#44). Koruma: `tests/test_performance.py` (< 30 sn) ve `tests/test_d5_checks_1_5.py` (kontrol 1–5, < 10 sn) |
| R2 | **K-001 namespace: Verildi (2 Aralık 2026).** Adres `http://example.org/schedule#` olarak kalıyor. Adres 16 dosyada geçiyor: `graph/vocabulary.py`, `graph/metrics.py` (16 yerde), `graph/ratios.py`, `graph/validator.py`, `graph/GUIDE_TR_EN.md`, iki `shapes/*.ttl` (her birinde `@prefix` ve `sh:declare`), beş `shapes/queries/*.rq`, `tests/data/ornek_program.ttl`, `tests/test_dcma_1_5.py`, `tests/test_integration_compat.py`, `proposal/proposal_lineage.ttl`. Gerekçe: grafik hiçbir yere yayımlanmıyor, adres yalnızca bir etiket; değiştirmek dört üyenin dosyasını değiştirir ve ürüne bir şey katmaz. Öneri 1 Aralık'ta gruba yazıldı, 2 Aralık 21:00'e kadar itiraz gelmedi | Yok; `example.org` örnekler için ayrılmış bir alan adı olduğundan "geçici" görünür, gerekçe burada ve `07`'de yazılı | eylem, arda | `07_KARARLAR.md`'de "Verildi" olarak işlenmesi arda'da. Yeni dosyalar adresi `graph.vocabulary.SCHED`'den alsın; Python sorgularında metin olarak tekrar yazmak yeni kodda yapılmasın |
| R3 | **Belge ile kod arasında fark: ek türler kullanılmıyor.** `eylem.md` ve `02` bölüm 4, `IncompleteActivity` ve `PositiveDurationActivity`'yi kontrol 6–10'un hedefi olarak anlatıyor. 4 Aralık'ta da hiçbir shape, `.rq` dosyası ya da `metrics.py` sorgusu bu türleri kullanmıyor. K-002 filtresi artık en az yedi yerde yazılı: mapper, `dcma_1_5.ttl`'deki üç hedef (kontrol 1, 2–4, 5), `float_date_resource_shapes.ttl`'deki dört hedef (`IncompleteTaskTarget`, `PositiveDurationTaskTarget` ve #33'le gelen iki aday hedefi), `metrics.py` sorguları ve `shapes/queries/*.rq` | Filtre bir yerde değişip diğerlerinde değişmezse kontroller farklı kümeleri sayar | eylem (mapper), burak ve ardac (shape'ler) | Mapper tarafı testli (EYL-2, `tests/test_mapping.py`). Tek kaynağa geçmek (shape'lerde `sh:targetClass sched:IncompleteActivity`) artık performans için gerekmiyor; yalnızca tutarlılık için. v1.0.0'dan önce yapılmayacaksa `02` bölüm 4'teki cümle "mapper işaretler; shape'ler aynı filtreyi kendi hedeflerinde yazar" diye düzeltilmeli (`02` bölüm 10, arda) |
| R4 | **`schedule.ttl` (EYL-R2) ve RDFS çıkarımı.** `sched:dataDate` hem `sched:Project`'te hem `sched:Activity`'de kullanılıyor. RDFS'te birden fazla `rdfs:domain` "ve" anlamına gelir; `rdfs:domain sched:Activity` yazılsaydı ve sözlük çıkarımla birlikte yüklenseydi, `sched:project_main` bir Activity sayılırdı | Düşük: #33'ten beri validator çıkarım kullanmıyor (`inference="none"`) ve `schedule.ttl` doğrulamaya verilmiyor | eylem | Yapıldı (EYL-R2, #20): `sched:dataDate`'in domain'i yok, gerekçesi `schedule.ttl`'de; `tests/test_vocabulary.py` hem domain'in yokluğunu hem RDFS çıkarımında sayıların değişmediğini sabitliyor. Çıkarım bir gün yeniden açılırsa bu testler uyarır |
| R5 | **Sessiz varsayılanlar.** `load_check_definitions` eşik yoksa 0.0, `get_shape_threshold` shape bulunamazsa 44.0 döndürüyor. `_resolve_check_number` kontrolü bulamazsa 0 döndürüyor. Bunlar `03` bölüm 5'teki "sessizce boş sonuç dönme" ve `02` bölüm 7 ile çelişiyor | Ürün akışında kapandı: `audit_programme` kural dosyalarını kontrollerden önce denetliyor ve eksik ya da bozuk bir tanımda duruyor (BRK-3, #14); CLI bu durumda tek dosya modunda rapor yazmadan 1 ile çıkıyor, klasör modunda o dosyanın satırı özette `error` ile görünüyor (K-012, `02` 5.6). Varsayılanlar yalnızca `validator.py` doğrudan çağrılırsa devreye girer | burak (`audit.py`, yapıldı), esra (CLI, K-012), ardac (`validator.py`) | `validator.py`'deki üç varsayılan duruyor. Kontrol 6–14'te `sched:comparison` kural dosyasından okunmuyor, `metrics.py`'de sabit (#14 review'u) |
| R6 | **`Activity.status` varsayılanı** `"Incomplete"` kanonik değil | Ürün akışında etkisi yok. Testlerde elle kurulan nesneler kanonik olmayan bir durum taşıyor; rapor bir gün durumu yazarsa görünür | eylem | Varsayılanı değiştirmek sözleşme değişikliğidir (`02` 5.1). Şimdilik değiştirilmiyor; EYL-2 testleri kanonik değerlerle kurulur. Gerekirse `02` bölüm 10 ile önerilir |
| R7 | **Tek proje varsayımı.** IRI `sched:project_main` sabit; grafikte proje ile aktivite arasında bağlantı yok | İki programı aynı grafikte birleştirmek yanlış sonuç verir | eylem | Proposal bunu gerektirmiyor (her dosya ayrı kontrol edilir). Bu belgede sınır olarak kayıtlı; değişiklik yok |
| R8 | **Klasör modunda denetim sırayla çalışıyor.** `cli/__main__.py` dosyaları `--workers` kadar thread'de (varsayılan `min(4, dosya sayısı)`) okuyup raporları yazıyor, ama `audit_programme` çağrılarını bir kilitle sıraya koyuyor; koddaki not RDFLib ve pySHACL'ın SPARQL ayrıştırıcısının eşzamanlı çağrılarda hata verebildiğini söylüyor | Klasörün süresi yaklaşık dosya sayısı × tek dosya süresi; 1.000 aktivitede tek dosya 3.2 sn (R1), yani 10 dosya yaklaşık yarım dakika | esra | Doğruluk için doğru seçim; proposal'daki "her dosya kendi thread'inde" cümlesi okuma ve yazma için geçerli. Final proposal'ın `activity` metninde bu ayrım yazılabilir. `--workers`'ı artırmak denetimi hızlandırmaz, yalnızca okuma ve yazmayı paralel yapar |

## 6. Bu incelemeden çıkan işler

Durum: 6 Aralık.

| İş | Kim | Görev | Durum |
| --- | --- | --- | --- |
| `IncompleteActivity` ve `PositiveDurationActivity` için K-002 testleri; boş alan için üçlü yok testleri | eylem | EYL-2 | Yapıldı (#29) |
| `schedule.ttl`'de `sched:dataDate` için domain seçimi ve gerekçesi; çıkarım riskini sabitleyen test | eylem | EYL-R2 | Yapıldı (#20) |
| Namespace kararı: `example.org` kalıyor (2 Ara) | eylem, arda | EYL-1 | Verildi (#42); `07`'ye işlendi (#64, kural seti 1.1) |
| R1 (a)–(c) adaylarının ölçümü ve uygulanması | ardac | ACI-3 | Yapıldı (#33): (a) ve (c), 3.2 sn |
| Bozuk kural dosyasında CLI'ın davranışı | esra, burak | K-012 | Verildi (#64): rapor yok, çıkış 1 |
| `validator.py`'deki sessiz varsayılanlar ve kontrol 6–14'te `sched:comparison` | ardac | — | Açık; ürün akışını etkilemiyor (R5) |
| R3: ek türler ya kullanılsın ya `02` bölüm 4 düzeltilsin | arda, burak, ardac | — | Açık; ekipte konuşulacak |
| Final proposal'ın sınıf, veri, arayüz ve etkileşim modelleri; bileşen diyagramı | eylem → arda | EYL-4 | Yapıldı: 7. bölüm, rapor yazıcısı ve klasör modu `main`'e girdikten sonra kodla kontrol edildi |

## 7. Final proposal için modeller

Final teslimde proposal'ın model alanları (`classModel`, `model_Data`, `model_Interface`, `model_Interaction`,
`sequence`) kodun bugünkü hâline göre güncellenmeli. Aşağıdaki metinler `graph/models.py`, `graph/audit.py`,
`cli/__main__.py` ve kural dosyalarıyla karşılaştırılarak yazıldı; Workbench'e olduğu gibi yapıştırılabilir.
Proposal dosyası arda'nındır; metinler onun ya da final proposal'ı dolduran kişinin kullanması içindir.

Proposal'daki hâline göre farklar: `CheckResult` sınıfı eklendi; ilişkilerin Project'te tutulduğu ve aktiviteleri
kimlikleriyle bağladığı yazıldı; Metrics'in iki modüle bölündüğü (K-008) ve `graph/audit.py` giriş noktası
eklendi; RDF tarafında IRI şeması, `schedule.ttl` ve K-002 türleri anlatıldı.

6 Aralık'ta rapor yazıcısı (`report/writer.py`, #66 ve #68) ve klasör modu (`cli/summary.py`, #55) `main`'e girdikten
sonra metinler koda göre yeniden kontrol edildi: `write_report(report, out_path, shapes_files)`, sayfa adları
`Summary`, `Findings`, `Method`, klasör özeti `folder_summary.xlsx`. Değişiklik gerekmedi.

**`classModel`**
```text
Project has a name and a data date and holds many Activities and many Relationships. Activity has an id, name, type (Task, Milestone, Level of Effort, Summary), status (Not Started, In Progress, Complete), duration, start, finish, actual start, actual finish, total float, constraint type, baseline finish and resource. Relationship links a predecessor Activity to a successor Activity by their ids and has a type (FS, SS, FF, SF) and a lag. Check has a number, a name, a threshold and a counting rule, read from the rules files. CheckResult is the outcome of one Check for the project: measured value, threshold, comparison, status (Pass, Fail or Not Applicable), the number of offending items and the number of applicable items. Finding links one Check, by its number, to one Activity or Relationship, by its id, and has a measured value and a message. AuditReport belongs to one Project and holds one CheckResult per check (1 to 11 and 14) and the list of Findings.
```

**`model_Data`**
```text
Class diagram: Project, Activity, Relationship, Check, CheckResult, Finding and AuditReport as in the class model (graph/models.py). In the RDF graph the project is sched:project_main, each activity sched:activity_<id> and each relationship sched:relationship_<n>; the vocabulary is described in RDFS in graph/schedule.ttl. Incomplete tasks are also typed sched:IncompleteActivity and, with a positive duration, sched:PositiveDurationActivity. One SHACL node shape per check, in shapes/dcma_1_5.ttl (checks 1-5) and shapes/float_date_resource_shapes.ttl (checks 6-11 and 14), selects its activities or links with a SPARQL target; each sched:CheckN node carries the check's threshold, comparison and counting rule, so a threshold is changed in the rules file, not in code. Findings and results are not written to the graph.
```

**`model_Interface`**
```text
Component diagram: the CLI (cli/) calls the Reader (reader/, openpyxl and re), which returns a Project or stops with every missing sheet, missing column and unreadable cell. The audit entry point (graph/audit.py) checks the rules files, has the Mapper (graph/models.py, RDFLib) build the RDF graph, has the Validator (graph/validator.py, pySHACL) check it against the shapes, and has Metrics compute the ratios and the baseline execution index with SPARQL (graph/ratios.py for checks 1-5, graph/metrics.py for checks 6-11 and 14). The ReportWriter (report/, openpyxl) writes the Excel report; for a folder the CLI also writes one summary table. The file contracts are the three-sheet input template (Project, Activities, Relationships) and the three-sheet report (Summary, Findings, Method).
```

**`model_Interaction`**
```text
Sequence diagram: the planning engineer runs python -m cli with a file or folder path, optionally with --shapes for the firm's own copy of the rules and --workers for the number of folder threads; for each workbook the tool calls read_programme, audit_programme and write_report and prints the report path, or prints the missing columns and unreadable cells and stops without a report; the project manager opens the report and reads the Summary sheet.
```

**`sequence`**
```text
The planning engineer calls the command-line tool with a path. The tool asks the Reader for the programme and receives a Project, or a TemplateError listing the missing sheets, missing columns and unreadable cells, in which case it stops. It passes the Project to audit_programme, which checks the rules files, has the Mapper build the RDF graph, has the Validator (pySHACL) return the findings and has Metrics run the SPARQL queries for one result per check, and returns an AuditReport. The tool passes the AuditReport to the ReportWriter, which writes the Excel file and returns its path, and the tool prints the path for the engineer.
```

Bileşen diyagramı (final proposal için, bölüm 1'deki bağımlılık yönüyle aynı):

```mermaid
flowchart LR
    PE([Planning engineer]) -->|path| CLI["cli<br/>argparse, pathlib, threads"]
    CLI -->|read_programme| R["reader<br/>openpyxl, re"]
    R -->|Project / TemplateError| CLI
    CLI -->|audit_programme| A["graph.audit"]
    A --> M["Mapper<br/>graph.models, RDFLib"]
    A --> V["Validator<br/>graph.validator, pySHACL"]
    A --> Q["Metrics<br/>graph.ratios, graph.metrics, SPARQL"]
    S[("shapes/*.ttl<br/>rules files")] --> V
    S --> Q
    A -->|AuditReport| CLI
    CLI -->|write_report| W["ReportWriter<br/>report, openpyxl"]
    W --> X[("Excel report<br/>Summary, Findings, Method")]
    T[("Excel template<br/>Project, Activities, Relationships")] --> R
```

Sınıf diyagramı bölüm 4'tedir; sıra diyagramı bölüm 2'dedir.
