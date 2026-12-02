# Work log taslakları ve devir notu — Eylem Sarıbal (`eylem`)

## Durum (2026-12-02)
Biten (main'de): EYL-R1 (#19), EYL-R2 (#20), EYL-2 (#29); work log 31–35 girildi (#26, #30). #28 (MMS-4) review edildi: M4'te 34.7 s, XFAIL
PR'da: EYL-3 (`tests/s1-graph-counts`, PR açılacak; reviewer: burak, mehmet)
Sürüyor: EYL-1 — K-001 için öneri gruba yazıldı: `http://example.org/schedule#` kalsın; 2 Ara 21:00'e kadar itiraz gelmezse "Verildi"
Beklediklerim: Arda Özcan: K-001'e cevap ve `07_KARARLAR.md` güncellemesi. Arda Çiftçi: ACI-3 (`fix/d5-performance`, R1 (a) ve (c) adaylarını uyguluyor)
Sıradaki adım: 2 Ara 21:00 sonrası K-001'i `ARCHITECTURE.md` R2'ye ve buraya "Verildi" diye işle; sonra EYL-4 (ACI-2'yi bekler, son gün 16 Ara). EYL-4'te R1'e ölçümleri ekle: mehmet 65.8 s, eylem (M4) 34.7 s, ACI-3 sonrası
Açık sorular: iletilecek iki not (#14 review'undan): kontrol 6–14'te `sched:comparison` kural dosyasından okunmuyor (`graph/metrics.py`, ardac); bozuk `--shapes` dosyasında CLI'ın çıkış kodu `02` 5.6'da tanımlı değil (esra, arda). `.gitignore`'a `.DS_Store` eklenmesi (ardac)

## Kayıt taslakları

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-30 | P04 | — | 1 | Reviewed the architecture against the code on main and wrote graph/ARCHITECTURE.md: components and owners, data flow, boundary contracts, class model differences and open risks | https://github.com/aozcan4482/schedule_quality_checker/pull/19 | evet (31) |
| 2026-11-30 | Correction of entry 7 | — | 0.25 | The architecture review of entry 7 was not done; it was done and delivered in entry 31 | https://github.com/aozcan4482/schedule_quality_checker/pull/19 | evet (32) |
| 2026-11-30 | P05 | — | 1 | Described the programme vocabulary in RDFS in graph/schedule.ttl and added tests that it matches graph/vocabulary.py and stays safe under RDFS inference | https://github.com/aozcan4482/schedule_quality_checker/pull/20 | evet (33) |
| 2026-11-30 | Correction of entry 8 | — | 0.25 | The vocabulary draft of entry 8 was not done; it was done and delivered in entry 33 | https://github.com/aozcan4482/schedule_quality_checker/pull/20 | evet (34) |
| 2026-12-02 | P09 | S1 | 1 | Wrote the mapping tests: every activity field goes to its property and datatype, empty fields write no triple, K-002 types, relationship order, and mapper values match the vocabulary ranges | https://github.com/aozcan4482/schedule_quality_checker/pull/29 | evet (35) |
| 2026-12-02 | P09 | S1 | 1 | Added the S1 graph-side test: a 200-activity synthetic programme written to Excel and read back maps to one activity and one relationship node per row, in order | (PR linki) | hayır |
