# Work log taslakları ve devir notu — Aysu Akdüzen (`aysu`)

## Durum (2026-12-02)
Biten (main'de): AYS-R1 (#5, 29 Kas) · AYS-1 (#6, 29 Kas) · AYS-2 (#16, 30 Kas)
PR'da: AYS-3 `(part)` — `reader/make_template.py` ve testleri (`feature/S1-make-template`)
Sürüyor: AYS-3 — başlık varyantlarının firmanın yanıtına göre güncellenmesi
Beklediklerim: K-005 firma yanıtı (Arda Özcan, ARD-3; son gün 2 Ara, gelmedi) → `reader/template.py` aliases ve `reader/TEMPLATE.md` bölüm 3
Sıradaki adım: yanıt gelince `COLUMNS.aliases` ve TEMPLATE.md güncellenir, `SQC-DECISION(K-005)` notları kaldırılır, `AYS-3 (done)`; ardından AYS-4 (O2 ölçümü, Mehmet'in `write_template`'i main'de)
Açık sorular: K-005 (14 soru, TEMPLATE.md bölüm 6)

## Kayıt taslakları

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-29 | P07 | S1 | 1 | (16) Work done on 28 Nov, entered late with the work-log steward's approval | PR #6 | evet (16) |
| 2026-11-29 | P03 | S1 | 1 | (17) Reader template specification | PR #5 | evet (17) |
| 2026-11-29 | Correction → 4 | S1 | 0.25 | (18) Output of entry 4 was never committed | PR #5 | evet (18) |
| 2026-11-29 | P07 | S1 | 0.5 | (19) AYS-1 acceptance criteria | PR #6 | evet (19) |
| 2026-11-30 | P07 | S2 | 1 | (20) read_programme and S1/S2 acceptance tests | PR #16 | evet (20) |
| 2026-11-30 | P10 | — | 0.5 | (21) README review as documentation lead | PR #11 | evet (21) |
| 2026-12-02 | P07 | S1 | (bugünkü gerçek süre) | Added the empty template generator (python -m reader.make_template) with its tests | (bu PR) | hayır |
