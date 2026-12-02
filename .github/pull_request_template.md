Task: <TASK-ID> (part | done)
Unblocks: -

## What changed
- 

## Story
<!-- S1-S7 or Infra / Docs -->

## Definition of Done
- [ ] All tests pass in CI (`pytest` green)
- [ ] The story's acceptance criterion has a passing test named after the story id (or not applicable for docs/infra)
- [ ] Only files owned by the author changed (`02_MIMARI_SOZLESMELER.md` section 2)

## Tests
`python -m pytest -q` -> <!-- paste last line of local pytest output -->

## Scope check
- Only allowed scope folders (`reader/`, `graph/`, `shapes/`, `report/`, `cli/`, `tests/`) or management paths (`07_KARARLAR.md` K-004) changed
- No Excel files (`.xlsx`/`.xls`) and no real programme data committed
