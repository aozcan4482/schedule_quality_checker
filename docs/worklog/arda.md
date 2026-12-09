# Work log taslakları ve devir notu — Arda Özcan (`arda`)

## Durum (2026-12-09)

Biten (main'de):
- ARD-0 — kural seti repoda (#64); sürüm 1.2 (#74)
- ARD-2 — `write_report` ve Summary (#66)
- ARD-3 — K-005 ve K-006 firmanın onayıyla Verildi; not `docs/customer/2026-12-06-template-and-language.md` (#74)
- ARD-4 — Findings ve Method (#68)
- ARD-R1 — 12 Ekim müşteri görüşmesinin notu (#75)

PR'da:
- ARD-5 — K-004 Verildi (geçici değerle), kural seti 1.3 (#97)
- ARD-6 — doğrulama oturumu notu ve lessons learned, `docs/validation/2026-12-08.md` (#98)
- ARD-R2 — proje seçimi ve kapsam, `docs/analysis/arda-scope.md` (bu PR)

Sürüyor: ARD-7 — final teslim, hocanın Project Submission sayfasıyla (proposal içe aktarılır, Delivery and evidence
doldurulur, `submission/` klasörüne konur). Ekibin son work log kayıtları için kesim 9 Aralık 18:00.

Beklediklerim: Arda Çiftçi'den `v1.0.0` (18:00'den önce) ve K-004 sorgusunun README'ye eklenmesi; Mert'ten test
raporundaki üç `SQC-TODO(arda)`'nın doğrulama notuna bağlanması (metinler 9 Aralık'ta iletildi).

Açık sorular: Repo herkese açık; teslim dosyası öğrenci numaralarını ve e-postaları içeriyor (aynı bilgiler zaten
`proposal/proposal.json`'da). Teslim kanalı ve repo görünürlüğü hocaya sorulacak.

## Work log taslakları

Kayıtlar Proposal Workbench ile girilir (`proposal/` dosyaları elle düzenlenmez). Saat sütununa gerçekte harcanan süre yazılır.

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-06 | P01 | — | 2.5 | Reviewed the repository and the team chat to set the project status, moved the team rule set into the repository and updated it to version 1.1 for the 9 December deadline | https://github.com/aozcan4482/schedule_quality_checker/pull/64 | evet (80) |
| 2026-12-06 | P07 | S6 | 3.5 | Wrote the Excel report writer with the Summary sheet: value, threshold and result per check, project counts, and its acceptance tests | https://github.com/aozcan4482/schedule_quality_checker/pull/66 | evet (81) |
| 2026-12-06 | P07 | S6 | 3 | Added the Findings and Method sheets to the Excel report: one row per finding traced to its activity or relationship, and each rule's threshold and counting rule read from the rules files | https://github.com/aozcan4482/schedule_quality_checker/pull/68 | evet (82) |
| 2026-12-06 | P09 | S6 | 1 | Verified the report writer: ran the full test suite (533 passed) and a parallel folder-mode run of audit and report writing with no errors | https://github.com/aozcan4482/schedule_quality_checker/pull/68 | evet (83) |
| 2026-12-06 | P02 | — | 1 | Confirmed the template headers, duration units and report language with the client's planning lead, recorded decisions K-005 and K-006, and agreed the validation session for 8 December | https://github.com/aozcan4482/schedule_quality_checker/pull/74 | evet (84) |
| 2026-12-06 | P02 | S6 | 1 | Wrote up the notes of the 12 October client meeting from the meeting notebook | https://github.com/aozcan4482/schedule_quality_checker/pull/75 | evet (85) |
| 2026-12-06 | Correction (1) | S6 | 0.5 | Output of entry 1 was never committed; the meeting notes were written up and delivered in entry 85 | https://github.com/aozcan4482/schedule_quality_checker/pull/75 | evet (86) |
| 2026-12-09 | P11 | — | (doldurulacak) | Wrote up the validation session with the planning team and the lessons learned draft | https://github.com/aozcan4482/schedule_quality_checker/pull/98 | hayır |
| 2026-12-09 | P01 | — | (doldurulacak) | Closed decision K-004, updated the rule set to 1.3 and planned the final submission with the team | https://github.com/aozcan4482/schedule_quality_checker/pull/97 | hayır |
| 2026-12-09 | P01 | — | (doldurulacak) | Wrote the project selection and scope document (ARD-R2) | (bu PR) | hayır |
| 2026-12-09 | Correction (2) | — | 0.25 | Output of entry 2 was never committed; the scope document was written and delivered | (bu PR) | hayır |
