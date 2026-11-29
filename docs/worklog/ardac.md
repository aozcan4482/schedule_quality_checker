# Work log taslakları ve devir notu — Arda Çiftçi (`ardac`)

## Durum (2026-11-29)

Biten (main'de): kontrol 6–11 ve BEI (`shapes/float_date_resource_shapes.ttl`, `graph/metrics.py`, `graph/validator.py`, `graph/GUIDE_TR_EN.md`, `tests/test_s4.py`, `tests/test_s5.py`, `tests/test_integration_compat.py`) — PR #2 (26 Kasım); eski `ardac` branch'i silindi

PR'da:
- PR #9 (`tests/s4-check5-status`): S4 Check 5 (`Must Finish On`) kabul testi ve kanonik status değerleri
- PR #10 (`infra/pyproject-gitignore`): `ACI-0` (`pyproject.toml` ve `.gitignore`)
- `docs/readme`: `ACI-R1` (`README.md` ve `docs/worklog/ardac.md`)

Sürüyor: —

Beklediklerim: `ACI-0` (PR #10) `main`'e girince `ACI-1` (CI ve PR şablonu) açılacak

Sıradaki adım: `ACI-1` (`.github/workflows/ci.yml` ve `.github/pull_request_template.md`) ve ardından `ACI-3` (D5 performans iyileştirmesi, 1.000 aktivite < 30 sn)

Açık sorular: —

## Work log taslakları

Kayıtlar Proposal Workbench ile girilir (`proposal/` dosyaları elle düzenlenmez).

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-29 | P10 | S1 | 1.0 | Added pyproject.toml with project dependencies and .gitignore excluding caches and Excel files (ACI-0) | PR #10 | hayır |
| 2026-11-29 | P10 | S1 | 1.0 | Wrote repository README with setup steps, module owners, exclusions and confidentiality note (ACI-R1) | (PR linki) | hayır |
| 2026-11-29 | P10 | S1 | 0.25 | Correction of entry 12: Output of entry 12 was never committed; README with setup steps was redone and delivered in ACI-R1 | (PR linki) | hayır |
