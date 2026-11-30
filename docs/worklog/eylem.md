# Work log taslakları ve devir notu — Eylem Sarıbal (`eylem`)

## Durum (2026-11-30)
Biten (main'de): —
PR'da: EYL-R1 (#19, onay bekliyor: burak, mehmet; merge: ardac)
Sürüyor: —
Beklediklerim: MMS-1 başlamadı (yalnızca `tests/synthetic/DESIGN.md`) → EYL-3 bekler; EYL-2 beklemez
Sıradaki adım: EYL-R2 — yeni branch `docs/vocabulary-rdfs`; `graph/schedule.ttl` ve `tests/test_vocabulary.py`; `sched:dataDate` için domain seçimi (ARCHITECTURE.md R4)
Açık sorular: K-001 namespace kararı (Arda Özcan'a soruldu, son gün 2 Ara). #14 (BRK-3) review'u yapıldı; iki not: kontrol 6–14'te `sched:comparison` kural dosyasından okunmuyor (`graph/metrics.py`, ardac), bozuk `--shapes` dosyasında CLI'ın çıkış kodu `02` 5.6'da tanımlı değil (esra, arda)

## Kayıt taslakları

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-30 | P04 | — | 1 | Reviewed the architecture against the code on main and wrote graph/ARCHITECTURE.md: components and owners, data flow, boundary contracts, class model differences and open risks | https://github.com/aozcan4482/schedule_quality_checker/pull/19 | hayır |
| 2026-11-30 | Correction of entry 7 | — | 0.25 | The architecture review of entry 7 was not done; it was done and delivered in entry <no> | https://github.com/aozcan4482/schedule_quality_checker/pull/19 | hayır |

`<no>`: Workbench'te Work kaydı girildiğinde aldığı numara; Correction kaydı hemen ardından girilir.

Not: R görevi olduğu için iki kayıt PR `main`'e girdikten sonra, aynı Workbench oturumunda art arda girilir (`04` bölüm 9.1).
