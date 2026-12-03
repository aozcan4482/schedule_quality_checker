# Work log taslakları ve devir notu — Eylem Sarıbal (`eylem`)

## Durum (2026-12-03)
Biten (main'de): EYL-R1 (#19), EYL-R2 (#20), EYL-2 (#29), EYL-3 (#36); work log 31–36 girildi (#26, #30, #37). Review'lar: #28, #34, #35
PR'da: EYL-1 kaydı (`docs/k001-decision`): K-001 Verildi, `http://example.org/schedule#` kalıyor (2 Ara 21:00'e kadar itiraz gelmedi); #36 review'undaki öneri (fixture'da ilişki var mı)
Sürüyor: EYL-1 — `07_KARARLAR.md`'de "Verildi" olarak işlenmesi Arda Özcan'da; o işleyince EYL-1 biter
Beklediklerim: Arda Özcan: `07` güncellemesi. Arda Çiftçi: ACI-2 (v1.0.0) → EYL-4. Mert: #33 (ACI-3) main'de, `tests/test_performance.py`'deki strict xfail kaldırılmalı (hızlı makinelerde XPASS → kırmızı)
Sıradaki adım: EYL-4 (son gün 16 Ara): `ARCHITECTURE.md`'yi v1.0.0 ile eşitle; R1'e ölçümler (mehmet 65.8 s, eylem M4 34.7 s, burak 28.8 s ve 27.7 s, ACI-3 sonrası), R3/R5'in durumu, sınıf ve bileşen diyagramı final proposal için
Açık sorular: iletilecek iki not (#14 review'undan): kontrol 6–14'te `sched:comparison` kural dosyasından okunmuyor (`graph/metrics.py`, ardac); bozuk `--shapes` dosyasında CLI'ın çıkış kodu `02` 5.6'da tanımlı değil (esra, arda). `.gitignore`'a `.DS_Store` eklenmesi (ardac)

## Kayıt taslakları

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-30 | P04 | — | 1 | Reviewed the architecture against the code on main and wrote graph/ARCHITECTURE.md: components and owners, data flow, boundary contracts, class model differences and open risks | https://github.com/aozcan4482/schedule_quality_checker/pull/19 | evet (31) |
| 2026-11-30 | Correction of entry 7 | — | 0.25 | The architecture review of entry 7 was not done; it was done and delivered in entry 31 | https://github.com/aozcan4482/schedule_quality_checker/pull/19 | evet (32) |
| 2026-11-30 | P05 | — | 1 | Described the programme vocabulary in RDFS in graph/schedule.ttl and added tests that it matches graph/vocabulary.py and stays safe under RDFS inference | https://github.com/aozcan4482/schedule_quality_checker/pull/20 | evet (33) |
| 2026-11-30 | Correction of entry 8 | — | 0.25 | The vocabulary draft of entry 8 was not done; it was done and delivered in entry 33 | https://github.com/aozcan4482/schedule_quality_checker/pull/20 | evet (34) |
| 2026-12-02 | P09 | S1 | 1 | Wrote the mapping tests: every activity field goes to its property and datatype, empty fields write no triple, K-002 types, relationship order, and mapper values match the vocabulary ranges | https://github.com/aozcan4482/schedule_quality_checker/pull/29 | evet (35) |
| 2026-12-02 | P09 | S1 | 1 | Added the S1 graph-side test: a 200-activity synthetic programme written to Excel and read back maps to one activity and one relationship node per row, in order | https://github.com/aozcan4482/schedule_quality_checker/pull/36 | evet (36) |
