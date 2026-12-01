# Work log taslakları ve devir notu — Burak Sami Şirin (`burak`)

## Durum (2026-12-01)

Biten (main'de): kontrol 1–5 shape'leri ve oranları, `graph/audit.py`, 27 Kasım teslimatı (PR #2), BRK-1 (PR #3), BRK-2 (PR #12), BRK-3 (PR #14); work log kayıtları 24–28 (PR #22)

PR'da: #25 — #9 ve #14 review notlarının takibi (kanonik değerler, kullanılmayan gün sınırı yedeği)

Sürüyor: —

Beklediklerim: BRK-4, Arda Çiftçi'nin ACI-3 işini; BRK-5, MMS-2'yi bekliyor (AYS-2 `main`'de)

Sıradaki adım: haftalık toplantı notu (`docs/minutes/`; 30 Kasım notu henüz yazılmadı)

Açık sorular: 10–27 Kasım çalışmalarının work log'a nasıl gireceği (Esra Kaya ve Arda Özcan'a sorulacak; geriye dönük toplu kayıt girilmeyecek)

## Work log taslakları

Kayıtlar Proposal Workbench ile girilir (`proposal/` dosyaları elle düzenlenmez). Saat sütununa gerçekte
harcanan süre yazılır.

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-28 | P08 | S3 | 1.5 | Prepared the pull request that brings the S3 acceptance test to main and checked it against the team rules | https://github.com/aozcan4482/schedule_quality_checker/pull/3 | evet |
| 2026-11-29 | P09 | S4 | 0.75 | Reviewed pull request 9 on 29 November, ran its tests with main and checked that the new S4 test catches broken rules | https://github.com/aozcan4482/schedule_quality_checker/pull/9 | evet (kayıt 24, 1 Aralık'ta geç girildi) |
| 2026-11-29 | P09 | S5 | 0.5 | Added the S5 acceptance test on 29 November that changes the check 1 and check 3 thresholds in a copy of the rules file | https://github.com/aozcan4482/schedule_quality_checker/pull/12 | evet (kayıt 25, geç) |
| 2026-11-29 | P07 | S5 | 1 | Made the audit stop with a clear error for missing or broken rules files and added tests, on 29 November | https://github.com/aozcan4482/schedule_quality_checker/pull/14 | evet (kayıt 26, geç) |
| 2026-11-30 | P09 | — | 1 | Reviewed pull request 19 on 30 November and compared the architecture document with the code on main | https://github.com/aozcan4482/schedule_quality_checker/pull/19 | evet (kayıt 27, geç) |
| 2026-12-01 | P09 | — | 0.25 | Reviewed pull request 20, ran its tests merged with main and checked the vocabulary value types against the data | https://github.com/aozcan4482/schedule_quality_checker/pull/20 | evet (kayıt 28) |
| 2026-12-01 | P07 | — | (doldurulacak) | Changed the checks 1 to 5 tests to canonical values and removed the unused day limit fallback in the audit | https://github.com/aozcan4482/schedule_quality_checker/pull/25 | hayır |
