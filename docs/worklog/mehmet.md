# Work log taslakları ve devir notu — Mehmet Mert Seyhan (`mehmet`)

## Durum (2026-12-07)
Biten (main'de): MMS-R1 (#8, #65), MMS-R2 (#15), MMS-1 (#27), MMS-4 (#28, #44), MMS-2 (#31), MMS-5 (#32), MMS-3 (#49); work log 13, 14, 22, 23, 44–47 girildi. Review'lar: #36, #40, #41, #42, #76, #77, #79, #80
PR'da: MMS-6 test raporu (#87, `docs/reports/test-report.md`, onay bekliyor)
Sürüyor: MMS-6 — doğrulama özeti ve disposal cümlesi ARD-6'yı bekliyor (`SQC-TODO(arda)`)
Beklediklerim: ARD-6 (Arda Özcan, doğrulama oturumu) başlamadı → raporun bölüm 7'si boş; MMS-7 de buna bağlı
Sıradaki adım: ARD-6 `main`'e girince test raporunun bölüm 7'sini doldur, MMS-7'yi Arda Özcan'la teyit et; aşağıdaki kayıtları Workbench'e aralıklarla gir
Açık sorular: — (BadZipFile #79 ile çözüldü)

## Kayıt taslakları

Sıra numaraları tahminidir: zincir 7 Aralık'ta `main`'de 87'de (Aysu, #86); araya başka kayıt girerse kaydırılır.

| Sıra | Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 44 | 2026-11-29 | P09 | S3 | 1.5 | Wrote the test plan mapping the S1–S7 stories and their scenarios to tests | https://github.com/aozcan4482/schedule_quality_checker/pull/8 | evet (44) |
| 45 | 2026-11-29 | Correction of entry 13 (P09) | S3 | 0.25 | Entry 13 had no deliverable in the repository; the test plan was done and delivered in entry 44 (pull request 8) | https://github.com/aozcan4482/schedule_quality_checker/pull/8 | evet (45) |
| 46 | 2026-12-01 | P07 | S3 | 2 | Implemented the synthetic programme generator with seeded defects for checks 1–11 and 14 | https://github.com/aozcan4482/schedule_quality_checker/pull/27 | evet (46) |
| 47 | 2026-12-02 | P09 | — | 1 | Added the D5 performance test for a 1,000-activity programme; measured 65.8 s and marked it strict xfail until the performance fix | https://github.com/aozcan4482/schedule_quality_checker/pull/28 | evet (47) |
| 88 | 2026-12-02 | P07 | S1 | 1.5 | Added write_template so a generated programme can be written to the three-sheet Excel template | https://github.com/aozcan4482/schedule_quality_checker/pull/31 | hayır |
| 89 | 2026-12-02 | P09 | S3 | 1.5 | Added the O1 measurement that reports, for each check, how many seeded defects appear in the findings over 20 seeds | https://github.com/aozcan4482/schedule_quality_checker/pull/32 | hayır |
| 90 | 2026-12-03 | P08 | S1 | 0.5 | Reviewed pull request 36 (S1 graph-side count test) and suggested asserting that the generator produced relationships | https://github.com/aozcan4482/schedule_quality_checker/pull/36 | hayır |
| 91 | 2026-12-04 | P09 | — | 0.25 | Removed the strict xfail from the D5 performance test after the performance fix brought it to about 6 s | https://github.com/aozcan4482/schedule_quality_checker/pull/44 | hayır |
| 92 | 2026-12-04 | P08 | S2 | 1 | Reviewed pull requests 40 (CLI single-workbook audit), 41 (Checks 6–11 guide) and 42 (K-001 decision record) | https://github.com/aozcan4482/schedule_quality_checker/pull/40 | hayır |
| 93 | 2026-12-04 | P09 | — | 1.5 | Added the proposal's four test scenarios (nominal, rejection, boundary and absent), each run from an Excel template through the reader and the audit | https://github.com/aozcan4482/schedule_quality_checker/pull/49 | hayır |
| 94 | 2026-12-07 | P09 | — | 1 | Wrote the test report with the test run, CI link, story tests, the four scenarios, O1–O4, D5 time and known limitations | https://github.com/aozcan4482/schedule_quality_checker/pull/87 | hayır |
