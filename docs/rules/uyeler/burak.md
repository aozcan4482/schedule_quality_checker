# Üye dosyası — Burak Sami Şirin (`burak`)

Kural seti sürüm 1.2 · 2026-12-06

Bu dosyanın tek amacı: **Burak'ın** rolünü, kapsamını, kurulumunu ve görevlerini tanımlamak.
Yalnızca Burak ile çalışan araç bu dosyayı uygular.

## 1. Roller

| | |
| --- | --- |
| İdari rol | Process facilitator: haftalık toplantıyı yürütür, engelleri görünür kılar |
| Geliştirme rolü | Knowledge engineer |
| Lider olduğu process | P06 System analysis |
| Sahip olduğu modül | **Logic and constraint shapes, kontrol 1–5** (`shapes/dcma_1_5.ttl`, `shapes/queries/`, `graph/ratios.py`) ve 12 kontrolün tek giriş noktası (`graph/audit.py`); E2, story S3, S5'in 1–5 kısmı |
| İkincisi olduğu modüller | Programme vocabulary and RDF mapping (Eylem); kontrol 6–11 ve BEI (Arda Çiftçi) |
| Planlanan iş payı | %14 |
| Sorumlu olduğu ara teslim | 27 Kasım: on iki kontrol için shape'ler ve sorgular — **teslim edildi** (PR #2, 26 Kas) |

## 2. Kapsam

**Senin yolların:** `shapes/dcma_1_5.ttl`, `shapes/queries/`, `graph/ratios.py`, `graph/audit.py`,
`tests/test_dcma_1_5.py`, `tests/test_ratios.py`, `tests/test_audit.py`, `tests/test_uctan_uca.py`,
`tests/test_review_6_11.py`, `tests/test_s3.py`, `tests/data/ornek_program.ttl`, `docs/minutes/`,
`docs/analysis/burak-*.md`, `docs/worklog/burak.md`.

**Dokunmayacakların:** diğer bütün yollar; `shapes/float_date_resource_shapes.ttl`, `graph/metrics.py`,
`graph/validator.py` Arda Çiftçi'nin, `graph/vocabulary.py` ve `graph/models.py` Eylem'indir.

**Mevcut durum.** Kontrol 1–5 shape'leri, oran sorguları ve `graph/audit.py` `main`'de ve testli
(88 passed). `burak` branch'inde S3 kabul testi (`tests/test_s3.py`, `41cc50e`) PR'sız duruyor.

**Değişmeyecekler** (başka modüllerin dayandığı sözleşmeler, `02` bölüm 5.2 ve 7): `audit_programme` ve
`run_all_checks` imzaları, `SHAPES_FILES`, `INDEX_CHECKS`, `check_results`'ın her zaman on iki anahtarı,
`sched:CheckN` düğümlerinin alanları, kontrol 5'in iki yerdeki aynı kısıt listesi.

## 3. Ek kurulum

`06_KURULUM.md` tamamlandıktan sonra:

1. Kontrol: `python -m graph.audit tests/data/ornek_program.ttl` → on iki kontrolün tablosu ve bulgu listesi.
2. İsteğe bağlı komut satırı denemeleri: `pyshacl -a -s shapes/dcma_1_5.ttl tests/data/ornek_program.ttl`
   (`-a` olmadan SPARQL hedefleri boş kalır).

## 4. Görevler

### 4.1 Proposal'da yapılmış görünen işler

Proposal kayıtların #9 (DCMA 1–5 özeti) ve #10 (ilk SHACL shape'i) çıktıları `main`'dedir:
`shapes/dcma_1_5.ttl`'deki sayım kuralları ve shape'ler (`c00c85f`, PR #2). Yeniden yapılacak iş yok,
Correction kaydı gerekmez.

### 4.2 Modül görevleri

| No | Görev | Kabul ölçütü | Bağımlılık | Bitiş |
| --- | --- | --- | --- | --- |
| BRK-1 | S3 kabul testini `main`'e al: `burak` branch'inden son kez PR, merge'den sonra `burak`'ı sil | PR `main`'de; `tests/test_s3.py` yeşil (92 passed); `burak` branch'i uzakta ve yerelde yok | — | 30 Kas |
| BRK-2 | S5'in kontrol 1–5 tarafı | `tests/test_s5_checks_1_5.py`: kural dosyasının geçici bir kopyasında kontrol 1 ya da 3'ün `sched:thresholdPercent`'i değişince aynı programın sonucu Pass'ten Fail'e (ya da tersine) döner; kodda değişiklik yok | — | 2 Ara |
| BRK-3 | `audit_programme`'ın hata davranışı | Olmayan kural dosyası, on iki kontrolden birinin düğümü eksik kopya → açık bir hata mesajı (sessiz eksik sonuç yok); `--shapes` için CLI'nin dayanacağı davranış test edilmiş (`tests/test_audit.py`) | — | 4 Ara |
| BRK-4 | Kontrol 1–5 için performans ve yönetim desteği | 1.000 aktivitede `dcma_1_5.ttl` doğrulaması bugün ~3 sn: korunur. Arda Çiftçi ACI-3'te ortak bir değişiklik (ör. `inference="rdfs"`'in kaldırılması) önerirse kendi shape'lerinin testleri yeşil | ACI-3 | 8 Ara |
| BRK-5 | Uçtan uca testi Excel girişiyle genişlet | `tests/test_uctan_uca.py`'ye üreteçle yazılmış bir şablondan başlayan bir senaryo (reader → audit), her kontrol kendi tohumlanmış hatasını buluyor | AYS-2, MMS-2 | 8 Ara |

**Tasarım notları (aracın uyacağı):**

- Eşikler yalnızca `dcma_1_5.ttl`'dedir (K-003); testlerde eşiği değiştirmek için dosyanın `tmp_path`'e kopyası kullanılır.
- `graph/audit.py` dışarıya tek arayüzdür (K-008); `ratios.py` ve `metrics.py`'yi birleştirme.
- Shape ile oran sorgusu aynı aktivite kümesini saymalı (K-002); birini değiştiren ikisini de aynı PR'da değiştirir.

## 5. Başkalarına sağladıkların

| Kime | Ne | Ne zaman |
| --- | --- | --- |
| Arda Özcan, Esra | `graph.audit.audit_programme`, `SHAPES_FILES`, `INDEX_CHECKS` (hazır) | — |
| Esra | Yanlış kural dosyasında açık hata (BRK-3) | 4 Ara |
| Herkes | Haftalık toplantı notu | her pazartesi |

## 6. Başkalarından beklediklerin

| Kimden | Ne | Hazır değilse |
| --- | --- | --- |
| Eylem | `graph.models` (hazır) | — |
| Aysu | `reader.read_programme` | BRK-5 bekler |
| Mehmet | `tests.synthetic.write_template` | BRK-5 bekler |

## 7. İdari görevler

- **Process facilitator:** her pazartesi haftalık toplantı: geçen haftanın faz kapısı, engeller, bu haftanın
  görevleri. Not `docs/minutes/YYYY-MM-DD.md` (kim katıldı, kararlar, kimin neyi bitireceği). Kararlar kural
  setini ilgilendiriyorsa Arda Özcan'a ilet.
- **Reviewer:** Eylem'in ve Arda Çiftçi'nin PR'larında ikinci reviewer'sın.

## 8. Work log için tipik process'ler

P06 (DCMA analizi), P05 (shape tasarımı), P07 (sorgular ve kod), P09 (testler). En az iki farklı process'te kayıt gir.
