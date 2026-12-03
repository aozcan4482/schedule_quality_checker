# Schedule Quality Checker — Modül & Kural Kılavuzu (TR / EN)

---

## TÜRKÇE KILAVUZ

### 1. Projenin Amacı ve Güncel Ekip / Dosya Sahipliği
Bu proje, inşaat projelerinde yüklenicilerin teslim ettiği iş programlarını (Excel şablonu üzerinden) **DCMA 14-Point Schedule Assessment** standartlarına göre otomatik denetleyen bir Python aracıdır. Excel verisi önce bir **RDF Bilgi Çizgesine (Knowledge Graph)** dönüştürülür, ardından **SHACL** kuralları ile hatalı satırlar yakalanır ve **SPARQL** sorguları ile her kontrolün oranı / geçti-kaldı durumu hesaplanır.

#### Ekip ve Dosya Sahipliği (`docs/rules/02_MIMARI_SOZLESMELER.md` bölüm 2)
| Alan / Modül | Yollar | Sahip | İkinci (Reviewer) | Görevi |
| :--- | :--- | :--- | :--- | :--- |
| **Template Reader** | `reader/`, `tests/test_reader_*.py`, `tests/test_s1_*.py`, `tests/test_s2_*.py`, `docs/guide/` | Aysu Akdüzen (`aysu`) | Esra Kaya (`esra`) | 3 sayfalı Excel şablonunu okuma, sütun kontrolü, regex ile temizleme, boş şablon üretici |
| **RDF Vocabulary & Mapping** | `graph/__init__.py`, `graph/vocabulary.py`, `graph/models.py`, `graph/schedule.ttl`, `graph/ARCHITECTURE.md`, `tests/test_mapping.py`, `tests/test_vocabulary.py` | Eylem Sarıbal (`eylem`) | Burak Sami Şirin (`burak`) | Program sözlüğü, veri sınıfları ve Excel'den RDF'e eşleme (`programme_to_graph`) |
| **DCMA Checks 1–5 & Giriş Noktası** | `shapes/dcma_1_5.ttl`, `shapes/queries/`, `graph/ratios.py`, `graph/audit.py`, `tests/test_dcma_1_5.py`, `tests/test_ratios.py`, `tests/test_audit.py`, `tests/test_uctan_uca.py`, `tests/test_review_6_11.py`, `tests/test_s3.py` | Burak Sami Şirin (`burak`) | Eylem Sarıbal (`eylem`) | Logic, Leads, Lags, Relationship Types, Hard Constraints kuralları ve 12 kontrol için tek giriş noktası (`audit_programme`) |
| **DCMA Checks 6–11 & BEI (14)** | `shapes/float_date_resource_shapes.ttl`, `graph/metrics.py`, `graph/validator.py`, `graph/GUIDE_TR_EN.md`, `tests/test_s4.py`, `tests/test_s5.py`, `tests/test_integration_compat.py` | **Arda Çiftçi (`ardac`)** | Burak Sami Şirin (`burak`) | High/Negative Float, High Duration, Invalid Dates, Resources, Missed Activities, BEI ve `pySHACL` doğrulayıcı |
| **Repo, CI & Sürümler** | `README.md`, `pyproject.toml`, `.gitignore`, `.gitattributes`, `.github/` | **Arda Çiftçi (`ardac`)** | Arda Özcan (`arda`) | Bağımlılıklar, GitHub Actions CI, PR şablonu, merge ve sürüm etiketleri (`v0.9.0`, `v1.0.0`) |
| **Excel Audit Report** | `report/`, `tests/test_report_*.py`, `tests/test_s6_*.py`, `proposal/`, `AGENTS.md`, `docs/rules/` | Arda Özcan (`arda`) | Aysu Akdüzen (`aysu`) | Summary, Findings ve Method sayfalı Excel raporunu üretme, müşteri doğrulaması |
| **CLI & Folder Mode** | `cli/`, `tests/test_cli.py`, `tests/test_s7_*.py` | Esra Kaya (`esra`) | Arda Özcan (`arda`) | Tek dosya veya klasörü paralel (`ThreadPoolExecutor`) tarama ve klasör özet tablosu |
| **Synthetic Programmes & Tests** | `tests/synthetic/`, `tests/TEST_PLAN.md`, `tests/test_generator.py`, `tests/test_write_template.py`, `tests/test_measure.py`, `tests/test_scenarios.py`, `tests/test_performance.py`, `docs/reports/` | Mehmet Mert Seyhan (`mehmet`) | **Arda Çiftçi (`ardac`)** | Hata tohumlanmış sentetik program üreteci, O1 ölçümü, performans ve senaryo testleri |

