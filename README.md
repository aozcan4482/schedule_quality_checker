# Schedule Quality Checker

**Schedule Quality Checker (SQC)** is a Python command-line tool developed for SEN0414 Advanced Programming (2026–2027 Fall) to help planning engineers at construction project management firms audit contractor schedules exported to Excel. It reads a three-sheet Excel template (`Project`, `Activities`, `Relationships`), maps activities and relationships into an RDF graph using RDFLib, validates twelve of the DCMA 14-point schedule quality checks via SHACL shapes (`pySHACL`) and SPARQL queries, and generates a three-sheet Excel audit report (`Summary`, `Findings`, `Method`) entirely on the local computer; no data leaves it.

## Modules and Owners

| Module / Area | Path | Owner | Second (Reviewer) |
| --- | --- | --- | --- |
| Template reader | `reader/` | Aysu Akdüzen (`aysu`) | Esra Kaya (`esra`) |
| Programme vocabulary & RDF mapping | `graph/vocabulary.py`, `graph/models.py`, `graph/schedule.ttl` | Eylem Sarıbal (`eylem`) | Burak Sami Şirin (`burak`) |
| Logic & constraint shapes (Checks 1–5) & entry point | `shapes/dcma_1_5.ttl`, `shapes/queries/`, `graph/ratios.py`, `graph/audit.py` | Burak Sami Şirin (`burak`) | Eylem Sarıbal (`eylem`) |
| Float, date & resource shapes (Checks 6–11, BEI) | `shapes/float_date_resource_shapes.ttl`, `graph/metrics.py`, `graph/validator.py` | Arda Çiftçi (`ardac`) | Burak Sami Şirin (`burak`) |
| Excel audit report | `report/` | Arda Özcan (`arda`) | Aysu Akdüzen (`aysu`) |
| Command-line interface & folder mode | `cli/` | Esra Kaya (`esra`) | Arda Özcan (`arda`) |
| Synthetic programmes & tests | `tests/synthetic/`, `tests/TEST_PLAN.md`, `tests/test_scenarios.py`, `tests/test_performance.py` | Mehmet Mert Seyhan (`mehmet`) | Arda Çiftçi (`ardac`) |
| Repository, CI & releases | `README.md`, `pyproject.toml`, `.gitignore`, `.github/` | Arda Çiftçi (`ardac`) | Arda Özcan (`arda`) |

## Setup

Full step-by-step setup instructions are in [`docs/rules/06_KURULUM.md`](docs/rules/06_KURULUM.md).

Requires **Python 3.11+**. From the repository root:

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

pip install -e ".[dev]"
```

## Running Tests

Run the full test suite from the repository root:

```bash
python -m pytest -q
```

## Running the Tool

Run all twelve DCMA checks directly on a sample Turtle graph:

```bash
python -m graph.audit tests/data/ornek_program.ttl
```

Once the Excel reader, report writer, and CLI modules are integrated on `main`, check a single Excel template or a folder of templates with:

```bash
python -m cli <path-to-file-or-folder>
```

## Input Template

The tool reads one Excel workbook with three sheets: `Project`, `Activities` and `Relationships`, with the 19 required columns listed in [`reader/TEMPLATE.md`](reader/TEMPLATE.md). Headers are matched regardless of case and spacing, and common P6 and MS Project header names are accepted. If a sheet or a required column is missing, or a cell cannot be read, the tool stops, lists every problem with its sheet, row and column, and writes no report.

## Out of Scope

- Schedule recalculation (CPM), Critical Path Test (DCMA Check 12), and Critical Path Length Index (DCMA Check 13)
- Direct parsing of native `.xer`, `.mpp`, or MS Project XML files
- Revision comparison, trend charts, web interface, or database storage
- Modifying or writing back to the contractor's schedule
- Delay analysis and extension-of-time contractual assessment
- Network calls, cloud services, or LLM/AI API integrations (all processing stays local)

## Scope Verification (O4)

Per decision **K-004** in [`docs/rules/07_KARARLAR.md`](docs/rules/07_KARARLAR.md), product code is restricted to `reader/`, `graph/`, `shapes/`, `report/`, `cli/`, and `tests/`. Non-merge commits touching any path outside these six product folders and the agreed management paths are checked with:

```bash
git log origin/main --oneline --no-merges -- . \
  ':(exclude)reader' ':(exclude)graph' ':(exclude)shapes' ':(exclude)report' ':(exclude)cli' ':(exclude)tests' \
  ':(exclude)proposal' ':(exclude)docs' ':(exclude)AGENTS.md' ':(exclude)README.md' \
  ':(exclude).github' ':(exclude)pyproject.toml' ':(exclude).gitignore' ':(exclude).gitattributes' \
  ':(exclude)submission'
```

An empty output confirms **O4 = 0** (no out-of-scope product code on `main`).

## Confidentiality

Real contractor programmes are confidential and are **never** committed to this repository (including screenshots, activity names, company names, or test fixtures). Only synthetic schedules are used in tests and documentation; any anonymised validation file stays outside the repository directory and is deleted after validation.

## Team Rules & AI Tooling

All team conventions, architectural contracts, and workflow rules are documented starting from [`AGENTS.md`](AGENTS.md) and `docs/rules/`.
