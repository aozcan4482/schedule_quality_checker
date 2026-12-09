# 05 — Pipeline: oturum akışı, fazlar, takvim

Kural seti sürüm 1.3 · 2026-12-09

Bu dosyanın tek amacı: **işin hangi sırayla yapılacağını** tanımlamak. İki düzeyi vardır: her çalışma
oturumunda izlenen akış (bölüm 1) ve projenin 9 Aralık'taki son teslime kadarki fazları (bölüm 2).

## 1. Oturum akışı

Her oturumda bu dokuz adımı sırayla izle. Bir adımı atlama; adımın çıktısını üyeye kısaca söyle.

| Adım | Ne yapılır | Çıktı |
| --- | --- | --- |
| 1. Kimlik | `AGENTS.md` bölüm 3 | Üyenin slug'ı |
| 2. Okuma | Ortak dosyalar ve üyenin dosyası; sürümü üyeye söyle (`AGENTS.md` bölüm 7) | Okundu onayı ve sürüm |
| 3. Senkron | `04` bölüm 2: fetch, `main`'i çek, branch'i güncelle, testleri çalıştır | Güncel branch, test sonucu |
| 4. Görev seçimi | Önce durum taraması (bölüm 1.1 ve 1.2): kendi görevlerin ve beklediğin görevler `main`'de mi. Sonra üyenin listesinde bitmemiş ilk görev; bölüm 4.1'deki `R` görevleri modül görevlerinden önce gelir. Bağımlılığı `main`'de değilse sahteyle (`SQC-STUB`) ilerle ya da sıradaki bağımsız göreve geç | Durum tablosu, görev kimliği ve bu oturumun hedefi |
| 5. Sözleşme kontrolü | `03` bölüm 9'daki sekiz soru; `07_KARARLAR.md`'de ilgili karar | "Dokunacağım dosyalar ve sözleşmeler" listesi |
| 6. Üretim | Kodu ve testleri yaz. Küçük adımlarla: her dosyadan sonra üye çalıştırır | Çalışan kod, geçen testler |
| 7. Doğrulama | `python -m pytest -q`; rapor işi ise üretilen `.xlsx`'i Excel'de açtır; görevin kabul ölçütü | Test çıktısı |
| 8. Kayıt | `04` bölüm 3–6: dosya listesini kontrol et, commit metnini ver, push'u hatırlat, gerekiyorsa PR | Commit, push, PR linki |
| 9. Kapanış | Work log taslağı (`04` bölüm 9); devir notu | Taslak satırı, devir notu |

### 1.1 Bir iş ne zaman bitmiş sayılır

Bir görevin dört durumu vardır. Durumu söze, hafızana ya da devir notuna göre değil, **repoya bakarak** belirle.

| Durum | Anlamı | Nasıl anlaşılır |
| --- | --- | --- |
| Başlamadı | Hiçbir commit yok | Aşağıdaki iki arama da boş döner |
| Sürüyor | Üyenin branch'inde `(part)` commit'leri var | İkinci arama `(part)` satırları bulur |
| PR'da | `(done)` commit'i push edilmiş, `main`'e girmemiş | İkinci arama `(done)` bulur, birinci boş döner |
| **Bitti** | `(done)` commit'i `main`'de | Birinci arama sonuç verir |

```
git fetch origin
git log origin/main --oneline --grep "Task: AYS-2 (done)"       # 1: main'de mi?
git log --remotes   --oneline --grep "Task: AYS-2"               # 2: herhangi bir branch'te var mı?
```

Komutlar repo kökünde çalışır. Repoya erişimin yoksa üyeye çalıştırt ve çıktıyı iste. Çıktı boşsa
"sonuç yok" demektir; hata değildir.

Bu kural setinden önce yapılmış işlerde `Task:` satırı yoktur. Onlar için ölçüt yine `main`'dir: dosya
`main`'de ve testliyse iş bitmiştir (ör. kontrol 1–11 ve BEI, PR #2). Üye dosyalarında bunlar "mevcut" diye yazar.

Kesin kural: **`main`'e girmemiş iş bitmiş sayılmaz.** Bu, üyenin kendi görevleri için de başkalarının
görevleri için de geçerlidir. Buna göre:

- Kod yazıldı, testler yerelde geçti, push edildi, PR açıldı: görev hâlâ **bitmedi**. Üyeye "bitti" deme;
  "PR'da, onay bekliyor" de.
- Devir notunun "Biten" satırına yalnızca birinci aramanın sonuç verdiği görevleri yaz.
- Work log'da "delivered" ya da "completed" yazılacaksa kanıt linki merge edilmiş PR olmalıdır.
- Bir görevin bitmesi başka bir görevin bitmesine bağlıysa (üye dosyasındaki "Bağımlılık" sütunu),
  bağımlı olunan görev `main`'de değilken bu görev de `(done)` olamaz: sahteyle çalışan kod bitmiş kod değildir.
  O zamana kadar commit'ler `(part)` ile gider.

### 1.2 Başkasının işini beklerken (bağımlılık kontrolü)

Her oturumun 4. adımında, üyenin dosyasındaki "Başkalarından beklediklerin" tablosundaki ve sıradaki
görevin "Bağımlılık" sütunundaki her görev kimliği için bölüm 1.1'deki iki aramayı yap ve üyeye kısa bir
durum tablosu göster:

```
AYS-2  Bitti (main'de, 4 Ara)       → sahte reader'ı sil, gerçek read_programme'a bağlan
MMS-2  PR'da (#9, onay bekliyor)    → sahteyle devam; istersen review'u hızlandırmasını iste
ARD-2  Başlamadı (bitiş: 4 Ara)     → sahteyle devam
```

Sonuca göre:

| Beklenen görev | Ne yaparsın |
| --- | --- |
| **Bitti** | Oturum başındaki senkronu yaptığın için iş bilgisayarındadır. İlgili `SQC-STUB`'ı ve `SQC-TODO`'yu sil, gerçek modülü çağır, testleri çalıştır. Gerçek modül sözleşmeden farklı davranıyorsa kendi tarafında etrafından dolaşma; farkı modülün sahibine bildir (`04` bölüm 8) |
| **PR'da** | Sahteyle devam et. O branch'i kendi branch'ine merge etme, dosyalarını kopyalama. Üyeye PR numarasını söyle |
| **Sürüyor** | Sahteyle devam et. Bitiş tarihi geçtiyse üyeye söyle |
| **Başlamadı**, bitiş tarihi gelmemiş | Sahteyle devam et |
| **Başlamadı**, bitiş tarihi geçmiş | Üyeye söyle. Üye, görevin sahibine ve Arda Özcan'a ekip grubundan yazar: hangi görevi beklediğini, kendi hangi görevinin buna bağlı olduğunu ve ne zamana kadar sahteyle idare edebileceğini |

Sahteyle ilerlemenin kuralı: sahte, `02` bölüm 5'teki imzaya **birebir** uyar ve `SQC-STUB(owner=..., contract=...)`
ile işaretlenir. Böylece gerçek modül geldiğinde değişen tek şey içe aktarma satırıdır. Örnekler:

- CLI ve rapor, reader yokken `graph.models.Project`'i elle kuran sahte bir `read_programme` kullanır.
- Reader testleri, üreteç yokken şablonu doğrudan openpyxl ile `tmp_path` altında kurar.
- Rapor yazıcı sahteye ihtiyaç duymaz: `graph.audit.audit_programme` `main`'dedir.

Kimsenin işini kendin yaparak bekleme süresini kısaltma. Aysu'nun reader'ını, Mehmet'in üretecini ya da
Arda Özcan'ın rapor yazıcısını "geçici olarak" kendi branch'inde gerçek yoluna (`reader/`, `tests/synthetic/`,
`report/`) yazarsan, o üyenin PR'ı geldiğinde iki sürüm çakışır.

### 1.3 Kendi PR'ın `main`'e girdikten sonra

PR mor "Merged" olduğunda (üye GitHub'dan görür ya da bölüm 1.1'deki birinci arama sonuç verir):