---

### 2. Arda Çiftçi'nin Modül Dosyaları (Kontrol 6–11 ve BEI)

| Dosya | Görevi | İçindeki Ana Yapılar |
| :--- | :--- | :--- |
| `shapes/float_date_resource_shapes.ttl` | Check 6–11 SHACL kuralları ve Check 6–11, 14 eşik tanımları | `sched:Check6`..`Check11`, `sched:Check14`, `sh:SPARQLTarget` seçicileri, 6 adet `NodeShape` |
| `graph/metrics.py` | Check 6–11 oranları ve Check 14 (BEI) SPARQL hesaplamaları | `PASS`/`FAIL`/`NOT_APPLICABLE`, `calculate_check_6_high_float()` … `calculate_check_14_bei()`, `evaluate_checks_6_to_11_and_bei()` |
| `graph/validator.py` | `pySHACL` doğrulayıcı ve dinamik eşik okuyucu (Story S5) | `load_shapes_graph()`, `load_check_definitions()`, `load_ratio_thresholds()`, `get_shape_threshold()`, `validate_programme_graph()`, `run_float_date_resource_audit()` |
| `tests/test_s4.py` | Story S4 (Check 5 + Check 6 dahil), sınır değeri (44/45 gün), devam eden işler, LOE/Summary dışlaması ve boş baseline testleri | Regresyon ve kabul testleri |
| `tests/test_s5.py` | Story S5 (`.ttl` üzerinden gün ve yüzde eşiği değiştirme) testleri | `44 -> 30` gün ve `5.0 -> 50.0` yüzde eşiği testleri |
| `tests/test_integration_compat.py` | Check 1–5 ve ortak sözlükle uyumluluk testleri | URI tabanlı bağlantılar, proje seviyesi `dataDate`, SHACL–SPARQL tutarlılığı |

*(Not: `graph/vocabulary.py` ve `graph/models.py` başlangıçta birlikte kuruldu; güncel sahiplik tablosuna göre sahipliği **Eylem Sarıbal (`eylem`)** üzerindedir.)*

---

### 3. Ortak Mimari ve Birleşik Giriş Noktası (`graph/audit.py`)
12 kontrol tek bir boru hattında birleşmiştir:
`cli` → `reader.read_programme` → `graph.audit.audit_programme` → `report.write_report`

1. **Ortak Namespace ve URI Biçimi:** `sched: <http://example.org/schedule#>`, `sched:project_main`, `sched:activity_<id>`, `sched:relationship_<n>`.
2. **Sayım Kuralları (K-002):**
   * **Check 1, 5, 6, 7, 8, 10:** Türü `Task` ve durumu `Complete`/`Completed` olmayan aktiviteler (`Milestone`, `LOE`, `Summary` hariç).
   * **Check 9:** Başlamamış işlerin (`actualStart` yok) tahmini `start < dataDate`, tamamlanmamış işlerin tahmini `finish < dataDate`, tüm işlerin `actualStart/actualFinish > dataDate` durumları.
   * **Check 11 ve Check 14 (BEI):** `LOE` ve `Summary` dışlanır; `Task` ve `Milestone` sayılır.
3. **Eşikler Yalnızca Kural Dosyalarında (K-003):** Tüm yüzde eşikleri `sched:CheckN` düğümlerinde, Check 6 ve Check 8'in 44 iş günü sınırı `sh:maxInclusive` içinde tutulur.
4. **Gelişmiş SHACL Modu (`advanced=True`):** `graph/validator.py` birden fazla `.ttl` dosyasını (`shapes/dcma_1_5.ttl` + `shapes/float_date_resource_shapes.ttl`) tek geçişte doğrular.

---

