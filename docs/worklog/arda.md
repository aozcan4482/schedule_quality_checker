# Work log taslakları ve devir notu — Arda Özcan (`arda`)

## Durum (2026-12-06)

Biten (main'de): —

PR'da:
- ARD-0 — kural seti repoya taşındı, sürüm 1.1 (PR #64; Eylem'in onayı ve Arda Çiftçi'nin merge'ü bekleniyor)
- ARD-2 — `report/writer.py`: `write_report` ve Summary sayfası, `tests/test_s6_summary_sheet.py` (`feature/S6-summary-sheet`)

Sürüyor: —

Beklediklerim: — (`graph.audit` main'de). ARD-4'ün Method sayfası `load_check_definitions` ile SPARQL çalıştıracak;
klasör modunda `write_report` Esra'nın `_AUDIT_LOCK`'unun dışında, paralel çağrılıyor → ARD-4'te paralel bir koşuyla denenecek

Sıradaki adım: ARD-2 main'e girince güncel main'den `feature/S6-findings-method` → ARD-4 (Findings ve Method sayfaları,
`tests/test_report_findings_method.py`); ardından Esra'ya `cli/_stubs.py`'nin silinmesi notu (`04` bölüm 8)

Açık sorular: K-005 ve K-006 firmaya soruldu mu (ARD-3; son tarih 8 Aralık 18:00). ARD-R1 için 12 Ekim defter notları.
Aysu'nun kılavuzu (#60) Summary'deki `Applicable` sütununu "uygulanıp uygulanamadığı" diye anlatıyor; raporda bu sütun
`CheckResult.total_applicable`, yani sayılan öğe sayısı (paydası) — Aysu'ya iletilecek

## Work log taslakları

Kayıtlar Proposal Workbench ile girilir (`proposal/` dosyaları elle düzenlenmez). Saat sütununa gerçekte harcanan süre yazılır.

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-06 | P01 | — | (doldurulacak) | Moved the team rule set into the repository and updated it to version 1.1 for the 9 December deadline | https://github.com/aozcan4482/schedule_quality_checker/pull/64 | hayır |
| 2026-12-06 | P07 | S6 | (doldurulacak) | Wrote the Excel report writer with the Summary sheet: value, threshold and result per check, project counts, and its acceptance tests | (bu PR) | hayır |