1. GitHub Desktop → **Current branch** → `main` → **Fetch origin** → **Pull origin**.
2. Repo kökünde `python -m pytest -q`. Yeşil olmalı. Kırmızıysa üyeye söyle; üye hemen Arda Çiftçi'ye bildirir.
3. Biten branch'i sil: **Branch** menüsü → **Delete…** → "Yes, delete this branch on the remote" kutusu işaretli.
4. Devir notunda görevi "Biten"e taşı.
5. Bu görevi bekleyen üyeler varsa (PR'daki `Unblocks:` satırı), üye ekip grubuna tek satır yazar:
   "AYS-2 main'de; ESR-2 ve MMS-2 için hazır."
6. Sıradaki görev için `04` bölüm 1.2'deki adımlarla yeni branch aç.

PR beklerken boş durma: üye `main`'e dönüp sıradaki bağımsız görev için yeni bir branch açabilir
(en çok dört açık görev branch'i; `log/...` sayılmaz).

**Devir notu.** Oturumun sonunda `docs/worklog/<slug>.md` dosyasının en üstündeki "Durum" bölümünü
güncelle. Üyenin bir sonraki oturumu başka bir araçla ya da hafızasız bir sohbetle başlayabilir; bu not
kaldığı yeri söyler:

```
## Durum (2026-12-03)
Biten (main'de): AYS-R1, AYS-1
PR'da: AYS-2 (#7, onay bekliyor)
Sürüyor: AYS-3 — başlık varyantları tamam; Türkçe başlıklarla örnek dosya eksik (branch: feature/S1-header-aliases)
Beklediklerim: MMS-2 başlamadı → S1 testinde üreteç yerine openpyxl ile kurulan şablon
Sıradaki adım: reader/clean.py içinde "12 iş günü" biçimi
Açık sorular: SQC-TODO(arda) reader/template.py — firmanın Türkçe başlıkları (K-005)
```

**Takılma kuralı.** Aynı sorunda 30 dakikadan uzun kalındıysa dur: sorunu, denenenleri ve gereken şeyi
üç cümleyle yaz, üyeye ekip grubuna iletmesini söyle. Başkasının modülünü kendin düzelterek ilerleme.

## 2. Fazlar ve takvim

**Son teslim 9 Aralık 2026 Çarşamba 23:59** (K-011; 6 Aralık'ta dersin hocası öne çekti). Proposal'daki 11 ve
18 Aralık tarihleri geçersizdir. Bütün görevler, kayıtlar ve etiketler **9 Aralık 20:00**'de biter; 20:00–23:59
arası yalnızca teslim ve son kontrol içindir. Üye dosyalarında 9 Aralık'tan sonraya düşen her bitiş tarihi
9 Aralık 20:00 sayılır.

Faz 0 (kurallar ve iskelet, 30 Kasım) ve Faz 1 (modüller, 4 Aralık) geride kaldı. 6 Aralık'ta `main`'de olmayan
Faz 0–1 işleri (kural seti PR'ı, rapor yazıcı) aşağıdaki fazların ilk işidir.

| Faz | Bitiş | Amaç | Çıkış kapısı |
| --- | --- | --- | --- |
| **2 — Entegrasyon** | 8 Aralık Salı akşamı | Excel'den rapora uçtan uca | `main`'de: üç sayfalı rapor yazıcı (`report.write_report`), sahteler silinmiş, `python -m cli <klasör>` üreteçle yazılmış şablonlardan üç sayfalı raporlar ve klasör özeti üretir (S7). Dört proposal senaryosu ve 1.000 aktivite < 30 sn testi yeşil. Etiket `v0.9.0` |
| **3 — Doğrulama ve ölçüm** | 9 Aralık Çarşamba öğlen | Planlama ekibiyle doğrulama; hedeflerin ölçümü | Firmanın planlama ekibiyle bir oturum (anonimleştirilmiş bir program, repo dışında) ya da yapılamadıysa nedeni yazılı; O1, O2, O3, O4 ölçülmüş; kullanıcı kılavuzu `main`'de; açık kararlar (K-004, K-005, K-006) kapalı |
| **4 — Teslim** | 9 Aralık Çarşamba 20:00 | Final | Test raporu, örnek rapor eklenmiş `v1.0.0` sürümü, her story'nin teslim durumu ve kanıtı, lessons learned; herkesin son work log kaydı girilmiş. 9 Aralık 20:00–23:59: Arda Özcan proposal dosyasını final aşamasında teslim eder |

### Faz 2 — Entegrasyon (8 Aralık)

Entegrasyonun sahibi Arda Çiftçi'dir (P08). Sıra:

1. Arda Özcan rapor yazıcıyı (Summary, Findings, Method) PR'a çıkarır; Summary 6 Aralık, tamamı 7 Aralık öğlen.
2. `cli` gerçek `reader.read_programme`, `graph.audit.audit_programme` ve `report.write_report` ile bağlanır;
   Esra `cli/_stubs.py`'yi siler.
3. Klasör modu (S7): üç sentetik şablon, biri eksik sütunlu → iki rapor, bir hata satırı, bir klasör özeti.
4. Arda Çiftçi `v0.9.0` etiketini atar.

### Faz 3 — Doğrulama ve ölçüm (9 Aralık öğlen)

- Arda Özcan: planlama ekibiyle doğrulama oturumu; anonimleştirilmiş tek program yalnızca o bilgisayarda; notlar `docs/validation/`.
- Mehmet: O1 ölçümü (tohumlanan hataların ≥ %95'i bulunuyor).
- Aysu: O2 ölçümü (19/19 sütun, başlık varyantlarıyla); kullanıcı kılavuzu `docs/guide/`.
- Arda Özcan: O3 (3/3 sayfa elle düzenleme olmadan), O4 sorgusu (K-004).
- Geri bildirimler GitHub Issues'a; düzeltmeler normal `fix/...` PR'larıyla, 9 Aralık 18:00'e kadar.

### Faz 4 — Teslim (9 Aralık 20:00)

- Mehmet test raporunu yazar (`docs/reports/test-report.md`) ve anonimleştirilmiş programın silindiğini not eder (P14).
- Story sahipleri teslim durumu ve kanıt metinlerini (İngilizce, `docs/analysis/<slug>-story-evidence.md`) verir.
- Arda Özcan lessons learned'ü (en az 80 kelime) ve final proposal metinlerini hazırlar.
- Arda Çiftçi `v1.0.0` etiketini atar; örnek rapor sürüme eklenir.
- Herkes son work log kaydını 9 Aralık 20:00'den önce girer; Esra zinciri kontrol eder.

## 3. Final teslim kapıları

Final değerlendirmesi proposal dosyası üzerinden yapılır ve şunları arar (Workbench'in final ölçütleri).
9 Aralık 20:00'de hepsi tamam olmalı:

| Kapı | Sorumlu |
| --- | --- |
| Story'lerin en az %60'ı teslim edilmiş; her story'nin teslim durumu ve kanıtı var | arda |
| Her objective'in ulaşılan değeri ve nasıl ölçüldüğü yazılı (O1–O4) | mehmet (O1), aysu (O2), arda (O3, O4) |
| Repoda etiketlenmiş bir sürüm | ardac |
| Test sonuçları bir rapor bağlantısıyla raporlanmış | mehmet |
| Son kullanıcılarla doğrulama yapılmış; en az 80 kelimelik lessons learned | arda |
| Work log zinciri sağlam, anomali yok; her üyenin kaydı var | esra |
| Her üye: en az 2 process, kayıtlarının en az yarısı kanıtlı, saat payı planın en az yarısı, modülü story teslim etmiş | her üye kendisi |

## 4. Haftalık ritim

| Gün | Ne |
| --- | --- |
| Her gün | Oturum akışı; biten iş için push ve PR; work log kaydı |
| Pazartesi | Haftalık toplantı (Burak yürütür, Process facilitator): geçen haftanın kapısı, engeller, bu haftanın görevleri. Not: `docs/minutes/YYYY-MM-DD.md` |
| Çarşamba | Ara kontrol: bağımlılık bekleyen var mı |
| Cuma | Faz kapısı kontrolü (Arda Özcan); work log kontrolü (Esra); PR kuyruğunun boşaltılması (Arda Çiftçi, Mehmet) |

**6–9 Aralık (K-011):** haftalık ritim yerine her gün: sabah faz kapısı kontrolü (Arda Özcan) ve gruba kısa durum;
gün içinde review ve merge 4 saat içinde (`04` bölüm 6, hızlı yol); akşam work log kontrolü (Esra).
7 Aralık Pazartesi toplantısı kısa tutulur; not yine `docs/minutes/` altına yazılır.
