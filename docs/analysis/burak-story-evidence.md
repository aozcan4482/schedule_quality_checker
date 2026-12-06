# S3 ve S5 — teslim durumu ve kanıt (Burak)

Bu belge, final teslim kapısındaki "her story'nin teslim durumu ve kanıtı var" maddesi için S3'ü ve
S5'in kontrol 1–5 kısmını kanıtlarıyla listeler (`05_PIPELINE.md` bölüm 3). Proposal'ı Workbench'te
güncelleyen Arda Özcan buradaki metni doğrudan kullanabilir. Bütün testler sentetik veriyle çalışır.

Denetlenen kod: `main`, `a6ee9cd` (5 Aralık 2026). Bütün testler yerelde ve CI'da yeşil.

## S3 — Mantık kontrolleri (E2)

**Kabul ölçütü (`01` bölüm 5):** Bir aktivitenin ardılı yok, bir bağlantının lag'i negatif → kontrol 1
ve 2 kalır ve tam olarak bu iki öğeyi listeler.

**Durum:** Teslim edildi.

| Kanıt | Ne gösteriyor | Sonuç |
| --- | --- | --- |
| `tests/test_s3.py` ([#3](https://github.com/aozcan4482/schedule_quality_checker/pull/3)) | Kabul ölçütündeki program: kontrol 1 ve 2 kalıyor ve yalnızca bu iki öğeyi listeliyor; diğer kontroller bir şey bildirmiyor; hatalar düzeltilince kontrol 1–4 geçiyor; her hata tek başına yalnızca kendi kontrolünü düşürüyor | 4 passed |
| `tests/test_uctan_uca.py` ([#35](https://github.com/aozcan4482/schedule_quality_checker/pull/35)) | Aynı davranış Excel girişiyle: üreteçle yazılan şablon reader'dan okunup denetleniyor, her kontrol yalnızca kendi tohumlanmış hatasını buluyor | 29 passed |
| `tests/test_scenarios.py` ([#49](https://github.com/aozcan4482/schedule_quality_checker/pull/49), Mehmet) | Proposal'ın dört senaryosu | 5 passed |

Kod: `shapes/dcma_1_5.ttl`, `shapes/queries/check1…4_*.rq`, `graph/ratios.py`, `graph/audit.py`
([#2](https://github.com/aozcan4482/schedule_quality_checker/pull/2), 26 Kasım).

**Proposal'a girecek metin (EN):** Delivered. Checks 1–4 run on every activity and relationship;
`tests/test_s3.py` shows that a missing successor and a negative lag fail checks 1 and 2 and list exactly
those two items, and `tests/test_uctan_uca.py` shows the same from an Excel template.
Evidence: https://github.com/aozcan4482/schedule_quality_checker/pull/3

## S5 — Kural dosyasında eşik değiştirme (E2), kontrol 1–5 kısmı

**Kabul ölçütü (`01` bölüm 5):** High float eşiği 44'ten 30 güne düşürülür, programda 35 gün float'lı
aktivite var → kontrol 6 o aktiviteyi listeler. Bu ölçütün kendisi kontrol 6'dır ve Arda Çiftçi'nin
`tests/test_s5.py` dosyasında (2 passed). Aşağıdaki kanıt, aynı davranışın kontrol 1–5 için de geçerli
olduğunu gösterir.

**Durum:** Teslim edildi (kontrol 1–5 kısmı).

| Kanıt | Ne gösteriyor | Sonuç |
| --- | --- | --- |
| `tests/test_s5_checks_1_5.py` ([#12](https://github.com/aozcan4482/schedule_quality_checker/pull/12)) | Kural dosyasının geçici bir kopyasında kontrol 1 ya da 3'ün eşiği değişince aynı programın sonucu Fail'den Pass'e ve Pass'ten Fail'e dönüyor; yalnızca o kontrol etkileniyor; asıl kural dosyası değişmiyor; kodda değişiklik yok | 7 passed |
| `tests/test_audit.py` ([#14](https://github.com/aozcan4482/schedule_quality_checker/pull/14)) | Eksik ya da bozuk bir kural dosyasında (ör. bir kontrolün tanımı silinmiş kopya) denetim açık bir hatayla duruyor; sessizce eksik sonuç dönmüyor | 41 passed |

**Proposal'a girecek metin (EN):** Delivered for checks 1–5 (check 6 by Arda Çiftçi in
`tests/test_s5.py`). Changing the threshold of check 1 or 3 in a copy of the rules file turns the same
programme's result from Fail to Pass or back without any code change, and a broken rules file stops the
audit with a clear error. Evidence: https://github.com/aozcan4482/schedule_quality_checker/pull/12