### 4. Kontrollerin Özeti (Check 6–11 ve Check 14 BEI)
| No | Kontrol Adı | Kural (Hata Koşulu) | Oran / Formül | Geçme Eşiği |
| :--- | :--- | :--- | :--- | :--- |
| **6** | **High Float** | Tamamlanmamış `Task` işinde `totalFloat > 44` iş günü | `hatalı task / tamamlanmamış task * 100` | `<= %5.0` |
| **7** | **Negative Float** | Tamamlanmamış `Task` işinde `totalFloat < 0` iş günü | `hatalı task / tamamlanmamış task * 100` | `<= %0.0` (0 hata) |
| **8** | **High Duration** | Tamamlanmamış `Task` işinde `duration > 44` iş günü | `hatalı task / tamamlanmamış task * 100` | `<= %5.0` |
| **9** | **Invalid Dates** | Başlamamış işin `start < dataDate`, tamamlanmamış işin `finish < dataDate` veya herhangi bir işin `actualStart/actualFinish > dataDate` | `hatalı aktivite / tüm aktiviteler * 100` | `<= %0.0` (0 hata) |
| **10** | **Resources** | Süresi `> 0` olan tamamlanmamış `Task` işinde `resource` boş | `kaynaksız task / süresi > 0 tamamlanmamış task * 100` | `<= %0.0` (0 hata) |
| **11** | **Missed Activities** | `LOE`/`Summary` hariç `baselineFinish <= dataDate` olup tamamlanmamış veya `baselineFinish` sonrası bitmiş iş | `geciken / (baselineFinish <= dataDate) * 100` | `<= %5.0` *(Payda 0 veya baseline yoksa Not Applicable)* |
| **14** | **BEI** | `LOE`/`Summary` hariç tamamlanan işlerin `baselineFinish <= dataDate` işlere oranı | `tamamlanan / (baselineFinish <= dataDate)` | `>= 0.95` *(Payda 0 veya baseline yoksa Not Applicable)* |

### 5. Yerel Test Komutu
```bash
python -m pytest -q
```

---

## ENGLISH GUIDE

### 1. Project Overview & Current Team / File Ownership
The **Schedule Quality Checker (SQC)** audits construction programmes exported from Primavera P6 or MS Project into a three-sheet Excel template (`Project`, `Activities`, `Relationships`). It maps schedule rows into an **RDF Knowledge Graph**, detects rule violations using **SHACL** shapes (`pySHACL`), and calculates pass/fail ratios and the Baseline Execution Index (BEI) using **SPARQL** queries.

#### Team & File Ownership Matrix (`docs/rules/02_MIMARI_SOZLESMELER.md` section 2)
| Module / Area | Paths | Owner | Second (Reviewer) | Responsibility |
| :--- | :--- | :--- | :--- | :--- |
| **Template Reader** | `reader/`, `tests/test_reader_*.py`, `tests/test_s1_*.py`, `tests/test_s2_*.py`, `docs/guide/` | Aysu Akdüzen (`aysu`) | Esra Kaya (`esra`) | Read 3-sheet Excel template via `openpyxl`, validate headers, clean values via regex, empty template generator |
| **Vocabulary & RDF Mapping** | `graph/__init__.py`, `graph/vocabulary.py`, `graph/models.py`, `graph/schedule.ttl`, `graph/ARCHITECTURE.md`, `tests/test_mapping.py`, `tests/test_vocabulary.py` | Eylem Sarıbal (`eylem`) | Burak Sami Şirin (`burak`) | Schedule RDFS vocabulary, domain dataclasses, and `programme_to_graph()` |
| **DCMA Checks 1–5 & Entry Point** | `shapes/dcma_1_5.ttl`, `shapes/queries/`, `graph/ratios.py`, `graph/audit.py`, `tests/test_dcma_1_5.py`, `tests/test_ratios.py`, `tests/test_audit.py`, `tests/test_uctan_uca.py`, `tests/test_review_6_11.py`, `tests/test_s3.py` | Burak Sami Şirin (`burak`) | Eylem Sarıbal (`eylem`) | Logic, Leads, Lags, Relationship Types, Hard Constraints and unified 12-check entry point (`audit_programme`) |
| **DCMA Checks 6–11 & BEI (14)** | `shapes/float_date_resource_shapes.ttl`, `graph/metrics.py`, `graph/validator.py`, `graph/GUIDE_TR_EN.md`, `tests/test_s4.py`, `tests/test_s5.py`, `tests/test_integration_compat.py` | **Arda Çiftçi (`ardac`)** | Burak Sami Şirin (`burak`) | High/Negative Float, High Duration, Invalid Dates, Resources, Missed Activities, BEI and `pySHACL` validator |
| **Repo, CI & Releases** | `README.md`, `pyproject.toml`, `.gitignore`, `.gitattributes`, `.github/` | **Arda Çiftçi (`ardac`)** | Arda Özcan (`arda`) | Packaging, GitHub Actions CI, PR template, merges, and tagged releases (`v0.9.0`, `v1.0.0`) |
| **Excel Audit Report** | `report/`, `tests/test_report_*.py`, `tests/test_s6_*.py`, `proposal/`, `AGENTS.md`, `docs/rules/` | Arda Özcan (`arda`) | Aysu Akdüzen (`aysu`) | Generate 3-sheet Excel report (`Summary`, `Findings`, `Method`), client validation |
| **CLI & Folder Mode** | `cli/`, `tests/test_cli.py`, `tests/test_s7_*.py` | Esra Kaya (`esra`) | Arda Özcan (`arda`) | Single-file and parallel folder CLI (`pathlib` + `ThreadPoolExecutor`) and folder summary |
| **Synthetic Programmes & Tests** | `tests/synthetic/`, `tests/TEST_PLAN.md`, `tests/test_generator.py`, `tests/test_write_template.py`, `tests/test_measure.py`, `tests/test_scenarios.py`, `tests/test_performance.py`, `docs/reports/` | Mehmet Mert Seyhan (`mehmet`) | **Arda Çiftçi (`ardac`)** | Seeded-defect synthetic generator, O1 measurement, scenarios and D5 performance test |

