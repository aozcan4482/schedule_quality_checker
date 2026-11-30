# ESR-R1 — Kullanıcı hikâyeleri ve kabul ölçütleri

Bu inceleme, proje önerisindeki S1–S7 hikâyeleri için
beklenen davranışı, açıklığa kavuşturulması gereken noktaları
ve doğrulama sorumlularını kaydeder. Test adları mevcut
veya ekip planında belirtilen testleri gösterir.

## S1 — Excel şablonunu okuma

- **Kabul ölçütü:** Gerekli başlıkları içeren 200 aktiviteli sentetik
  şablon okunur. Okunan aktivite ve ilişki sayıları üretecin verdiği
  sayılarla eşleşir ve Excel raporunun özetinde görünür.
- **Teyit bekleyen nokta:** Alternatif başlık yazımları firma teyidine
  bağlıdır (K-005). Temel kabul testi standart başlıklarla yapılabilir.
- **Doğrulama:** Aysu Akdüzen, `tests/test_s1_read_template.py` ile
  okuyucuyu doğrular. Arda Özcan, `tests/test_s6_summary_sheet.py`
  ile sayıların raporda doğru gösterildiğini kontrol eder.

## S2 — Eksik sütunu ve okunamayan hücreyi bildirme

- **Kabul ölçütü:** `Relationships` sayfasındaki `Predecessor` sütunu
  eksikse komut sütunun adını gösterir, çıkış kodu `1` döndürür
  ve denetim raporu oluşturulmaz.
- **Ekip kararı:** K-010’a göre eksik sayfa ve sütunlar birlikte
  bildirilir. Okunamayan hücreler sayfa ve satır bilgisiyle
  raporlanır. Her iki durumda da dosyanın denetimi durur.
- **Doğrulama:** Aysu Akdüzen, `tests/test_s2_missing_column.py` ile
  okuyucu hatasını doğrular. Esra Kaya, `tests/test_cli.py` ile hata
  mesajını, çıkış kodunu ve rapor oluşmadığını kontrol eder.

## S3 — Eksik ardılı ve negatif gecikmeyi bulma

- **Kabul ölçütü:** Bir aktivitenin ardılı eksik ve bir ilişkinin
  gecikmesi negatif olduğunda kontrol 1 ve 2 `Fail` olur.
  Bulgular, ardılı eksik aktiviteyi ve negatif gecikmeli ilişkiyi
  ayrı ayrı gösterir.
- **İnceleme notu:** Testte sonuç durumunun yanı sıra bulgulardaki
  aktivite ve ilişki kimlikleri de doğrulanmalı.
- **Doğrulama:** `tests/test_s3.py` — Burak Sami Şirin.

## S4 — Toplam bolluk ve sabit kısıt bulgularını gösterme

- **Kabul ölçütü:** 61 iş günü toplam bolluğu olan aktivite kontrol 6’da,
  `Must Finish On` kısıtlı aktivite kontrol 5’te görünür.
  Bulgular ilgili aktiviteyi ve soruna yol açan değeri gösterir.
- **İnceleme notu:** Kabul örneği, iki bulgunun aynı denetimin
  sonucunda görünmesini gerektiriyor. Kontrol 5 ve 6’nın birlikte
  doğrulandığı senaryo kontrol edilmeli.
- **Doğrulama:** `tests/test_s4.py` — Arda Çiftçi. Kontrol 5 için
  ortak senaryo Burak Sami Şirin ile teyit edilebilir.

## S5 — Kural dosyasından eşik değiştirme

- **Kabul ölçütü:** 35 iş günü toplam bolluğu olan aktivite, eşik
  44 günken kontrol 6’da listelenmez. Kural dosyasının bir
  kopyasında eşik 30 güne indirildiğinde aynı aktivite listelenir.
- **İnceleme notu:** İki çalıştırmada girdi ve Python kodu aynı
  kalmalı. Yalnızca kullanılan kural dosyasındaki eşik değişmeli.
- **Doğrulama:** `tests/test_s5.py` — Arda Çiftçi. CLI’ın `--shapes`
  ile verilen kural dosyasını kullanması — Esra Kaya (ESR-4).

## S6 — Excel raporunda denetim özetini gösterme

- **Kabul ölçütü:** Sonuçları önceden bilinen bir programın `Summary`
  sayfası, her kontrol için ölçülen değeri, eşiği ve sonucu
  (`Pass`, `Fail` veya `Not Applicable`) gösterir.
- **Ekip planı:** Baseline verisi bulunmadığında kontrol 11 ve 14
  için `Not Applicable` gösterilir.
- **Doğrulama:** `tests/test_s6_summary_sheet.py` — Arda Özcan.

## S7 — Klasördeki Excel dosyalarını toplu denetleme

- **Kabul ölçütü:** Üç geçerli Excel şablonu içeren klasör
  çalıştırıldığında üç ayrı denetim raporu ve bu üç dosyayı
  listeleyen bir `folder_summary.xlsx` oluşur.
- **Ekip kararı:** Dosyalardan biri hatalıysa diğer ikisinin denetimi
  tamamlanır. İki rapor üretilir, hatalı dosya mesajıyla birlikte
  özette görünür ve komut çıkış kodu `1` döndürür (K-010, ESR-3).
- **Doğrulama:** `tests/test_s7_folder.py` — Esra Kaya.
  Sentetik şablonların üretimi — Mehmet Mert Seyhan.

## Kaynaklar

- [Proje önerisi — Stories ve Tests](../../proposal/proposal.md)
- Ekip kural seti v1.0 — üye görevleri ve K-010 kararı.
