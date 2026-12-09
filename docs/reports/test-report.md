# Test report — Schedule Quality Checker

Owner: Mehmet Mert Seyhan (`mehmet`) · Second: Arda Çiftçi (`ardac`) · Task: MMS-6 (P09 Verification)
Tested version: `main` at `66f43d1` (7 December 2026) · Test plan: [`tests/TEST_PLAN.md`](../../tests/TEST_PLAN.md)

All test data in this report is synthetic. No real programme, activity name or company name was used in any
test, measurement or file in the repository (K-007).

## 1. Summary

| Item | Result | Target | Status |
| --- | --- | --- | --- |
| Automated tests (`python -m pytest -q`) | 544 passed, 0 failed, 0 skipped (2 subtests passed) | All pass | Met |
| CI on `main` | [Run 47834525206](https://github.com/aozcan4482/schedule_quality_checker/actions/runs/47834525206): success | Green | Met |
| Stories with a passing acceptance test | 7 of 7 (S1–S7) | ≥ 60% delivered | Met |
| Proposal test scenarios | 4 of 4 pass (Nominal, Rejection, Boundary, Absent) | 4 | Met |
| O1 Seeded defects detected | 680 of 680 (100%), every check 100% | ≥ 95% | Met |
| O2 Template columns read without manual editing | 19 of 19 | 19 | Met |
| O3 Report sheets produced automatically | 3 of 3 (Summary, Findings, Method) | 3 | Met |
| O4 Commits outside the scope areas | 0 | 0 | Met |
| D5 1,000-activity programme | 6.3 s | < 30 s | Met |
| Validation with the planning team | One session on 8 December 2026 with the client's planning team; findings judged correct, no changes requested (`docs/validation/2026-12-08.md`) | One session | Met |

## 2. Test environment and how to repeat

| | |
| --- | --- |
| Local run | Windows 11, Python 3.12.2, rdflib 7.6.0, pySHACL 0.40.2, openpyxl 3.1.5, pytest 9.2.0 |
| CI | GitHub Actions workflow `CI`, runs `python -m pytest -q` (including slow tests) on every push |
| Commit | `66f43d1` (merge of pull request 80), 7 December 2026 |

Commands (repository root, virtual environment active):

```
python -m pytest -q                      # all tests, about 2 minutes
python -m pytest -q -m "not slow"        # without the D5 performance test
python -m tests.synthetic.measure        # O1, 20 seeds x 12 checks, about 7 minutes
python -m tests.test_reader_o2           # O2
```

Result of the full run on 7 December 2026:

```
544 passed, 2 subtests passed in 122.36s (0:02:02)
```

Test count over time (from the test plan): 88 on 29 November (`2a4ff1e`), 492 on 5 December (`aae3c94`),
544 on 7 December (`66f43d1`).

## 3. Stories

Each story's acceptance criterion has at least one passing test whose name contains the story number
(Definition of Done, item 2). Status is taken from `main`, not from open pull requests.

| Story | Acceptance criterion (short) | Tests (file :: function) | Owner | Status |
| --- | --- | --- | --- | --- |
| S1 | A complete template is read; every activity and relationship is read and the counts appear in the report | `test_s1_read_template.py` :: `test_s1_200_activity_template_counts_match`, `test_s1_relationship_order_is_kept`, `test_s1_every_field_is_read_and_cleaned`; `test_mapping.py` :: `test_s1_graph_has_one_activity_node_per_programme_activity`, `test_s1_graph_has_one_relationship_node_per_programme_relationship`; `test_s6_summary_sheet.py` :: `test_s1_summary_shows_project_and_counts`; `test_write_template.py` :: `test_write_template_round_trip` | aysu, eylem, arda, mehmet | Pass |
| S2 | No Predecessor column: the tool stops, names the missing column and writes no report | `test_s2_missing_column.py` :: `test_s2_missing_predecessor_column_is_named`, `test_s2_unreadable_cell_is_reported_with_sheet_row_and_column`, `test_s2_no_partial_project_and_no_file_written`; `test_cli.py` :: `test_s2_names_missing_predecessor_column`; `test_scenarios.py` :: `test_rejection_missing_predecessor_column_writes_no_report` | aysu, esra, mehmet | Pass |
| S3 | An activity without a successor and a link with a negative lag: checks 1 and 2 fail and list exactly these two items | `test_s3.py` :: `test_s3_missing_successor_and_negative_lag_fail_checks_1_and_2`, `test_s3_no_other_check_reports_anything`, `test_s3_each_defect_alone_fails_only_its_own_check` | burak | Pass |
| S4 | An activity with 61 days of total float and one with a Must Finish On constraint: checks 6 and 5 list them with their values | `test_s4.py` :: `test_s4_high_float_and_must_finish_on_constraint`, `test_s4_float_duration_date_resource_and_bei_checks` | ardac | Pass |
| S5 | High float threshold lowered from 44 to 30 days in the rules file: check 6 lists the 35-day activity | `test_s5.py` :: `test_s5_change_threshold_in_rules_file`, `test_s5_change_ratio_threshold_in_rules_file`; `test_s5_checks_1_5.py` (4 tests); `test_report_findings_method.py` :: `test_s5_threshold_from_a_rules_copy_appears_in_method_and_summary`; `test_cli.py` :: `test_s5_cli_passes_custom_rules_and_threshold_to_report`, `test_s5_invalid_rules_exit_without_a_workbook_report` | ardac, burak, arda, esra | Pass |
| S6 | The Summary sheet shows every check with its value, threshold and Pass, Fail or Not Applicable | `test_s6_summary_sheet.py` :: `test_s6_summary_shows_value_threshold_and_result_for_every_check`, `test_s6_summary_marks_checks_11_and_14_not_applicable_without_baseline`, `test_s6_summary_formats_percentages_and_the_index`, `test_s6_write_report_creates_folder_overwrites_and_reopens` | arda | Pass |
| S7 | A folder with three templates: each file gets its own report and one summary table lists all three | `test_s7_folder.py` :: `test_s7_audits_each_file_and_lists_failures` (parametrised: one template with a missing column gives two reports, an error row in the summary and exit code 1) | esra | Pass |

## 4. Proposal test scenarios

All four run in `tests/test_scenarios.py` (MMS-3, pull request 49) and start from an Excel template written by the
synthetic generator: generator → `write_template` → `read_programme` → `audit_programme`.

| Scenario | Expected | Test | Result |
| --- | --- | --- | --- |
| Nominal | Defect-free 200-activity programme: all twelve checks pass, no findings | `test_nominal_200_activities_all_checks_pass` | Pass |
| Rejection | No Predecessor column in Relationships: the tool stops, names the column, writes no report | `test_rejection_missing_predecessor_column_raises_template_error`, `test_rejection_missing_predecessor_column_writes_no_report` (through the command line: exit code 1, no file in the report folder) | Pass |
| Boundary | Total float of exactly 44 working days: no finding for check 6; 45 days: finding | `test_boundary_float_44_no_finding_45_finding` | Pass |
| Absent | Empty Baseline Finish column: checks 11 and 14 are Not Applicable, not Pass | `test_absent_baseline_checks_11_and_14_not_applicable` | Pass |

## 5. Objectives

### O1 — Seeded defects detected (owner: mehmet)

How it is measured: `python -m tests.synthetic.measure` (MMS-5, pull request 32). For each of 20 seeds, a
200-activity synthetic programme is generated with three defects seeded for one check (checks 1–11) and audited
with `graph.audit.audit_programme`. A seeded defect counts as detected when a finding with the expected check and
target ID is in the findings list; this is the list `report.write_report` writes to the Findings sheet, one row per
finding (`test_report_findings_method.py` :: `test_findings_sheet_has_one_row_per_finding_in_audit_order`). Check 14
(BEI) produces no findings by design, so a seeded BEI defect counts as detected when check 14 is Fail for that seed.
Findings on other checks or on targets that were not seeded are counted separately as "Extra".

Result on 7 December 2026 (`66f43d1`):

| Check | Seeded | Found | Rate | Extra |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 60 | 60 | 100% | 0 |
| 2 | 60 | 60 | 100% | 0 |
| 3 | 60 | 60 | 100% | 0 |
| 4 | 60 | 60 | 100% | 0 |
| 5 | 60 | 60 | 100% | 0 |
| 6 | 60 | 60 | 100% | 0 |
| 7 | 60 | 60 | 100% | 0 |
| 8 | 60 | 60 | 100% | 0 |
| 9 | 60 | 60 | 100% | 0 |
| 10 | 60 | 60 | 100% | 0 |
| 11 | 60 | 60 | 100% | 0 |
| 14 | 20 | 20 | 100% | 0 |
| **Total** | **680** | **680** | **100%** | **0** |

Target ≥ 95%: met for every check. No seeded defect caused a finding on another check.

### O2 — Template columns read without manual editing (owner: aysu)

How it is measured: `python -m tests.test_reader_o2` (AYS-4, pull requests 56 and 77). The reader reads templates
written by the generator with the final headers and with the accepted alternative headers; a column counts when it
is read correctly in both and is named in the error message when it is missing.
Result: **19 of 19** required columns (target 19). Details: [`docs/analysis/aysu-o2.md`](../analysis/aysu-o2.md).

### O3 — Report sheets produced automatically (owner: arda)

How it is measured in the tests: `report.write_report` writes the report without manual editing and the workbook is
reopened with openpyxl; `test_report_findings_method.py` :: `test_o3_report_has_the_three_sheets_in_order` checks
the sheets Summary, Findings and Method in this order. Result: **3 of 3** (target 3).
SQC-TODO(arda): add the reference to the O3 measurement in the final proposal if it is recorded elsewhere.

### O4 — Commits outside the scope areas (owner: arda, query: K-004)

How it is measured: the query proposed in K-004 (non-merge commits on `main` that change files outside the
product folders and the management paths):

```
git log origin/main --oneline --no-merges -- . \
  ':(exclude)reader' ':(exclude)graph' ':(exclude)shapes' ':(exclude)report' ':(exclude)cli' ':(exclude)tests' \
  ':(exclude)proposal' ':(exclude)docs' ':(exclude)AGENTS.md' ':(exclude)README.md' \
  ':(exclude).github' ':(exclude)pyproject.toml' ':(exclude).gitignore' ':(exclude).gitattributes'
```

Result on 7 December 2026 (`66f43d1`): empty output, **O4 = 0** (target 0), out of 128 non-merge commits on `main`.
The management paths (`proposal/`, `docs/`, the rules, CI and configuration) are excluded from the query; K-004 is
still open, so the final wording of the measurement is given in the final proposal.

## 6. D5 — Performance

How it is measured: `tests/test_performance.py` :: `test_d5_audit_1000_activities_under_30_seconds`
(`@pytest.mark.slow`, MMS-4). The programme is `generate_programme(1000, seed=0)`; only `audit_programme` is timed
with `time.perf_counter` (generation, reading Excel and writing the report are not included).

| Date | Commit | Activities / relationships | `audit_programme` time | Limit |
| --- | --- | --- | --- | --- |
| 2 Dec 2026 | before ACI-3 | 1,000 / 1,095 | 65.8 s (test marked strict xfail) | 30 s |
| 4 Dec 2026 | after ACI-3 (pull request 33); xfail removed in pull request 44 | 1,000 / 1,095 | about 6 s | 30 s |
| 7 Dec 2026 | `66f43d1` | 1,000 / 1,095 | **6.3 s** | 30 s |

The test also runs in CI on every push.

## 7. Validation with the planning team

One validation session was held on 8 December 2026 over Microsoft Teams (about 1.5 hours) with the client's
technical office engineer, civil engineer and architect. The tool ran on an anonymised past programme of about
1,000 rows with a baseline, so all twelve checks applied. Every feature was tried: single file, the three report
sheets, a threshold change with `--shapes`, and folder mode, following the user guide. The planning team judged
the findings correct, found no missed problems and requested no changes, so no issues were opened. Details:
`docs/validation/2026-12-08.md`.

**Disposal (P14, MMS-7).** Confirmed with Arda Özcan: the anonymised programme and all reports produced from it
were deleted from his computer after the session on 8 December 2026, and the programme was never added to the
repository.

## 8. Known limitations

1. **Synthetic data only.** O1, D5 and the four scenarios use programmes from the synthetic generator. They show
   that each seeded defect is found; they do not show how often real programmes contain defects the generator does
   not model. The only real-world check is the validation session (section 7).
2. **One finding does not always fail a check.** Checks with a ratio threshold above 0% (1, 3, 5, 6, 8, 11 at 5%;
   4 at FS ≥ 90%) can list a finding and still pass on a large programme. O1 is measured on findings, not on the
   Pass/Fail result.
3. **Check 14 (BEI) has no findings.** It produces only a value and a result; its O1 rate is measured per seed
   (Fail or not), not per finding.
4. **Values are used as exported.** The tool does not recalculate dates or float (no CPM). Checks 12 (critical path
   test) and 13 (critical path length index) are out of scope. Wrong exported values give wrong results.
5. **Input format.** Only the three-sheet Excel template is read; XER, MPP and MS Project XML are not. Durations,
   total float and lag are working days; hours, calendar days, weeks and months are reported as unreadable cells
   (K-005).
6. **D5 timing scope.** The 6.3 s covers `audit_programme` only, measured on one developer computer. Reading the
   workbook and writing the report add time that is not part of the D5 measurement.
7. **Not every test opens the report in Excel.** Report tests reopen the file with openpyxl. Opening a sample report
   in Excel is part of the `v1.0.0` release (Definition of Done, item 3).

## 9. Links

- Test plan: [`tests/TEST_PLAN.md`](../../tests/TEST_PLAN.md)
- Generator design and seeded defects: [`tests/synthetic/DESIGN.md`](../../tests/synthetic/DESIGN.md)
- O2 details: [`docs/analysis/aysu-o2.md`](../analysis/aysu-o2.md)
- CI run for `66f43d1`: https://github.com/aozcan4482/schedule_quality_checker/actions/runs/47834525206
- Release: `v1.0.0` (SQC-TODO(ardac): link this report from the release notes)
