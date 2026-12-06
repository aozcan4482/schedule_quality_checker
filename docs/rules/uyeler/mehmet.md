# Üye dosyası — Mehmet Mert Seyhan (`mehmet`)

Kural seti sürüm 1.2 · 2026-12-06

Bu dosyanın tek amacı: **Mehmet'in** rolünü, kapsamını, kurulumunu ve görevlerini tanımlamak.
Yalnızca Mehmet ile çalışan araç bu dosyayı uygular.

## 1. Roller

| | |
| --- | --- |
| İdari rol | Quality lead (Eylem'le birlikte): bütün PR'larda Quality Lead reviewer |
| Geliştirme rolü | Test engineer |
| Lider olduğu process'ler | P09 Verification, P14 Disposal |
| Sahip olduğu modül | **Synthetic programmes and tests** (`tests/synthetic/`; E2, O1; S1 ve S7'nin test verisi, proposal'ın dört senaryosu, D2, D5'in ölçümü) |
| İkincisi olduğu modül | — (Arda Çiftçi senin modülünün ikincisidir) |
| Planlanan iş payı | %14 |
| Sorumlu olduğu ara teslim | 9 Aralık 20:00 (K-011): test raporu (Arda Çiftçi'nin sürümüyle) |

## 2. Kapsam

**Senin yolların:** `tests/synthetic/`, `tests/conftest.py`, `tests/__init__.py`, `tests/TEST_PLAN.md`,
`tests/test_generator.py`, `tests/test_scenarios.py`, `tests/test_performance.py`, `tests/data/` altındaki
yeni dosyalar, `docs/reports/`, `docs/analysis/mehmet-*.md`, `docs/worklog/mehmet.md`.

**Dokunmayacakların:** diğer bütün yollar; başka üyelerin test dosyaları da (`02` bölüm 2). Bir modülde hata
bulursan düzeltmezsin: başarısız bir test (gerekirse `xfail(strict=True)`) ve modül sahibine bir not yazarsın.

Üreteç, projenin "hatasız program" ve "hangi hata nerede" bilgisinin tek kaynağıdır: O1 (≥ %95) ve diğer
üyelerin kabul testleri ona dayanır. Bu yüzden üreteç deterministik olmalı (aynı seed → aynı program) ve her
tohumlanan hata için hangi kontrolün hangi `target_id` ile yakalaması gerektiği kesin olmalı.

## 3. Ek kurulum

`06_KURULUM.md` tamamlandıktan sonra ek kurulum yok. Yavaş testleri atlamak için:
`python -m pytest -q -m "not slow"`; hepsi için `python -m pytest -q`.

## 4. Görevler

### 4.1 Önce: proposal'da yapılmış görünen işler

| No | Görev | Çıktı ve kabul ölçütü | Eski kayıt | Bitiş |
| --- | --- | --- | --- | --- |
| MMS-R1 | Yedi story'nin her biri için test vakası | `tests/TEST_PLAN.md`: S1–S7 için test vakası, test verisi, dosya ve fonksiyon adı, sahibi, durumu (var / yok); proposal'ın dört senaryosu; D5 performans testi. Mevcut testler (`test_s3.py`, `test_s4.py`, `test_s5.py`, `test_uctan_uca.py`) eşleştirilmiş | #13 | 1 Ara |
| MMS-R2 | Sentetik program üretecinin taslağı ve tohumlanacak hatalar | `tests/synthetic/DESIGN.md`: hatasız programın kuruluşu (zincir bağlantılar, float ve süre sınırların altında, kaynaklı, tarihler data date'e uygun, baseline'lı); kontrol 1–11 ve 14 için her hatanın nasıl tohumlandığı ve beklenen `target_id`; hatalar birbirini etkilemiyor (bir hata yalnızca kendi kontrolünü bozar) | #14 | 2 Ara |

Bu görevler de branch → PR → `main` yolundan geçer (`Task: MMS-R1 (done)`). Work log'a her biri için iki kayıt
girilir (`04_GIT_AKISI.md` bölüm 9.1): kanıtlı bir **Work** kaydı ve eski kayıt numarasını gösteren bir **Correction** kaydı.

### 4.2 Modül görevleri

| No | Görev | Kabul ölçütü | Bağımlılık | Bitiş |
| --- | --- | --- | --- | --- |
| MMS-1 | `tests/synthetic/generator.py`: `generate_programme`, `SeededDefect` (`02` bölüm 5.7) | `tests/test_generator.py`: aynı seed → aynı program; `defects=None` ile 200 aktivite → `audit_programme` on iki kontrolün hepsi Pass ve bulgu yok; her kontrol için tek tohumlanmış hata → bulgular tam olarak `SeededDefect` listesi | MMS-R2 | 4 Ara |
| MMS-2 | `write_template`: programı şablon biçiminde `.xlsx`'e yazar; `drop_columns`, `header_style` | Yazılan dosya `reader.read_programme` ile okununca aynı `Project` (S1'in veri tarafı); `drop_columns=[("Relationships", "Predecessor")]` → `TemplateError` | AYS-1 (`COLUMNS`); AYS-2 (gidiş-dönüş testi) | 7 Ara |
| MMS-3 | Proposal'ın dört senaryosu: `tests/test_scenarios.py` | Nominal (200 aktivite, hepsi Pass, Findings boş), Rejection (predecessor sütunu yok, rapor yok), Boundary (`test_s4.py`'ye referans ya da 44/45 gün), Absent (baseline yok → 11 ve 14 Not Applicable). Rejection ve Nominal Excel'den başlıyor | MMS-2, ESR-2 | 8 Ara |
| MMS-4 | Performans testi `tests/test_performance.py` (`@pytest.mark.slow`) | 1.000 aktiviteli program, `audit_programme` süresi ölçülür ve < 30 sn beklenir; Arda Çiftçi'nin ACI-3'ü bitene kadar `xfail(strict=True)` | MMS-1 | 4 Ara |
| MMS-5 | O1 ölçümü: `python -m tests.synthetic.measure` | En az 20 seed × her kontrol için tohumlanan hataların Findings'te görünen oranı; sonuç ≥ %95 ya da eksik kalan kontroller adıyla | MMS-1 | 9 Ara 12:00 |
| MMS-6 | Test raporu (P09) | `docs/reports/test-report.md` (İngilizce): `python -m pytest -q` sonucu ve CI linki, her story'nin testi ve durumu, dört senaryo, O1 (MMS-5), O2 (Aysu), O3 (Arda Özcan), O4 (K-004 sorgusu), D5 süresi, doğrulama özeti, bilinen sınırlamalar. `v1.0.0` sürümünden bağlantılı | MMS-5, AYS-4, ARD-6 | 9 Ara 18:00 |
| MMS-7 | Disposal (P14): doğrulamada kullanılan anonimleştirilmiş programın silinmesi | Arda Özcan'la birlikte silindiği teyit edildi ve test raporunda bir cümleyle not edildi (dosya adı ve içerik olmadan) | ARD-6 | 9 Ara 18:00 |

**Tasarım notları (aracın uyacağı):**

- Üreteç `random.Random(seed)` kullanır; global rastgelelik yok.
- Aktivite adları ve proje adı açıkça sentetiktir (`Synthetic activity 0001`); gerçek bir projeye benzemez.
- Hatalar birbirinden bağımsızdır: kontrol 6 için tohumlanan aşırı float, kontrol 8'i ya da 1'i tetiklemez.
  Bunu her kontrol için tek-hatalı programla test et.
- `write_template` başlıkları `reader.template.COLUMNS`'tan alır; başlık metnini kendisi yazmaz. AYS-1 `main`'e
  girene kadar `tests/synthetic/_stubs.py` içinde `SQC-STUB(owner=aysu, contract=02#5.4)` ile.
- Excel dosyaları yalnızca `tmp_path` altında üretilir; `tests/data/`'ya `.xlsx` konmaz.

## 5. Başkalarına sağladıkların

| Kime | Ne | Ne zaman |
| --- | --- | --- |
| Aysu, Esra, Burak, Eylem | `generate_programme`, `write_template` | 4 Ara, 7 Ara |
| Arda Çiftçi | Performans testi | 4 Ara |
| Arda Özcan | O1 değeri ve test raporu (final proposal için) | 9 Ara 12:00, 9 Ara 18:00 |

## 6. Başkalarından beklediklerin

| Kimden | Ne | Hazır değilse |
| --- | --- | --- |
| Burak | `graph.audit.audit_programme` (hazır) | — |
| Aysu | `reader.template.COLUMNS`, `reader.read_programme` | `SQC-STUB` |
| Esra | `python -m cli` (senaryolar için) | Senaryolar `read_programme` + `audit_programme` ile, CLI testleri Esra'da |
| Arda Çiftçi | ACI-3 (performans düzeltmesi) | Performans testi `xfail(strict=True)` |

## 7. İdari görevler

- **Quality lead:** her PR'da Quality Lead reviewer'sın (kendi PR'larında Eylem). Bakacakların: Definition of Done
  kutuları gerçekten doğru mu, story testi var mı ve adında story geçiyor mu, testler sentetik veriyle mi, kodda
  eşik ya da kendi hesabı var mı.
- Her cuma `python -m pytest -q` sonucunu ve test sayısını ekip grubuna yaz; sayı düştüyse nedenini sor.

## 8. Work log için tipik process'ler

P09 (testler, ölçüm, rapor), P06 (hata kataloğu analizi), P07 (üreteç kodu), P14 (disposal). En az iki farklı process'te kayıt gir.
