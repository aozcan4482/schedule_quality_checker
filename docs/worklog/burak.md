# Work log taslakları ve devir notu — Burak Sami Şirin (`burak`)

## Durum (2026-11-29)

Biten (main'de): kontrol 1–5 shape'leri ve oranları, `graph/audit.py`, 27 Kasım teslimatı (PR #2), BRK-1 (PR #3, 29 Kasım; `burak` branch'i silindi)

PR'da: —

Sürüyor: BRK-2 — S5'in kontrol 1–5 testi `tests/test_s5_checks_1_5.py` yazıldı, testler yeşil; PR açılacak (branch: `feature/S5-thresholds-checks-1-5`)

Beklediklerim: BRK-2 ve BRK-3 için bağımlılık yok. BRK-5, AYS-2 ve MMS-2'yi bekliyor

Sıradaki adım: BRK-3 (`audit_programme`'ın hata davranışı, son tarih 4 Aralık); 30 Kasım haftalık toplantı notu (`docs/minutes/2026-11-30.md`)

Açık sorular: 10–27 Kasım çalışmalarının work log'a nasıl gireceği (Esra Kaya ve Arda Özcan'a sorulacak; geriye dönük toplu kayıt girilmeyecek)

## Work log taslakları

Kayıtlar Proposal Workbench ile girilir (`proposal/` dosyaları elle düzenlenmez). Saat sütununa gerçekte
harcanan süre yazılır.

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-28 | P08 | S3 | 1.5 | Prepared the pull request that brings the S3 acceptance test to main and checked it against the team rules | https://github.com/aozcan4482/schedule_quality_checker/pull/3 | evet |
| 2026-11-29 | P09 | S4 | (doldurulacak) | Reviewed pull request 9, ran its tests merged with main and checked that the new S4 test catches broken rules | https://github.com/aozcan4482/schedule_quality_checker/pull/9 | hayır |
| 2026-11-29 | P09 | S5 | (doldurulacak) | Added the S5 acceptance test that changes the check 1 and check 3 thresholds in a copy of the rules file | (PR linki) | hayır |