---

### 2. Arda Çiftçi's Module Files (Checks 6–11 & BEI)
* **`shapes/float_date_resource_shapes.ttl`**: `sched:Check` metadata nodes (`Check6`–`Check11`, `Check14`), `sh:SPARQLTarget` selectors, and 6 SHACL node shapes.
* **`graph/metrics.py`**: `PASS`/`FAIL`/`NOT_APPLICABLE` constants, independent SPARQL calculation functions (`calculate_check_6_high_float` through `calculate_check_14_bei`), and `evaluate_checks_6_to_11_and_bei()`.
* **`graph/validator.py`**: Unified `pySHACL` runner (`advanced=True`) and dynamic threshold reader supporting single or multiple `.ttl` files.
* **`tests/test_s4.py`, `tests/test_s5.py`, `tests/test_integration_compat.py`**: Automated tests for Stories S4 (including Check 5 + Check 6) and S5, boundary values (44 vs 45 days), in-progress start dates, LOE/Summary exclusions, absent baselines, and cross-module compatibility.

*(Note: `graph/vocabulary.py` and `graph/models.py` are now maintained by **Eylem Sarıbal (`eylem`)** per the team ownership table.)*

---

### 3. DCMA Checks Covered (6–11 & 14 BEI, Decision K-002)
| Check | Metric | Violation Condition | Threshold |
| :--- | :--- | :--- | :--- |
| **6** | **High Float** | Incomplete `Task` with `totalFloat > 44` working days | `<= 5.0%` |
| **7** | **Negative Float** | Incomplete `Task` with `totalFloat < 0` working days | `<= 0.0%` (0 tasks) |
| **8** | **High Duration** | Incomplete `Task` with `duration > 44` working days | `<= 5.0%` |
| **9** | **Invalid Dates** | Unstarted activity (`no actualStart`) with `start < dataDate`, incomplete activity with `finish < dataDate`, or any activity with `actualStart/actualFinish > dataDate` | `<= 0.0%` (0 activities) |
| **10** | **Resources** | Incomplete `Task` with `duration > 0` missing a `resource` | `<= 0.0%` (0 tasks) |
| **11** | **Missed Activities** | Non-LOE/non-Summary activity with `baselineFinish <= dataDate` that is incomplete or finished after `baselineFinish` | `<= 5.0%` *(Not Applicable if denominator is 0 or no baseline)* |
| **14** | **BEI** | Ratio of completed non-LOE/non-Summary activities to those planned to finish on or before `dataDate` | `>= 0.95` *(Not Applicable if denominator is 0 or no baseline)* |

### 4. Running the Verification Suite
```bash
python -m pytest -q
```
