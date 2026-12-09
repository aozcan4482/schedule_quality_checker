# Üye dosyası — Arda Çiftçi (`ardac`)

Kural seti sürüm 1.3 · 2026-12-09

Bu dosyanın tek amacı: **Arda Çiftçi'nin** rolünü, kapsamını, kurulumunu ve görevlerini tanımlamak.
Yalnızca Arda Çiftçi ile çalışan araç bu dosyayı uygular. (Arda Özcan'ın dosyası `arda.md`'dir.)

## 1. Roller

| | |
| --- | --- |
| İdari rol | Repository and release manager: branch'ler, merge'ler, etiketler, sürümler, ortak yapılandırma |
| Geliştirme rolleri | Knowledge engineer, Back-end developer |
| Lider olduğu process'ler | P08 Integration, P10 Transition, P13 Maintenance |
| Sahip olduğu modül | **Float, date and resource shapes, kontrol 6–11 ve BEI** (`shapes/float_date_resource_shapes.ttl`, `graph/metrics.py`, `graph/validator.py`; E2, story S4, S5) |
| İkincisi olduğu modül | Synthetic programmes and tests (Mehmet) — Mehmet'in PR'larını inceler |
| Planlanan iş payı | %14 |
| Sorumlu olduğu ara teslim | 9 Aralık 20:00 (K-011): test raporlu, etiketli `v1.0.0` sürümü |

## 2. Kapsam

**Senin yolların:** `shapes/float_date_resource_shapes.ttl`, `graph/metrics.py`, `graph/validator.py`,
`graph/GUIDE_TR_EN.md`, `tests/test_s4.py`, `tests/test_s5.py`, `tests/test_integration_compat.py`,
`README.md`, `pyproject.toml`, `.gitignore`, `.gitattributes`, `.github/`, `docs/analysis/ardac-*.md`,
`docs/worklog/ardac.md`.

**Dokunmayacakların:** diğer bütün yollar. `graph/vocabulary.py` ve `graph/models.py`'yi sen yazdın, ama
proposal'a göre sahibi Eylem'dir: bundan sonra yalnızca review edersin; değişiklik gerekiyorsa `04` bölüm 8'deki
talep notuyla Eylem'den istersin. `graph/ratios.py`, `graph/audit.py` ve `shapes/dcma_1_5.ttl` Burak'ındır.

**Mevcut durum.** Kontrol 6–11 ve BEI `main`'de ve testli (PR #2; review düzeltmeleri `dacc5c6`). Eksikler:
README, bağımlılık dosyası, `.gitignore`, CI, PR şablonu, performans hedefi (D5), sürüm etiketleri.
`ardac` branch'i PR #2 ile `main`'e girdi; silinmelidir.

**Değişmeyecekler:** `load_shapes_graph`, `load_check_definitions`, `validate_programme_graph`,
`evaluate_checks_6_to_11_and_bei` imzaları; `PASS`/`FAIL`/`NOT_APPLICABLE` değerleri; `sched:Check6`…`Check14`
düğümlerinin alanları; shape adları (`Check6_HighFloatShape`, `Check8_HighDurationShape` — `graph/audit.py` onları adıyla okur).

## 3. Ek kurulum

`06_KURULUM.md` tamamlandıktan sonra:

1. Kontrol: `python -m pytest -q tests/test_s4.py tests/test_s5.py` → yeşil.
2. GitHub'da repo yöneticisi hakların yoksa (Settings sekmesi görünmüyorsa) branch korumasını Arda Özcan yapar;
   sen ayarları ona yazılı verirsin.
3. Etiket atmak için GitHub Desktop'ta: History → commit'e sağ tık → **Create Tag…** → ad → **Push origin**;
   sürüm notu GitHub'da Releases → **Draft a new release**.

## 4. Görevler

### 4.1 Önce: proposal'da yapılmış görünen işler

