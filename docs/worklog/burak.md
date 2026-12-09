# Work log taslakları ve devir notu — Burak Sami Şirin (`burak`)

## Durum (2026-12-09)

Biten (main'de): kontrol 1–5 shape'leri ve oranları, `graph/audit.py`, 27 Kasım teslimatı (PR #2), BRK-1 (PR #3), BRK-2 (PR #12), BRK-3 (PR #14), #25 (review notlarının takibi), BRK-4 (PR #34; #33'ten sonra kontrol 1–5'in 133 testi yeşil), BRK-5 (PR #35); story kanıtı S3 ve S5 kontrol 1–5 (#54); work log kayıtları 24–28 (PR #22), 49–58 (#57), 77–79 (#82) ve 97–99 (#96); devir notu (#45, #53, #69). Review'lar: #33, #36, #41, #42, #51, #71, #72, #80, #90, #91, #95 (onay); log PR'ları #46, #47, #52, #81, #101 (hızlı yol onayı)

PR'da: —

Sürüyor: —

Beklediklerim: — (BRK-1–5 bitti; kontrol 1–5 tarafında `v1.0.0` öncesi açık iş yok)

Sıradaki adım: Görev kalmadı. 9 Aralık 20:00'e kadar gelen review isteklerine bakılır. Haftalık toplantı notları (`docs/minutes/`) yazılmadı

Açık sorular: R3 (`graph/ARCHITECTURE.md`): shape'ler mapper'ın `IncompleteActivity`/`PositiveDurationActivity` türlerini kullanmıyor; `02` bölüm 4'teki cümle `v1.0.0`'da olduğu gibi kaldı. Kontrol adlarının yazımı: 1–5 `01`'deki gibi ("Relationship types"), 6–11 "High Float" biçiminde kaldı (#95 review notu)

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
| 2026-12-01 | P07 | — | 1 | Changed the checks 1 to 5 tests to canonical values and removed the unused day limit fallback in the audit | https://github.com/aozcan4482/schedule_quality_checker/pull/25 | evet (kayıt 49) |
| 2026-12-02 | P09 | — | 1.5 | Reviewed pull request 33, compared the audit results of main and the branch on 52 programmes and measured the checks 1 to 5 validation time | https://github.com/aozcan4482/schedule_quality_checker/pull/33 | evet (kayıt 50) |
| 2026-12-02 | P09 | — | 0.75 | Added a slow test that keeps the checks 1 to 5 validation of 1,000 activities under ten seconds | https://github.com/aozcan4482/schedule_quality_checker/pull/34 | evet (kayıt 51) |
| 2026-12-02 | P09 | S3 | 1.5 | Added three end-to-end scenarios that write a synthetic programme to Excel, read it back and check that each check finds its seeded defects | https://github.com/aozcan4482/schedule_quality_checker/pull/35 | evet (kayıt 52) |
| 2026-12-03 | P09 | S1 | 0.5 | Reviewed pull request 36, ran the full test suite merged with main and checked the graph counts for the 200-activity programme | https://github.com/aozcan4482/schedule_quality_checker/pull/36 | evet (kayıt 53) |
| 2026-12-03 | P09 | — | 0.5 | Reviewed pull request 41 and compared the module guide's ownership table and check definitions with the architecture rules and the shapes | https://github.com/aozcan4482/schedule_quality_checker/pull/41 | evet (kayıt 54) |
| 2026-12-04 | P09 | — | 0.25 | Reviewed pull request 42 on the namespace decision and confirmed the checks 1 to 5 tests stay green on main after the performance fix | https://github.com/aozcan4482/schedule_quality_checker/pull/42 | evet (kayıt 55) |
| 2026-12-04 | P09 | — | 0.5 | Reviewed the updated module guide in pull request 41 and checked the work-log pull requests 46 and 47 against the hash chain on main | https://github.com/aozcan4482/schedule_quality_checker/pull/41 | evet (kayıt 56) |
| 2026-12-05 | P09 | — | 0.5 | Reviewed pull request 51 and checked the architecture document's component status and risks against the code and tests on main | https://github.com/aozcan4482/schedule_quality_checker/pull/51 | evet (kayıt 57) |
| 2026-12-05 | P09 | S3 | 0.75 | On 5 December, wrote the delivery status and evidence for S3 and the checks 1 to 5 part of S5, citing the acceptance tests and their results on main | https://github.com/aozcan4482/schedule_quality_checker/pull/54 | evet (kayıt 58) |
| 2026-12-06 | P09 | — | 0.5 | On 6 December, reviewed pull request 72 and checked the architecture document's folder-mode, report writer and K-012 statements against the code on main | https://github.com/aozcan4482/schedule_quality_checker/pull/72 | evet (kayıt 77) |
| 2026-12-06 | P09 | S6 | 0.5 | On 6 December, reviewed pull request 71, checked the quoted check names and messages in both rules files and answered for checks 1 to 5 | https://github.com/aozcan4482/schedule_quality_checker/pull/71 | evet (kayıt 78) |
| 2026-12-06 | P13 | — | 0.25 | On 6 December, updated the handover note with the entered work-log entries 49 to 58 and the new 9 December deadline | https://github.com/aozcan4482/schedule_quality_checker/pull/69 | evet (kayıt 79) |
| 2026-12-08 | P09 | S4 | 0.5 | On 8 December, reviewed pull request 90 and ran the S4 and S5 tests it cites on main to confirm the reported results | https://github.com/aozcan4482/schedule_quality_checker/pull/90 | evet (kayıt 97) |
| 2026-12-08 | P09 | S7 | 0.5 | On 8 December, reviewed pull request 91 and checked the S7 folder-mode evidence against the acceptance test and its results on main | https://github.com/aozcan4482/schedule_quality_checker/pull/91 | evet (kayıt 98) |
| 2026-12-08 | P09 | S6 | 0.5 | On 8 December, reviewed pull request 95, ran the full test suite on its branch and checked the new check 11 message against its query | https://github.com/aozcan4482/schedule_quality_checker/pull/95 | evet (kayıt 99) |
