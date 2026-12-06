# Work log taslakları ve devir notu — Eylem Sarıbal (`eylem`)

## Durum (2026-12-06)
Biten (main'de): EYL-R1 (#19), EYL-R2 (#20), EYL-2 (#29), EYL-3 (#36), EYL-1 (#42; K-001 `07`'de "Verildi", #64); EYL-4'ün ilk iki kısmı (#51); work log 31–36, 48, 63 girildi
PR'da: EYL-4 son kısım (`docs/architecture-final`): rapor yazıcısı (#66, #68) ve klasör modu (#55) sonrası bileşen tablosu, R5, yeni R8 (klasörde denetim sırayla), 6. bölüm durumları, 7. bölümün kodla son kontrolü
Sürüyor: —
Beklediklerim: — (v1.0.0 etiketi 9 Ara 20:00, ardac)
Sıradaki adım: Görev kalmadı. 9 Ara 20:00'e kadar: gelen review isteklerine 4 saat içinde bak (Mehmet'in PR'larında Quality Lead, Burak'ın kontrol 1–5 PR'larında ikinci reviewer); `02`'ye dokunan PR'larda mimar onayı
Açık sorular: R3 (ek türler / `02` bölüm 4 cümlesi) ekipte konuşulacak; `validator.py`'deki sessiz varsayılanlar ardac'ta (R5)

## Kayıt taslakları

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-30 | P04 | — | 1 | Reviewed the architecture against the code on main and wrote graph/ARCHITECTURE.md: components and owners, data flow, boundary contracts, class model differences and open risks | https://github.com/aozcan4482/schedule_quality_checker/pull/19 | evet (31) |
| 2026-11-30 | Correction of entry 7 | — | 0.25 | The architecture review of entry 7 was not done; it was done and delivered in entry 31 | https://github.com/aozcan4482/schedule_quality_checker/pull/19 | evet (32) |
| 2026-11-30 | P05 | — | 1 | Described the programme vocabulary in RDFS in graph/schedule.ttl and added tests that it matches graph/vocabulary.py and stays safe under RDFS inference | https://github.com/aozcan4482/schedule_quality_checker/pull/20 | evet (33) |
| 2026-11-30 | Correction of entry 8 | — | 0.25 | The vocabulary draft of entry 8 was not done; it was done and delivered in entry 33 | https://github.com/aozcan4482/schedule_quality_checker/pull/20 | evet (34) |
| 2026-12-02 | P09 | S1 | 1 | Wrote the mapping tests: every activity field goes to its property and datatype, empty fields write no triple, K-002 types, relationship order, and mapper values match the vocabulary ranges | https://github.com/aozcan4482/schedule_quality_checker/pull/29 | evet (35) |
| 2026-12-02 | P09 | S1 | 1 | Added the S1 graph-side test: a 200-activity synthetic programme written to Excel and read back maps to one activity and one relationship node per row, in order | https://github.com/aozcan4482/schedule_quality_checker/pull/36 | evet (36) |
| 2026-12-05 | P04 | — | 0.5 | Brought graph/ARCHITECTURE.md up to date with main: component status, the performance risk closed at 3.2 s, and the status of the other risks and follow-up work | https://github.com/aozcan4482/schedule_quality_checker/pull/51 | evet (48) |
| 2026-12-05 | P04 | — | 0.5 | Wrote the final proposal's class, data, interface and interaction models from the code into graph/ARCHITECTURE.md, with a component diagram | https://github.com/aozcan4482/schedule_quality_checker/pull/51 | evet (63) |
| 2026-12-06 | P04 | — | 0.5 | Checked graph/ARCHITECTURE.md against main after the report writer and folder mode were merged: component status, folder-mode concurrency risk, and the final proposal models | (PR linki) | hayır |