| No | Görev | Çıktı ve kabul ölçütü | Eski kayıt | Bitiş |
| --- | --- | --- | --- | --- |
| ACI-R1 | Kurulum adımlarıyla README | `README.md` (Türkçe ya da İngilizce, tek dil): proje bir paragrafta, modüller ve sahipleri, kurulum (`06`'ya bağlantı), `python -m pytest -q`, aracı çalıştırma, kapsam dışı maddeler, gerçek programların repoya girmediği notu, `AGENTS.md`'ye bağlantı | #12 | 30 Kas |

Proposal kaydı #11 (kontrol 6–11 ve BEI özeti) `graph/GUIDE_TR_EN.md` bölüm 4 ile kanıtlıdır; yeniden yapılmaz.
ACI-R1 de branch → PR → `main` yolundan geçer (`Task: ACI-R1 (done)`); Work log'a iki kayıt girilir
(`04_GIT_AKISI.md` bölüm 9.1): kanıtlı bir **Work** kaydı ve "Corrects entry no. 12" olan bir **Correction** kaydı.

### 4.2 Modül ve repo görevleri

| No | Görev | Kabul ölçütü | Bağımlılık | Bitiş |
| --- | --- | --- | --- | --- |
| ACI-0 | `pyproject.toml` (`02` bölüm 1), `.gitignore` (`02` bölüm 2'deki liste), `pytest` ayarı (`slow` işareti) | Temiz bir sanal ortamda `pip install -e ".[dev]"` ve `python -m pytest -q` yeşil; GitHub Desktop'ta `.venv/` ve `__pycache__/` görünmüyor; bir `.xlsx` dosyası Changes listesine düşmüyor | — | 30 Kas |
| ACI-1 | CI ve PR şablonu: `.github/workflows/ci.yml` (Python 3.12, her push ve PR'da `pip install -e ".[dev]"` + `python -m pytest -q`), `.github/pull_request_template.md` (`04` bölüm 6'daki bölümler ve Definition of Done kutuları), `main` için branch koruması (Arda Özcan'la) | PR'larda yeşil tik görünüyor; kırmızı CI'lı PR merge edilemiyor | ACI-0 | 2 Ara |
| ACI-2 | Entegrasyon (P08): Faz 2'nin sırası (`05` Faz 2); sahtelerin silinmesini takip | `05` Faz 2 çıkış kapısı; `grep -rn "SQC-STUB" .` yalnızca `tests/` altında sonuç verir ya da hiç vermez | herkesin Faz 1 çıktısı | 8 Ara |
| ACI-3 | Performans (D5): 1.000 aktivite < 30 sn | 28 Kasım ölçümü: 1.000 aktivitede `audit_programme` ~80 sn; bunun ~71 sn'si `float_date_resource_shapes.ttl` doğrulaması. Şüpheli: `sh:targetClass sched:Activity` + `sh:sparql` kısıtları (kontrol 9 ve 11'in shape'leri, her aktivite için ayrı SPARQL çalışıyor) ve `validate(..., inference="rdfs")`. Bulgular **aynı kalarak** (`test_review_6_11.py`, `test_uctan_uca.py`, `test_s4.py` yeşil) Mehmet'in `tests/test_performance.py`'si < 30 sn | MMS-4 (ölçüm için; beklemeden başlanabilir) | 8 Ara |
| ACI-4 | Sürümler: `v0.9.0` (entegrasyon) ve `v1.0.0` (final; test raporu linki ve örnek rapor `.xlsx` sürüm eki olarak, repoya değil) | Etiketler GitHub'da; Releases sayfasında sürüm notu | ACI-2; MMS-6 | 8 Ara, 9 Ara 20:00 |
| ACI-5 | Bakım (P13): `GUIDE_TR_EN.md`'yi güncel ekip ve dosya sahipliğiyle eşitle | Kılavuzdaki tablo `02` bölüm 2 ile çelişmiyor | — | 9 Ara 12:00 |

**Tasarım notları (aracın uyacağı):**

- Performans değişikliğinde önce ölç, sonra değiştir: değişiklikten önce ve sonra aynı programın bulgu listesi
  birebir aynı olmalı (bir test bunu karşılaştırır). Eşikler ve sayım kuralları değişmez (K-002, K-003).
- Çözüm mapper'da yeni bir ek tür gerektiriyorsa (ör. tarih kontrolü için önceden işaretlenmiş aktiviteler) bu
  Eylem'in dosyasıdır: sözleşme prosedürü (`02` bölüm 10).
- `README.md`, `pyproject.toml`, `.github/` K-004'teki yönetim yollarıdır; buralara ürün kodu konmaz.
- Merge yöntemi her zaman **Create a merge commit**; squash yok.

## 5. Başkalarına sağladıkların

| Kime | Ne | Ne zaman |
| --- | --- | --- |
| Herkes | `pyproject.toml`, `.gitignore`, README | 30 Kas |
| Herkes | CI ve PR şablonu | 2 Ara |
| Herkes | Merge'ler (24 saat içinde) | sürekli |
| Arda Özcan | `v1.0.0` (final proposal için) | 9 Ara 20:00 |

## 6. Başkalarından beklediklerin

| Kimden | Ne | Hazır değilse |
| --- | --- | --- |
| Mehmet | `tests/test_performance.py`, `generate_programme` | Ölçümü 1.000 aktiviteli elle kurulan bir `Project` ile yap |
| Burak | Kontrol 1–5 testlerinin ortak değişiklikte yeşil kalması (BRK-4) | — |
| Herkes | Faz 1 çıktıları | Faz 2'de geciken parçayı ekip grubuna yaz |

## 7. İdari görevler

- **Repository and release manager:** PR'ları en az bir onay ve yeşil test/CI ile merge et (24 saat içinde);
  merge'den sonra uzak branch'i sil; açık branch sayısını ve adlarını haftalık kontrol et (`04` bölüm 1).
  Kendi PR'larını Arda Özcan merge eder.
- **O4 bekçisi:** her cuma K-004'teki sorguyu çalıştır; boş değilse hangi commit olduğunu ekip grubuna yaz.
- **Reviewer:** Mehmet'in PR'larında ikinci reviewer'sın.

## 8. Work log için tipik process'ler

P07 (shape'ler ve metrikler), P08 (entegrasyon), P10 (sürüm), P13 (bakım). En az iki farklı process'te kayıt gir.
