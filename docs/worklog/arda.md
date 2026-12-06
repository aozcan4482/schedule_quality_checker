# Work log taslakları ve devir notu — Arda Özcan (`arda`)

## Durum (2026-12-06)

Biten (main'de):
- ARD-0 — kural seti repoda, sürüm 1.1 (PR #64)
- ARD-2 — `report/writer.py`: `write_report` ve Summary sayfası, `tests/test_s6_summary_sheet.py` (PR #66)

PR'da:
- ARD-4 — Findings ve Method sayfaları, `tests/test_report_findings_method.py` (`feature/S6-findings-method`)

Sürüyor: —

Beklediklerim: —. Paralel deneme yapıldı: klasör modunda 8 dosya ve 8 iş parçacığında kilitsiz `audit` + `write_report`
hatasız; yine de Method'un SPARQL çağrısı `report/writer.py` içinde ucuz bir kilitle (`_RULES_LOCK`) korunuyor

Sıradaki adım: Esra'ya `cli/_stubs.py`'nin silinmesi notu (`04` bölüm 8; `report.writer` artık main'de tam);
ARD-3 (K-005/K-006 firmaya), ARD-R1 toplantı notu, ARD-5 (K-004 kararı)

Açık sorular: K-005 ve K-006 firmaya soruldu mu (ARD-3; son tarih 8 Aralık 18:00). ARD-R1 için 12 Ekim defter notları.
Aysu'nun kılavuzu (#60) Summary'deki `Applicable` sütununu "uygulanıp uygulanamadığı" diye anlatıyor; raporda bu sütun
`CheckResult.total_applicable`, yani sayılan öğe sayısı (paydası) — Aysu'ya iletilecek

## Work log taslakları

Kayıtlar Proposal Workbench ile girilir (`proposal/` dosyaları elle düzenlenmez). Saat sütununa gerçekte harcanan süre yazılır.

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-06 | P01 | — | (doldurulacak) | Moved the team rule set into the repository and updated it to version 1.1 for the 9 December deadline | https://github.com/aozcan4482/schedule_quality_checker/pull/64 | hayır |
| 2026-12-06 | P07 | S6 | (doldurulacak) | Wrote the Excel report writer with the Summary sheet: value, threshold and result per check, project counts, and its acceptance tests | https://github.com/aozcan4482/schedule_quality_checker/pull/66 | hayır |
| 2026-12-06 | P07 | S6 | (doldurulacak) | Added the Findings and Method sheets to the Excel report: one row per finding traced to its activity or relationship, and each rule's threshold and counting rule read from the rules files | (bu PR) | hayır |
