# S7 delivery status and evidence

**Status:** Delivered on `main`.

**Acceptance criterion:** Run the audit on a folder containing three valid Excel programmes. Each programme gets its own audit report, and one summary workbook lists all three programmes.

## Verification

Verified on `main` at commit `179b53d` on 7 December 2026 using synthetic workbooks. The folder command is `python -m cli <folder>`.

| Case | Verified result |
| --- | --- |
| Three valid workbooks | The CLI writes three `<name>_audit.xlsx` reports and a `folder_summary.xlsx` with three rows in filename order. It skips Excel lock files and exits with code `0`. |
| One workbook with a missing required column | The CLI writes reports for the two valid workbooks. The summary lists all three inputs and records the missing column in the error row. The CLI exits with code `1`. |
| One unreadable workbook | The CLI continues with the other two workbooks and records the unreadable input in the summary. The CLI exits with code `1`. |

The [S7 acceptance test](../../tests/test_s7_folder.py) runs all three cases through the CLI, reads the resulting summary workbook, and checks the output files. The valid case uses the default `audit_reports` directory. The error cases specify `--out` and `--workers 1`.

The CLI, S7 folder, and scenario suites passed together: **20 tests and 2 subtests**. The full suite (`python -m pytest -q`) passed **544 tests and 2 subtests**.

```text
python -m pytest -q tests/test_cli.py tests/test_s7_folder.py tests/test_scenarios.py
```

## Pull requests

- Folder auditing, individual reports, and the folder summary. [PR #55](https://github.com/aozcan4482/schedule_quality_checker/pull/55)
- Production Excel report writer, configurable workers, and custom rules. [PR #67](https://github.com/aozcan4482/schedule_quality_checker/pull/67)
- CLI help for folder usage, report paths, and exit codes. [PR #84](https://github.com/aozcan4482/schedule_quality_checker/pull/84)

## Text for the final proposal

Delivered. A single command audits all Excel programmes in a folder. With three valid workbooks, the CLI writes three individual audit reports and a summary workbook listing all three inputs. If one workbook cannot be read, the other two still receive reports, and the summary identifies the failed workbook and its error. Evidence: https://github.com/aozcan4482/schedule_quality_checker/pull/55
