# Work log taslakları ve devir notu — Arda Çiftçi (`ardac`)

## Durum (2026-12-07)

Biten (`main`'de):
- Kontrol 6–11 ve BEI (`shapes/float_date_resource_shapes.ttl`, `graph/metrics.py`, `graph/validator.py`, `tests/test_s4.py`, `tests/test_s5.py`, `tests/test_integration_compat.py`) — PR #2, PR #9
- `ACI-0` (`pyproject.toml`, `.gitignore`) — PR #10
- `ACI-R1` (`README.md`) — PR #11 (12. kayıt düzeltmesi dahil, PR #81)
- `ACI-1` (`.github/workflows/ci.yml`, `.github/pull_request_template.md`) — PR #21
- `ACI-3` (D5 performans hedefi < 30 sn, 1.000 aktivite) — PR #33
- `ACI-5` (`graph/GUIDE_TR_EN.md` ekip ve sahiplik güncellemesi) — PR #41
- `ACI-2` & `v0.9.0` ön sürümü (Faz 2 doğrulaması: 0 stub, 0 O4 ihlali, 541 test yeşil; GitHub Pre-release `v0.9.0`)
- S4 ve S5 kanıt belgesi (`docs/analysis/ardac-story-evidence.md`) — bu PR

Sürüyor: —

Beklediklerim: `ARD-6` (planlama ekibi doğrulama oturumu) ve `docs/reports/test-report.md` içindeki `SQC-TODO(arda)` satırlarının kapanması

Sıradaki adım: `ARD-6` ve test raporunun final hâli `main`'e girince `v1.0.0` final sürüm etiketini atmak, sentetik programdan üretilen örnek `.xlsx` raporunu (repo dışından) GitHub Release eki olarak yayınlamak (`ACI-4`, 9 Aralık 20:00) ve final work-log kaydını (`P10`) girmek

Açık sorular: —

## Work log taslakları

Kayıtlar Proposal Workbench ile girilir (`proposal/` dosyaları elle düzenlenmez).

| Sıra | Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- | --- |
| #11 | 2026-10-16 | P06 | S4 | 1.5 | Summarised checks 6 to 11 and the BEI from the DCMA sources | `graph/GUIDE_TR_EN.md` | evet |
| #12 | 2026-10-16 | P10 | S1 | 1.5 | Accepted the repository invitation and wrote the README with setup steps *(corrected by #74)* | — | evet |
| #38 | 2026-12-04 | P07 | S4 | 2.0 | Optimized Check 9 and Check 11 SHACL targets and disabled unused RDFS inference to meet D5 < 30s (ACI-3) | PR #33 | evet |
| #39 | 2026-12-04 | P08 | — | 1.5 | Reviewed and merged approved team pull requests into main including D5 test update and CLI validation | PR #44 | evet |
| #40 | 2026-12-04 | P07 | S4 | 2.5 | On 8-15 November, implemented Checks 6-11 SHACL shapes, SPARQL metrics, BEI query, validator, and S4-S5 tests | PR #2 | evet |
| #41 | 2026-12-04 | P07 | S4 | 1.5 | On 26-29 November, fixed Check 9 in-progress start date, Check 11/BEI filters, and added S4 Check 5 test | PR #9 | evet |
| #42 | 2026-12-04 | P10 | — | 2.0 | On 29-30 November, configured pyproject.toml, .gitignore (ACI-0), CI workflow, and PR template (ACI-1) | PR #21 | evet |
| #73 | 2026-12-06 | P10 | — | 1.0 | On 30 November, wrote README.md with setup steps, module ownership, usage instructions, and confidentiality rules (ACI-R1) | PR #11 | evet |
| #74 | 2026-12-06 | P10 | — | 0.25 | Correction of entry 12: Output of entry 12 was never committed; README.md was redone and delivered in entry 73 | PR #11 | evet |
| #75 | 2026-12-06 | P13 | — | 1.0 | Aligned graph/GUIDE_TR_EN.md (TR and EN) with module ownership in 02_MIMARI_SOZLESMELER.md and decision K-002 (ACI-5) | PR #41 | evet |
| #76 | 2026-12-06 | P08 | — | 1.5 | Completed Phase 2 integration verification, merged approved PRs, and published v0.9.0 pre-release (ACI-2, ACI-4) | `v0.9.0` | evet |
