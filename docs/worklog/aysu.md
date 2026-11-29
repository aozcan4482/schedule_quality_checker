# Work log taslakları ve devir notu — Aysu Akdüzen (`aysu`)

## Durum (2026-11-29)
Biten (main'de): AYS-R1 (#5, 29 Kas)
PR'da: AYS-1 (#6, `(done)` commit'i bu dosyayla birlikte; review bekliyor: esra, mehmet)
Sürüyor: —
Beklediklerim: #6'nın merge'ü → AYS-2 branch'i (`feature/S2-read-programme`) ancak sonra main'den açılır
Sıradaki adım: AYS-2 — `reader/errors.py`, `reader/read.py`, `tests/test_s1_read_template.py`, `tests/test_s2_missing_column.py`
Açık sorular: K-005 başlık teyidi (Arda Özcan, ARD-3; TEMPLATE.md bölüm 6'daki 14 soru)

## Kayıt taslakları

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-29 | P03 | S1 | 1 | Wrote the reader template specification: 19 required columns, accepted header spellings and value formats, open questions for the client | https://github.com/aozcan4482/schedule_quality_checker/pull/5 | hayır |
| 2026-11-29 | Correction of entry 4 | — | 0.25 | Output of entry 4 was never committed; the template column list was redone and delivered in PR #5 | https://github.com/aozcan4482/schedule_quality_checker/pull/5 | hayır |
| 2026-11-29 | P07 | S1 | (bugünkü gerçek süre) | Brought the template column and value cleaning branch up to date with main and completed the AYS-1 acceptance criteria | https://github.com/aozcan4482/schedule_quality_checker/pull/6 | hayır |

Not: 28 Kasım'daki kurulum ve AYS-1 çalışması o gün Workbench'e girilmedi; kural gereği geriye dönük girilmez.
