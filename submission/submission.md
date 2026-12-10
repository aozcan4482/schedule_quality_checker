# Schedule quality checker for construction programmes using DCMA checks and SHACL rules

SEN0414 Advanced Programming · 2026-2027 Fall · Final submission · Method: BRSF software-development profile · Self-assessed grade 100/100

## Team, roles and work distribution

| Member | Student number | E-mail | Administrative roles | Development roles | Planned share |
| --- | --- | --- | --- | --- | --- |
| Arda Özcan | 2200004482 | 2200004482@stu.iku.edu.tr | Team lead, Customer liaison | Requirements analyst, Back-end developer | 16% |
| Aysu Akdüzen | 2200004962 | 2200004962@stu.iku.edu.tr | Documentation lead | Back-end developer, Data engineer | 14% |
| Esra Kaya | 2200004278 | 2200004278@stu.iku.edu.tr | Work-log steward | Back-end developer | 14% |
| Eylem Sarıbal | 2000003742 | 2000003742@stu.iku.edu.tr | Quality lead | Knowledge engineer, Architect | 14% |
| Burak Sami Şirin | 2200004655 | 2200004655@stu.iku.edu.tr | Process facilitator | Knowledge engineer | 14% |
| Arda Çiftçi | 2300005868 | 2300005868@stu.iku.edu.tr | Repository and release manager | Knowledge engineer, Back-end developer | 14% |
| Mehmet Mert Seyhan | 2300007247 | 2300007247@stu.iku.edu.tr | Quality lead | Test engineer | 14% |

### Modules and features

| Module or feature | Kind | What it does | Delivers epic | Responsible member | Second member |
| --- | --- | --- | --- | --- | --- |
| Template reader | Module | Reads the three-sheet Excel template with openpyxl, checks the required columns and cleans values with regular expressions | Read the programme reliably | Aysu Akdüzen · 2200004962 | Esra Kaya · 2200004278 |
| Programme vocabulary and RDF mapping | Module | The small vocabulary for project, activity and relationship, and the mapping from template rows to RDF | Read the programme reliably | Eylem Sarıbal · 2000003742 | Burak Sami Şirin · 2200004655 |
| Logic and constraint shapes (checks 1-5) | Module | SHACL shapes for missing logic, leads, lags, relationship types and hard constraints, with their ratios | Check the programme against the DCMA rules | Burak Sami Şirin · 2200004655 | Eylem Sarıbal · 2000003742 |
| Float, date and resource shapes (checks 6-11, BEI) | Module | SHACL shapes for high and negative float, long durations, invalid dates, resources and missed activities, and the SPARQL query for the baseline execution index | Check the programme against the DCMA rules | Arda Çiftçi · 2300005868 | Burak Sami Şirin · 2200004655 |
| Excel audit report | Feature | The summary, findings and method sheets written with openpyxl, in the form the planning team asked for | Report the findings to the planning engineer | Arda Özcan · 2200004482 | Aysu Akdüzen · 2200004962 |
| Command line and folder mode | Feature | The command that checks one file or a whole folder, with pathlib and a thread pool, and the folder summary table | Report the findings to the planning engineer | Esra Kaya · 2200004278 | Arda Özcan · 2200004482 |
| Synthetic programmes and tests | Module | The generator of synthetic programmes with seeded defects and the pytest case for every story | Check the programme against the DCMA rules | Mehmet Mert Seyhan · 2300007247 | Arda Çiftçi · 2300005868 |

### Process leads

- Mission analysis: Arda Özcan
- Stakeholder needs and requirements: Arda Özcan
- System/software requirements definition: Aysu Akdüzen
- Architecture definition: Eylem Sarıbal
- Design definition: Eylem Sarıbal
- System analysis: Burak Sami Şirin
- Implementation: Esra Kaya
- Integration: Arda Çiftçi
- Verification: Mehmet Mert Seyhan
- Transition: Arda Çiftçi
- Validation: Arda Özcan
- Operation: Esra Kaya
- Maintenance: Arda Çiftçi
- Disposal: Mehmet Mert Seyhan

### Work log

108 entries; chain intact; head fingerprint c5f5f4d4fb7eb65aa481c8ddf8c4d4f862ed475375d22ae44f763885eeb745e1.

| No. | Time (UTC) | Member | Process | Hours | What | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2026-10-16 11:50 | Arda Özcan | Stakeholder needs and requirements | 2 | Met Kemal Okumuş and the technical office team at the firm’s office on 12 October to discuss how contractor programmes are reviewed |  |
| 2 | 2026-10-16 11:51 | Arda Özcan | Mission analysis | 2 | Compared candidate project ideas, chose the schedule quality checker and wrote the scope document |  |
| 3 | 2026-10-16 11:51 | Aysu Akdüzen | System/software requirements definition | 2 | Entered the proposal into the Workbench and checked every section against the grades page |  |
| 4 | 2026-10-16 11:52 | Aysu Akdüzen | Implementation | 1.5 | Listed the columns of the Excel template the reader will accept |  |
| 5 | 2026-10-16 11:52 | Esra Kaya | System/software requirements definition | 1.5 | Reviewed the stories and their acceptance criteria in the proposal |  |
| 6 | 2026-10-16 11:53 | Esra Kaya | Implementation | 1.5 | Studied pathlib and ThreadPoolExecutor for the folder mode of the command-line tool |  |
| 7 | 2026-10-16 11:53 | Eylem Sarıbal | Architecture definition | 1.5 | Reviewed the architecture: reader, mapper, validator and report writer |  |
| 8 | 2026-10-16 11:53 | Eylem Sarıbal | Design definition | 1.5 | Drafted the first classes of the programme vocabulary |  |
| 9 | 2026-10-16 11:54 | Burak Sami Şirin | System analysis | 1.5 | Read the DCMA 14-point descriptions and summarised checks 1 to 5 |  |
| 10 | 2026-10-16 11:54 | Burak Sami Şirin | Design definition | 1.5 | Wrote a first SHACL shape example for activities without a predecessor |  |
| 11 | 2026-10-16 11:54 | Arda Çiftçi | System analysis | 1.5 | Summarised checks 6 to 11 and the BEI from the DCMA sources |  |
| 12 | 2026-10-16 11:55 | Arda Çiftçi | Transition | 1.5 | Accepted the repository invitation and wrote the README with setup steps |  |
| 13 | 2026-10-16 11:55 | Mehmet Mert Seyhan | Verification | 1.5 | Listed a test case for each of the seven stories |  |
| 14 | 2026-10-16 11:56 | Mehmet Mert Seyhan | System analysis | 1.5 | Outlined the synthetic programme generator and the defects it will seed |  |
| 15 | 2026-11-28 11:18 | Burak Sami Şirin | Integration | 1.5 | Prepared the pull request that brings the S3 acceptance test to main and checked it against the team rules | https://github.com/aozcan4482/schedule_quality_checker/pull/3 |
| 16 | 2026-11-29 17:02 | Aysu Akdüzen | Implementation | 1 | Work done on 28 Nov, entered late with the work-log steward's approval: set up the development environment and wrote the template column definitions and value cleaning rules with their tests | https://github.com/aozcan4482/schedule_quality_checker/pull/6 |
| 17 | 2026-11-29 17:03 | Aysu Akdüzen | System/software requirements definition | 1 | Wrote the reader template specification: 19 required columns, accepted header spellings and value formats, open questions for the client | https://github.com/aozcan4482/schedule_quality_checker/pull/5 |
| 18 | 2026-11-29 17:04 | Aysu Akdüzen | System/software requirements definition | 0.25 | Output of entry 4 was never committed; the template column list was redone and delivered in PR #5 | https://github.com/aozcan4482/schedule_quality_checker/pull/5 |
| 19 | 2026-11-29 17:04 | Aysu Akdüzen | Implementation | 0.5 | Brought the template column and value cleaning branch up to date with main and completed the AYS-1 acceptance criteria | https://github.com/aozcan4482/schedule_quality_checker/pull/6 |
| 20 | 2026-11-30 16:16 | Aysu Akdüzen | Implementation | 1 | Wrote read_programme with missing column and unreadable cell errors, and the S1 and S2 acceptance tests | https://github.com/aozcan4482/schedule_quality_checker/pull/16 |
| 21 | 2026-11-30 16:21 | Aysu Akdüzen | Transition | 0.5 | Reviewed the README as documentation lead: merge order, setup command and a proposed input template section | https://github.com/aozcan4482/schedule_quality_checker/pull/11 |
| 22 | 2026-11-30 16:39 | Mehmet Mert Seyhan | System analysis | 1 | Designed the synthetic programme generator: clean programme rules, seeding rules for checks 1-11  and 14, independence rules, checked with a prototype | https://github.com/aozcan4482/schedule_quality_checker/pull/15 |
| 23 | 2026-11-30 16:40 | Mehmet Mert Seyhan | System analysis | 0.25 | Output of entry 14 was not done; the generator outline was redone as a full design and delivered in pull request 15 | https://github.com/aozcan4482/schedule_quality_checker/pull/15 |
| 24 | 2026-12-01 08:41 | Burak Sami Şirin | Verification | 0.75 | Reviewed pull request 9 on 29 November, ran its tests with main and checked that the new S4 test catches broken rules | https://github.com/aozcan4482/schedule_quality_checker/pull/9 |
| 25 | 2026-12-01 08:42 | Burak Sami Şirin | Verification | 0.5 | Added the S5 acceptance test on 29 November that changes the check 1 and check 3 thresholds in a copy of the rules file | https://github.com/aozcan4482/schedule_quality_checker/pull/12 |
| 26 | 2026-12-01 08:44 | Burak Sami Şirin | Implementation | 1 | Made the audit stop with a clear error for missing or broken rules files and added tests, on 29 November | https://github.com/aozcan4482/schedule_quality_checker/pull/14 |
| 27 | 2026-12-01 08:45 | Burak Sami Şirin | Verification | 1 | Reviewed pull request 19 on 30 November and compared the architecture document with the code on main | https://github.com/aozcan4482/schedule_quality_checker/pull/19 |
| 28 | 2026-12-01 08:56 | Burak Sami Şirin | Verification | 0.25 | Reviewed pull request 20, ran its tests merged with main and checked the vocabulary value types against the data | https://github.com/aozcan4482/schedule_quality_checker/pull/20 |
| 29 | 2026-12-01 15:08 | Esra Kaya | System/software requirements definition | 1 | Reviewed the S1–S7 acceptance criteria and documented open questions, test cases, and test owners. | https://github.com/aozcan4482/schedule_quality_checker/pull/7 |
| 30 | 2026-12-01 15:09 | Esra Kaya | System/software requirements definition | 0.25 | Entry 5 had no deliverable in the repository. The S1–S7 review was documented in entry 29 and delivered in PR #7. | https://github.com/aozcan4482/schedule_quality_checker/pull/7 |
| 31 | 2026-12-01 16:10 | Eylem Sarıbal | Architecture definition | 1 | Reviewed the architecture against the code on main and wrote graph/ARCHITECTURE.md: components and owners, data flow, boundary contracts, class model differences and open risks | https://github.com/aozcan4482/schedule_quality_checker/pull/19 |
| 32 | 2026-12-01 16:11 | Eylem Sarıbal | Architecture definition | 0.25 | The architecture review of entry 7 was not done; it was done and delivered in entry 31 | https://github.com/aozcan4482/schedule_quality_checker/pull/19 |
| 33 | 2026-12-01 16:18 | Eylem Sarıbal | Design definition | 1 | Described the programme vocabulary in RDFS in graph/schedule.ttl and added tests that it matches graph/vocabulary.py and stays safe under RDFS inference | https://github.com/aozcan4482/schedule_quality_checker/pull/20 |
| 34 | 2026-12-01 16:19 | Eylem Sarıbal | Design definition | 0.25 | The vocabulary draft of entry 8 was not done; it was done and delivered in entry 33 | https://github.com/aozcan4482/schedule_quality_checker/pull/20 |
| 35 | 2026-12-02 11:09 | Eylem Sarıbal | Verification | 1 | Wrote the mapping tests: every activity field goes to its property and datatype, empty fields write no triple, K-002 types, relationship order, and mapper values match the vocabulary ranges | https://github.com/aozcan4482/schedule_quality_checker/pull/29 |
| 36 | 2026-12-02 15:59 | Eylem Sarıbal | Verification | 1 | Added the S1 graph-side test: a 200-activity synthetic programme written to Excel and read back maps to one activity and one relationship node per row, in order | https://github.com/aozcan4482/schedule_quality_checker/pull/36 |
| 37 | 2026-12-02 19:48 | Aysu Akdüzen | Implementation | 1.5 | Added the empty template generator (python -m reader.make_template) with its tests and updated the handover note | https://github.com/aozcan4482/schedule_quality_checker/pull/38 |
| 38 | 2026-12-04 08:30 | Arda Çiftçi | Implementation | 2 | Optimized Check 9 and Check 11 SHACL targets and disabled unused RDFS inference to meet the D5 performance target under 30 seconds (ACI-3) | https://github.com/aozcan4482/schedule_quality_checker/pull/33 |
| 39 | 2026-12-04 08:31 | Arda Çiftçi | Integration | 1.5 | Reviewed and merged approved team pull requests into main including the D5 performance test update and CLI workbook validation | https://github.com/aozcan4482/schedule_quality_checker/pull/44 |
| 40 | 2026-12-04 08:53 | Arda Çiftçi | Implementation | 2.5 | On 8-15 November, implemented Checks 6-11 SHACL shapes, SPARQL metrics, BEI query, validator, and Stories S4-S5 pytest suites | https://github.com/aozcan4482/schedule_quality_checker/pull/2 |
| 41 | 2026-12-04 08:53 | Arda Çiftçi | Implementation | 1.5 | On 26-29 November, fixed Check 9 in-progress start date, Check 11/BEI LOE and Summary filters, and added S4 Check 5 acceptance test | https://github.com/aozcan4482/schedule_quality_checker/pull/9 |
| 42 | 2026-12-04 08:53 | Arda Çiftçi | Transition | 2 | On 29-30 November, configured pyproject.toml, .gitignore (ACI-0), GitHub Actions CI workflow, and pull request template (ACI-1) | https://github.com/aozcan4482/schedule_quality_checker/pull/21 |
| 43 | 2026-12-04 10:01 | Esra Kaya | Implementation | 1.5 | Implemented single-workbook auditing in the CLI, added the --out option, and tested temporary report output and missing-column handling. | https://github.com/aozcan4482/schedule_quality_checker/pull/40 |
| 44 | 2026-12-04 20:25 | Mehmet Mert Seyhan | Verification | 1.5 | Wrote the test plan mapping the S1–S7 stories and their scenarios to tests | https://github.com/aozcan4482/schedule_quality_checker/pull/8 |
| 45 | 2026-12-04 20:25 | Mehmet Mert Seyhan | Verification | 0.25 | Entry 13 had no deliverable in the repository; the test plan was done and delivered in entry 44 (pull request 8) | https://github.com/aozcan4482/schedule_quality_checker/pull/8 |
| 46 | 2026-12-04 20:26 | Mehmet Mert Seyhan | Implementation | 2 | Implemented the synthetic programme generator with seeded defects for checks 1–11 and 14 | https://github.com/aozcan4482/schedule_quality_checker/pull/27 |
| 47 | 2026-12-04 20:26 | Mehmet Mert Seyhan | Verification | 1 | Added the D5 performance test for a 1,000-activity programme; measured 65.8 s and marked it strict xfail until the performance fix | https://github.com/aozcan4482/schedule_quality_checker/pull/28 |
| 48 | 2026-12-05 09:40 | Eylem Sarıbal | Architecture definition | 0.5 | Brought graph/ARCHITECTURE.md up to date with main: component status, the performance risk closed at 3.2 s, and the status of the other risks and follow-up work | https://github.com/aozcan4482/schedule_quality_checker/pull/51 |
| 49 | 2026-12-05 14:28 | Burak Sami Şirin | Implementation | 1 | Changed the checks 1 to 5 tests to canonical values and removed the unused day limit fallback in the audit | https://github.com/aozcan4482/schedule_quality_checker/pull/25 |
| 50 | 2026-12-05 14:28 | Burak Sami Şirin | Verification | 1.5 | Reviewed pull request 33, compared the audit results of main and the branch on 52 programmes and measured the checks 1 to 5 validation time | https://github.com/aozcan4482/schedule_quality_checker/pull/33 |
| 51 | 2026-12-05 14:29 | Burak Sami Şirin | Verification | 0.75 | Added a slow test that keeps the checks 1 to 5 validation of 1,000 activities under ten seconds | https://github.com/aozcan4482/schedule_quality_checker/pull/34 |
| 52 | 2026-12-05 14:29 | Burak Sami Şirin | Verification | 1.5 | Added three end-to-end scenarios that write a synthetic programme to Excel, read it back and check that each check finds its seeded defects | https://github.com/aozcan4482/schedule_quality_checker/pull/35 |
| 53 | 2026-12-05 14:56 | Burak Sami Şirin | Verification | 0.5 | On 3 December, reviewed pull request 36, ran the full test suite merged with main and checked the graph counts for the 200-activity programme | https://github.com/aozcan4482/schedule_quality_checker/pull/36 |
| 54 | 2026-12-05 14:56 | Burak Sami Şirin | Verification | 0.5 | On 3 December, reviewed pull request 41 and compared the module guide's ownership table and check definitions with the architecture rules and the shapes | https://github.com/aozcan4482/schedule_quality_checker/pull/41 |
| 55 | 2026-12-05 14:57 | Burak Sami Şirin | Verification | 0.25 | On 4 December, reviewed pull request 42 on the namespace decision and confirmed the checks 1 to 5 tests stay green on main after the performance fix | https://github.com/aozcan4482/schedule_quality_checker/pull/42 |
| 56 | 2026-12-05 14:57 | Burak Sami Şirin | Verification | 0.5 | On 4 December, reviewed the updated module guide in pull request 41 and checked the work-log pull requests 46 and 47 against the hash chain on main | https://github.com/aozcan4482/schedule_quality_checker/pull/41 |
| 57 | 2026-12-05 15:16 | Burak Sami Şirin | Verification | 0.5 | On 5 December, reviewed pull request 51 and checked the architecture document's component status and risks against the code and tests on main | https://github.com/aozcan4482/schedule_quality_checker/pull/51 |
| 58 | 2026-12-05 15:17 | Burak Sami Şirin | Verification | 0.75 | On 5 December, wrote the delivery status and evidence for S3 and the checks 1 to 5 part of S5, citing the acceptance tests and their results on main | https://github.com/aozcan4482/schedule_quality_checker/pull/54 |
| 59 | 2026-12-05 15:41 | Esra Kaya | Verification | 0.5 | Performed the weekly work-log integrity check on 4 December. |  |
| 60 | 2026-12-05 16:07 | Aysu Akdüzen | Verification | 1 | Measured objective O2: 19 of 19 required template columns are read back and reported when missing, with the method note | https://github.com/aozcan4482/schedule_quality_checker/pull/56 |
| 61 | 2026-12-05 16:27 | Aysu Akdüzen | System/software requirements definition | 2 | Wrote the Turkish user guide: exporting from P6 and MS Project, running the tool, error messages, reading the report and changing thresholds | https://github.com/aozcan4482/schedule_quality_checker/pull/60 |
| 62 | 2026-12-05 16:41 | Esra Kaya | Implementation | 1 | Implemented and tested CLI folder auditing, including individual Excel reports, a folder summary, and per-file error handling. | https://github.com/aozcan4482/schedule_quality_checker/pull/55 |
| 63 | 2026-12-05 19:21 | Eylem Sarıbal | Architecture definition | 0.5 | Wrote the final proposal's class, data, interface and interaction models from the code into graph/ARCHITECTURE.md, with a component diagram | https://github.com/aozcan4482/schedule_quality_checker/pull/51 |
| 64 | 2026-12-06 15:15 | Esra Kaya | Implementation | 1 | Added and tested the --shapes and --workers CLI options, including error handling for invalid rule files. | https://github.com/aozcan4482/schedule_quality_checker/pull/67 |
| 65 | 2026-12-06 15:17 | Esra Kaya | Implementation | 0.25 | Connected the CLI to the real Excel report writer, removed the temporary writer, and ran the full test suite. | https://github.com/aozcan4482/schedule_quality_checker/pull/67 |
| 66 | 2026-12-06 15:47 | Eylem Sarıbal | Architecture definition | 0.5 | Checked graph/ARCHITECTURE.md against main after the report writer and folder mode were merged: component status, folder-mode concurrency risk, and the final proposal models | https://github.com/aozcan4482/schedule_quality_checker/pull/72 |
| 67 | 2026-12-06 16:26 | Aysu Akdüzen | System/software requirements definition | 0.5 | Checked the user guide against the merged report writer, folder mode and the --shapes option in PR #67, and corrected the folder mode note and the result values | https://github.com/aozcan4482/schedule_quality_checker/pull/60 |
| 68 | 2026-12-06 16:26 | Aysu Akdüzen | Verification | 1 | Reviewed the English of the report and rule file texts as documentation lead and wrote seven suggestions for their owners | https://github.com/aozcan4482/schedule_quality_checker/pull/71 |
| 69 | 2026-12-06 16:27 | Aysu Akdüzen | Mission analysis | 1 | Made the template headers final after the client's approval (K-005) and recorded the approved behaviour for each question | https://github.com/aozcan4482/schedule_quality_checker/pull/76 |
| 70 | 2026-12-06 16:27 | Aysu Akdüzen | Verification | 1 | Re-ran the O2 measurement after the client's header approval: 19 of 19 required columns | https://github.com/aozcan4482/schedule_quality_checker/pull/77 |
| 71 | 2026-12-06 16:44 | Aysu Akdüzen | System/software requirements definition | 0.5 | Applied Esra's CLI review notes to the user guide: folder workers and the K-012 rules file behaviour | https://github.com/aozcan4482/schedule_quality_checker/pull/60 |
| 72 | 2026-12-06 16:45 | Aysu Akdüzen | Implementation | 0.5 | Fixed the reader for corrupt .xlsx files: a clear template error instead of a traceback, with three S2 tests | https://github.com/aozcan4482/schedule_quality_checker/pull/79 |
| 73 | 2026-12-06 17:26 | Arda Çiftçi | Transition | 1 | On 30 November, wrote README.md with setup steps, module ownership, usage instructions, and confidentiality rules (ACI-R1) | https://github.com/aozcan4482/schedule_quality_checker/pull/11 |
| 74 | 2026-12-06 17:26 | Arda Çiftçi | Transition | 0.25 | Output of entry 12 was never committed; README.md with setup steps was redone and delivered in entry 73 | https://github.com/aozcan4482/schedule_quality_checker/pull/11 |
| 75 | 2026-12-06 17:26 | Arda Çiftçi | Maintenance | 1 | Aligned graph/GUIDE_TR_EN.md (TR and EN) with module ownership in 02_MIMARI_SOZLESMELER.md and decision K-002 (ACI-5) | https://github.com/aozcan4482/schedule_quality_checker/pull/41 |
| 76 | 2026-12-06 17:26 | Arda Çiftçi | Integration | 1.5 | Completed Phase 2 integration verification (0 stubs, 0 O4 violations, 541 tests passing), merged approved PRs, and published v0.9.0 pre-release (ACI-2, ACI-4) | https://github.com/aozcan4482/schedule_quality_checker/releases/tag/v0.9.0 |
| 77 | 2026-12-06 18:27 | Burak Sami Şirin | Verification | 0.5 | On 6 December, reviewed pull request 72 and checked the architecture document's folder-mode, report writer and K-012 statements against the code on main | https://github.com/aozcan4482/schedule_quality_checker/pull/72 |
| 78 | 2026-12-06 18:28 | Burak Sami Şirin | Verification | 0.5 | On 6 December, reviewed pull request 71, checked the quoted check names and messages in both rules files and answered for checks 1 to 5 | https://github.com/aozcan4482/schedule_quality_checker/pull/71 |
| 79 | 2026-12-06 18:30 | Burak Sami Şirin | Maintenance | 0.25 | On 6 December, updated the handover note with the entered work-log entries 49 to 58 and the new 9 December deadline | https://github.com/aozcan4482/schedule_quality_checker/pull/69 |
| 80 | 2026-12-06 20:36 | Arda Özcan | Mission analysis | 2.5 | Reviewed the repository and the team chat to set the project status, moved the team rule set into the repository and updated it to version 1.1 for the 9 December deadline | https://github.com/aozcan4482/schedule_quality_checker/pull/64 |
| 81 | 2026-12-06 20:37 | Arda Özcan | Implementation | 3.5 | Wrote the Excel report writer with the Summary sheet: value, threshold and result per check, project counts, and its acceptance tests | https://github.com/aozcan4482/schedule_quality_checker/pull/66 |
| 82 | 2026-12-06 20:37 | Arda Özcan | Implementation | 3 | Added the Findings and Method sheets to the Excel report: one row per finding traced to its activity or relationship, and each rule's threshold and counting rule read from the rules files | https://github.com/aozcan4482/schedule_quality_checker/pull/68 |
| 83 | 2026-12-06 20:38 | Arda Özcan | Verification | 1 | Verified the report writer: ran the full test suite (533 passed) and a parallel folder-mode run of audit and report writing with no errors | https://github.com/aozcan4482/schedule_quality_checker/pull/68 |
| 84 | 2026-12-06 20:49 | Arda Özcan | Stakeholder needs and requirements | 1 | Confirmed the template headers, duration units and report language with the client's planning lead, recorded decisions K-005 and K-006, and agreed the validation session for 8 December | https://github.com/aozcan4482/schedule_quality_checker/pull/74 |
| 85 | 2026-12-06 20:49 | Arda Özcan | Stakeholder needs and requirements | 1 | Wrote up the notes of the 12 October client meeting from the meeting notebook: how programmes are reviewed today, report requirements and template agreements | https://github.com/aozcan4482/schedule_quality_checker/pull/75 |
| 86 | 2026-12-06 20:50 | Arda Özcan | Stakeholder needs and requirements | 0.5 | Output of entry 1 was never committed; the notes of the 12 October client meeting were written up from the meeting notebook and delivered in entry 85 | https://github.com/aozcan4482/schedule_quality_checker/pull/75 |
| 87 | 2026-12-07 14:27 | Aysu Akdüzen | System/software requirements definition | 1 | Compared the user guide with Esra's CLI help text and added the exit code and help notes; updated the handover note | https://github.com/aozcan4482/schedule_quality_checker/pull/85 |
| 88 | 2026-12-07 14:46 | Mehmet Mert Seyhan | Implementation | 1.5 | Added write_template so a generated programme can be written to the three-sheet Excel template | https://github.com/aozcan4482/schedule_quality_checker/pull/31 |
| 89 | 2026-12-07 14:49 | Mehmet Mert Seyhan | Verification | 1.5 | Added the O1 measurement that reports, for each check, how many seeded defects appear in the findings over 20 seeds | https://github.com/aozcan4482/schedule_quality_checker/pull/32 |
| 90 | 2026-12-07 14:49 | Mehmet Mert Seyhan | Integration | 0.5 | Reviewed pull request 36 (S1 graph-side count test) and suggested asserting that the generator produced relationships | https://github.com/aozcan4482/schedule_quality_checker/pull/36 |
| 91 | 2026-12-07 14:49 | Mehmet Mert Seyhan | Verification | 0.25 | Removed the strict xfail from the D5 performance test after the performance fix brought it to about 6 s | https://github.com/aozcan4482/schedule_quality_checker/pull/44 |
| 92 | 2026-12-07 15:02 | Esra Kaya | Operation | 1 | Updated the CLI help with usage examples, report locations, and exit codes, ran the full test suite, and shared the guide text with Aysu in PR #84. | https://github.com/aozcan4482/schedule_quality_checker/pull/84 |
| 93 | 2026-12-07 15:06 | Esra Kaya | Verification | 0.5 | Reviewed and approved the CLI guide update in PR #85, and verified that the new Work Log entry in PR #86 links to the previous record. | https://github.com/aozcan4482/schedule_quality_checker/pull/85 |
| 94 | 2026-12-07 17:58 | Esra Kaya | Verification | 0.5 | Prepared the S7 delivery evidence, documented the folder-mode acceptance results and supporting PRs, and opened PR #91. | https://github.com/aozcan4482/schedule_quality_checker/pull/91 |
| 95 | 2026-12-07 18:30 | Esra Kaya | Verification | 1 | Checked the Work Log chain in Proposal Workbench and reviewed record coverage for the team. | https://github.com/aozcan4482/schedule_quality_checker/pull/89 |
| 96 | 2026-12-08 14:35 | Aysu Akdüzen | System/software requirements definition | 1 | Closed the user guide task after the validation session with the planning team and updated the handover note | https://github.com/aozcan4482/schedule_quality_checker/pull/93 |
| 97 | 2026-12-08 15:57 | Burak Sami Şirin | Verification | 0.5 | On 8 December, reviewed pull request 90 and ran the S4 and S5 tests it cites on main to confirm the reported results | https://github.com/aozcan4482/schedule_quality_checker/pull/90 |
| 98 | 2026-12-08 15:57 | Burak Sami Şirin | Verification | 0.5 | On 8 December, reviewed pull request 91 and checked the S7 folder-mode evidence against the acceptance test and its results on main | https://github.com/aozcan4482/schedule_quality_checker/pull/91 |
| 99 | 2026-12-08 15:58 | Burak Sami Şirin | Verification | 0.5 | On 8 December, reviewed pull request 95, ran the full test suite on its branch and checked the new check 11 message against its query | https://github.com/aozcan4482/schedule_quality_checker/pull/95 |
| 100 | 2026-12-09 11:32 | Arda Özcan | Validation | 1 | Wrote up the 8 December validation session with the client's planning team and drafted the lessons learned for the final proposal | https://github.com/aozcan4482/schedule_quality_checker/pull/98 |
| 101 | 2026-12-09 11:32 | Arda Özcan | Mission analysis | 1 | Management work: closed decision K-004 with the O4 query, reviewed and merged Arda Çiftçi's README query (pull request 99), updated the rule set to 1.3 and planned the final submission with the team | https://github.com/aozcan4482/schedule_quality_checker/pull/97 |
| 102 | 2026-12-09 11:33 | Arda Özcan | Mission analysis | 0.5 | Wrote the project selection and scope document: candidate ideas, comparison criteria, scope areas and exclusions | https://github.com/aozcan4482/schedule_quality_checker/pull/100 |
| 103 | 2026-12-09 11:34 | Arda Özcan | Mission analysis | 0.5 | Output of entry 2 was never committed; the scope document was written and delivered in entry 102 | https://github.com/aozcan4482/schedule_quality_checker/pull/100 |
| 104 | 2026-12-09 11:47 | Arda Özcan | Validation | 2 | Work done on 8 December and entered a day late: prepared and held the validation session with the client's planning team, ran the tool on an anonymised past programme, reviewed the findings with them and deleted the programme afterwards | https://github.com/aozcan4482/schedule_quality_checker/pull/98 |
| 105 | 2026-12-09 14:25 | Aysu Akdüzen | Verification | 1 | Final English read of the test report as documentation lead and corrected the validation evidence link of AYS-5, reviewed the English of the final proposal. | https://github.com/aozcan4482/schedule_quality_checker/pull/103 |
| 106 | 2026-12-09 15:24 | Arda Çiftçi | Transition | 1.5 | Prepared S4-S5 story evidence (PR #90), aligned Check 6-11 English messages (PR #95), added K-004 O4 query to README (PR #99), verified 544 passing tests and O4 = 0, and published final v1.0.0 release with synthetic sample Excel report (ACI-4) | https://github.com/aozcan4482/schedule_quality_checker/releases/tag/v1.0.0 |
| 107 | 2026-12-10 10:45 | Eylem Sarıbal | Verification | 1 | Reviewed pull requests 14, 28, 34 and 35, including running the D5 performance test on an M4 laptop for 28; work done 30 Nov-2 Dec, logged on 10 Dec | https://github.com/aozcan4482/schedule_quality_checker/pull/28 |
| 108 | 2026-12-10 10:46 | Eylem Sarıbal | Architecture definition | 1 | Architect approval of the contract changes in rule sets 1.1 and 1.2 (pull requests 64 and 74) and the CLI options update of graph/ARCHITECTURE.md (pull request 80); work done 6 Dec, logged on 10 Dec | https://github.com/aozcan4482/schedule_quality_checker/pull/64 |

## 1. Mission

### Customer

| Customer (organisation or role) | Contact person or role | How and when you reached them | Relation | What they get from it |
| --- | --- | --- | --- | --- |
| Construction project management firm, planning and project controls team | Entegre Project Management: Kemal Okumuş, M.Sc. Civil Engineer, General Manager Yaren Yanbel, Technical Office Engineer Efe Mert İşgör, Civil Engineer Ayşe Yıldız Architect | Face-to-face meeting at the firm's office on 12 October 2026 | Client who orders it | A repeatable, documented quality check of every contractor programme in minutes, with a finding list it can send back to the contractor. |

### End users

| User group (short name) | Who exactly | What they do with the system | How often | Device or channel |
| --- | --- | --- | --- | --- |
| Planning engineer | planning engineers of the project management firm who review contractor programmes | exports the contractor's programme to the Excel template, runs the checker and reviews the findings before replying to the contractor | Monthly | office laptop |
| Project manager | project managers who accept or return a contractor's programme on behalf of the employer | reads the summary sheet of the report to decide whether the programme can be accepted | Monthly | office laptop |

### Problem

On every project the contractor submits an updated programme, a Primavera P6 or MS Project schedule, and a planning engineer of the project management firm has to review it before the project manager can accept it on the employer's behalf. Today this review is done by eye: the engineer filters the activity table, looks for activities without predecessors or successors, hard constraints, negative float and unexplained lags, and writes the comments into an e-mail or a spreadsheet by hand. The DCMA 14-point assessment is the common yardstick for schedule quality: for example, at most 5% of incomplete activities may miss a predecessor or successor, no link may have a negative lag, and at most 5% of activities may carry more than 44 working days of total float. Counting these by hand across a large programme is slow and error-prone, and two engineers rarely count the same way; even the commercial tools that automate the checks are not certified and count activities differently. When a defective programme is accepted, its critical path is wrong, and every later delay or extension-of-time discussion rests on a schedule nobody fully checked.

### Mission statement

Help the planning engineers of a construction project management firm review contractor programmes faster and more consistently. The project delivers a Python tool that reads a programme exported to Excel, checks it against twelve of the DCMA 14-point schedule quality checks written as SHACL rules, and produces an Excel report that lists every finding by activity. With this report, the planning engineer can send precise, rule-based comments to the contractor, and the project manager can accept a programme knowing that its logic, float and dates have been checked the same way every time.

Origin: Derived

### Outcome

A planning engineer runs one command on the contractor's exported programme and, within a minute, receives an Excel report with a pass or fail for twelve DCMA checks and a list of every offending activity, ready to send back to the contractor, instead of filtering the schedule by hand.

## 2. Scope

### Areas

| Area | Where it lives | How big it is today |
| --- | --- | --- |
| Template reading | reader/ | 0 programmes read automatically today |
| Programme graph and rules | graph/ and shapes/ | 0 checks written as rules today |
| Report and command line | report/ and cli/ | no generated report today |

### Deliverables

| Deliverable | Area | Layer | Kind |
| --- | --- | --- | --- |
| Excel template and reader with column checks and regular-expression value clean-up | Template reading | Product layer | Functional |
| Synthetic programme generator with seeded defects and automated tests | Template reading | Work layer | Non-functional |
| Programme vocabulary and Excel-to-RDF mapping | Programme graph and rules | Product layer | Functional |
| SHACL shapes for eleven checks and SPARQL queries for the ratios and the baseline execution index | Programme graph and rules | Product layer | Functional |
| A programme of 1,000 activities is checked in under 30 seconds | Programme graph and rules | Product layer | Non-functional |
| Excel audit report with summary, findings and method sheets | Report and command line | Product layer | Functional |
| Command-line tool that checks one file or a whole folder | Report and command line | Product layer | Functional |
| Every finding traces back to its rule and to its activity or link | Report and command line | Product layer | Non-functional |

### Exclusions

| Left out | Why |
| --- | --- |
| Recalculating the schedule (CPM), the critical path test and the critical path length index | they need the planning software's calculation engine; the values in the export are enough for the other twelve checks |
| Reading XER, MPP or MS Project XML files directly | each format needs its own parser, and both P6 and MS Project can export the activity table to Excel |
| Revision comparison, trend charts, a web interface and a database | checking one file at a time meets the need, and the tool is run by one engineer on one computer |
| Correcting the programme or writing back to it | the reviewer must stay independent; corrections are the contractor's job |
| Delay analysis and extension-of-time assessment | it needs expert and contractual judgement beyond rule checks |
| Real project programmes in the repository | programmes are confidential; the repository holds synthetic files only |

### Domain entities

| Entity | What it is | Created? | Used? | Retired? |
| --- | --- | --- | --- | --- |
| Project | the programme being checked, with its name and data date | Created — no | Used — yes | Retired — no |
| Activity | a work item with its type, status, duration, dates, total float, constraint and resource | Created — no | Used — yes | Retired — no |
| Relationship | a predecessor-successor link between two activities, with its type (FS, SS, FF, SF) and lag | Created — no | Used — yes | Retired — no |
| Check | one DCMA rule in the rules file, with its threshold and counting rule | Created — no | Used — yes | Retired — no |
| Finding | the result of one check for one activity or link, with the measured value and a message | Created — yes | Used — yes | Retired — no |

### Project kinds

Data quality and validation › Shape-based validation service. Stack layers they need: Engineering practice, Reasoning, Validation.

### Semantic technologies, by stack layer

- Data model: RDFLib
- Query: SPARQL 1.1 and 1.2
- Serialisation: RDFLib
- Validation: SHACL shapes, pySHACL

RDFLib turns the rows of the Excel template into RDF statements about the project, its activities and the relationships between them, so that each finding can point at the activity or link it concerns. SHACL shapes, run by pySHACL, hold the eleven rule-based DCMA checks; each threshold is a value in the shapes file, so a planning engineer can change it without touching code. SPARQL queries count the ratios each check is judged by and compute the baseline execution index for the report's summary sheet.

## 3. Goals

| Goal | Facing | Covers area | Why this goal |
| --- | --- | --- | --- |
| Defective programmes are caught before they are accepted | Mission-facing | Programme graph and rules | this is the change the planning team needs |
| Every template column the checks need is read reliably | Scope-facing | Template reading | a column read wrongly would hide or invent findings |
| The planning engineer receives a report ready to send to the contractor | Scope-facing | Report and command line | the check is only useful if its result reaches the contractor |
| No work is spent outside the three scope areas | Containment-facing | Programme graph and rules | recalculation, file parsers and a web interface were left out to keep the project small |

### Specification

The tool reads a programme from the three-sheet Excel template (Project, Activities, Relationships), refuses a file whose required columns are missing and names them, and converts each value, accepting forms such as 12, 12d or 12 gün. It maps the programme to an RDF graph and validates it with SHACL shapes for checks 1 to 11 of the DCMA 14-point assessment; SPARQL queries compute each check's ratio and the baseline execution index. It writes an Excel report with a summary sheet (value, threshold and pass, fail or not applicable per check), a findings sheet with one row per finding, and a method sheet with the counting rules. Given a folder, it checks every file in parallel and adds one summary table. It never recalculates the schedule and never sends data outside the computer.

### Test scenarios

| Kind | Scenario (Given / When / Then) |
| --- | --- |
| Nominal | Given a defect-free synthetic programme of 200 activities, when the planning engineer runs the checker, then all twelve checks pass and the findings sheet is empty |
| Rejection | Given a template whose Relationships sheet lacks the predecessor column, when the checker reads it, then it stops, names the missing column and writes no report |
| Boundary | Given an activity with exactly 44 working days of total float, when the checker runs, then check 6 reports no finding for it, and at 45 days it does |
| Absent | Given a programme with an empty baseline finish column, when the checker runs, then checks 11 and 14 are reported as not applicable rather than passed |

### Use cases

Planning engineer: export the programme to the template, check one file, check a folder, change a threshold. Project manager: read the summary sheet, accept or return the programme.

## 4. Objectives

| Objective | Goal | Measured by | How exactly it is measured | Now | Target | Direction |
| --- | --- | --- | --- | --- | --- | --- |
| Seeded defects detected | Defective programmes are caught before they are accepted | Counted | share of the defects seeded into the synthetic test programmes that appear in the findings sheet | 0% | 95% | Increase |
| Template columns read without manual editing | Every template column the checks need is read reliably | Counted | required template columns the reader accepts in the sample files, out of 19 | 0 | 19 | Increase |
| Report sheets produced automatically | The planning engineer receives a report ready to send to the contractor | Counted | sheets of the audit report (summary, findings, method) written by the tool without manual editing | 0 | 3 | Increase |
| Commits outside the scope areas | No work is spent outside the three scope areas | Derived | git log query counting commits that change files outside reader/, graph/, shapes/, report/, cli/ and tests/ | 0 | 0 | Hold |

### Activity model

The planning engineer exports the contractor's programme to the template and starts the checker on a file or a folder. For a folder, each file is processed in its own thread. The reader opens the workbook; if a required sheet or column is missing it stops and reports it. Otherwise it cleans each value, and an unreadable cell is reported with its sheet and row. The rows are mapped to an RDF graph. pySHACL validates the graph against the shapes and SPARQL queries compute the ratios and the baseline execution index; if the baseline column is empty, checks 11 and 14 are marked not applicable. The report writer produces the Excel report, and for a folder the summary table.

### Sequence model

The planning engineer calls the command-line tool with a path. The tool asks the Reader for the three sheets and receives rows or a list of missing columns. It sends the rows to the Mapper, which returns an RDF graph. It sends the graph and the shapes file to the Validator (pySHACL), which returns the validation report. It sends the graph to the Metrics module, which runs the SPARQL queries and returns one value per check. It passes the findings and values to the ReportWriter, which writes the Excel file and returns its path, and the tool prints the path for the engineer.

## 5. Backlog

Kind of development: Initial development

### Epics

| Epic | Pursues objective |
| --- | --- |
| Read the programme reliably | Template columns read without manual editing |
| Check the programme against the DCMA rules | Seeded defects detected |
| Report the findings to the planning engineer | Report sheets produced automatically |

### Stories

| Epic | As a | I want | So that | Acceptance (Given / When / Then) | Category | Design concern | Value 1–10 | Time 1–10 | Risk 1–10 | Size 1–10 | Priority |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Read the programme reliably | Planning engineer (end user) | to load a programme exported to the Excel template without editing it | I can check it as soon as the contractor sends it | Given a template with all required columns When I run the checker on it Then every activity and relationship is read and their counts appear in the report | New capability | Data | 8 | 6 | 5 | 5 | 3.8 |
| Read the programme reliably | Planning engineer (end user) | a clear message when a required column is missing or a cell cannot be read | I fix the export instead of trusting a wrong result | Given a template without the predecessor column When I run the checker Then it stops, names the missing column and writes no report | New capability | Interface | 6 | 4 | 7 | 2 | 8.5 |
| Check the programme against the DCMA rules | Planning engineer (end user) | the logic checks (missing links, leads, lags, relationship types) applied to every activity | I see where the network is broken | Given a programme with one activity missing its successor and one link with a negative lag When I run the checker Then checks 1 and 2 fail and list exactly those two items | New capability | Data | 9 | 7 | 6 | 5 | 4.4 |
| Check the programme against the DCMA rules | Planning engineer (end user) | the float, duration, constraint, date and resource checks applied | I see the activities that make the critical path unreliable | Given a programme with an activity of 61 days total float and one with a Must Finish On constraint When I run the checker Then checks 6 and 5 list those activities with their values | New capability | Data | 8 | 6 | 5 | 5 | 3.8 |
| Check the programme against the DCMA rules | Planning engineer (end user) | to change a threshold in the rules file | the checks follow our firm's own limits | Given the high-float threshold changed from 44 to 30 days When I run the checker on a programme with an activity of 35 days float Then check 6 lists that activity | New capability | Data | 5 | 3 | 4 | 3 | 4 |
| Report the findings to the planning engineer | Project manager (end user) | a summary sheet with a pass or fail per check | I can decide whether to accept the programme | Given a checked programme When I open the report Then the summary sheet shows each check with its value, threshold and pass, fail or not applicable | New capability | Interaction | 8 | 6 | 4 | 3 | 6 |
| Report the findings to the planning engineer | Planning engineer (end user) | to check every programme in a folder at once | I can review all projects' updates in one run | Given a folder with three templates When I run the checker on the folder Then each file gets its own report and one summary table lists all three | New capability | Interaction | 5 | 4 | 3 | 4 | 3 |

### Definition of done

| Criterion | How it is checked |
| --- | --- |
| All tests pass in continuous integration | GitHub Actions run on every push |
| The story's acceptance criterion has a passing test | a pytest test named after the story id |
| The sample graph conforms to the shapes and the report opens in Excel | pySHACL report in the test log and a sample report attached to the release |

### Class model

Project has a name and a data date and has many Activities. Activity has an id, name, type (task, milestone, level of effort, summary), status, duration, start, finish, actual start, actual finish, total float, constraint type, baseline finish and resource. Relationship links a predecessor Activity to a successor Activity and has a type (FS, SS, FF, SF) and a lag. Check has a number, a name, a threshold and a counting rule. Finding links one Check to one Activity or Relationship and has a measured value and a message. AuditReport belongs to one Project and holds a result per Check and many Findings.

### Test cases

| For story | Test case | Test data |
| --- | --- | --- |
| to load a programme exported to the Excel template without editing it | read a 200-activity synthetic template and compare the counts with the generator's | synthetic template from the test-data generator |
| a clear message when a required column is missing or a cell cannot be read | remove the predecessor column and expect a stop that names it | synthetic template with one column removed |
| the logic checks (missing links, leads, lags, relationship types) applied to every activity | seed one missing successor and one negative lag and expect exactly two findings in checks 1 and 2 | synthetic programme with two seeded defects |
| the float, duration, constraint, date and resource checks applied | seed 61 days of float and a Must Finish On constraint and expect findings in checks 6 and 5 | synthetic programme with two seeded defects |
| to change a threshold in the rules file | lower the float threshold to 30 days and expect a 35-day activity to be listed | rules file with a changed threshold and a small programme |
| a summary sheet with a pass or fail per check | compare the summary sheet with the expected pass, fail or not applicable per check | synthetic programme with known results |
| to check every programme in a folder at once | run on a folder of three templates and expect three reports and one summary table | three small synthetic templates |

### Data — Class diagram

Class diagram: Project, Activity, Relationship, Check, Finding and AuditReport as in the class model. SHACL node shapes target Activity and Relationship, one shape per check, each with its threshold as a parameter and a message for the report.

### Interaction — Sequence diagram

Sequence diagram: the planning engineer runs the command with a file or folder path; the tool prints progress per file and then the report path, or the missing column and stops; the project manager opens the report and reads the summary sheet.

### Interface — Component diagram

Component diagram: the CLI calls the Reader (openpyxl, re), which feeds the Mapper (RDFLib); the Validator (pySHACL) reads the graph and the shapes file; Metrics runs the SPARQL queries; the ReportWriter (openpyxl) writes the Excel report. The file contracts are the three-sheet input template and the three-sheet report.

## 6. Course-specific

### Python libraries and course topics

openpyxl reads the Excel template and writes the audit report, regular expressions clean values such as 12d or 12 gün and check activity id patterns, pathlib walks a folder of programmes and stores the reports, and a thread pool checks several files in parallel. RDFLib builds the graph, pySHACL validates it against the shapes and pytest runs the tests. The project applies the course's spreadsheet, regular expressions, files and paths, and multithreading chapters.

## Delivery and evidence

### Stories delivered

| Story | Status | Evidence (link) | Note |
| --- | --- | --- | --- |
| to load a programme exported to the Excel template without editing it | Delivered | https://github.com/aozcan4482/schedule_quality_checker/blob/main/tests/test_s1_read_template.py | A 200-activity template is read; every activity and relationship is read and the counts appear in the report (pull request 16). |
| a clear message when a required column is missing or a cell cannot be read | Delivered | https://github.com/aozcan4482/schedule_quality_checker/blob/main/tests/test_s2_missing_column.py | A missing Predecessor column is named and no report is written; an unreadable cell is reported with its sheet, row and column; a corrupt .xlsx file is reported as a template error (pull requests 16 and 79). |
| the logic checks (missing links, leads, lags, relationship types) applied to every activity | Delivered | https://github.com/aozcan4482/schedule_quality_checker/blob/main/tests/test_s3.py | An activity without a successor and a link with a negative lag fail checks 1 and 2 and are listed exactly. |
| the float, duration, constraint, date and resource checks applied | Delivered | https://github.com/aozcan4482/schedule_quality_checker/blob/main/tests/test_s4.py | An activity with 61 days of total float and one with a Must Finish On constraint are listed by checks 6 and 5 with their values (pull request 9). |
| to change a threshold in the rules file | Delivered | https://github.com/aozcan4482/schedule_quality_checker/blob/main/tests/test_s5.py | Lowering the high-float threshold from 44 to 30 days lists the 35-day activity, with no code change; a rules copy can be passed with --shapes (pull requests 12 and 67). |
| a summary sheet with a pass or fail per check | Delivered | https://github.com/aozcan4482/schedule_quality_checker/blob/main/tests/test_s6_summary_sheet.py | The Summary sheet shows each check with its value, threshold and Pass, Fail or Not Applicable; Findings and Method sheets complete the report (pull requests 66 and 68). |
| to check every programme in a folder at once | Delivered | https://github.com/aozcan4482/schedule_quality_checker/blob/main/tests/test_s7_folder.py | Each file gets its own report and folder_summary.xlsx lists all of them; a faulty file does not stop the others (pull requests 55 and 84). |

### Objectives achieved

| Objective | Achieved value | Evidence (link) |
| --- | --- | --- |
| Seeded defects detected | 100% (680 of 680 seeded defects found, every check at 100%; baseline 0%, target 95%). Measured with python -m tests.synthetic.measure: 20 seeds, a 200-activity synthetic programme per check with three seeded defects, audited and compared with the findings list. | https://github.com/aozcan4482/schedule_quality_checker/blob/main/docs/reports/test-report.md |
| Template columns read without manual editing | 19 of 19 required columns (baseline 0, target 19). Measured with python -m tests.test_reader_o2 on 20 synthetic templates (5 seeds × clean/faulty × default/alternative headers): each column is read correctly and is named in the error when it is missing. | https://github.com/aozcan4482/schedule_quality_checker/blob/main/docs/analysis/aysu-o2.md |
| Report sheets produced automatically | 3 of 3 sheets (Summary, Findings, Method; baseline 0, target 3). Measured by test_o3_report_has_the_three_sheets_in_order: the tool writes the report without manual editing and the workbook is reopened with openpyxl. | https://github.com/aozcan4482/schedule_quality_checker/blob/main/tests/test_report_findings_method.py |
| Commits outside the scope areas | 0 (baseline 0, target 0). Measured with the git log query fixed in decision K-004 (non-merge commits on main that change files outside the product folders and the management paths); empty output on 7 December 2026. | https://github.com/aozcan4482/schedule_quality_checker/blob/main/docs/reports/test-report.md |

### Tests and release

544 of 544 test cases passed. Test report: https://github.com/aozcan4482/schedule_quality_checker/blob/main/docs/reports/test-report.md. Release: https://github.com/aozcan4482/schedule_quality_checker/releases/tag/v1.0.0.

### Validation with end users

| End-user group | Date | Findings |
| --- | --- | --- |
| Planning engineer (end user) | 2026-12-08 | The client's technical office engineer, civil engineer and architect ran the tool on an anonymised past programme of about 1,000 activities with a baseline, following the user guide: single file, the three report sheets, a threshold change and folder mode. They checked the findings in their own schedule and judged them correct, found no missed problems and requested no changes; the firm's manager said the reports can be sent to contractors. Note: docs/validation/2026-12-08.md |

### Lessons learned

Decisions and documents must enter the repository when they are made, not later. The team rule set circulated as a zip file for a week and the notes of the first client meeting stayed in a notebook; both had to be reconstructed in the last days, and team members worked from copies that were hard to keep in step. Writing the module contracts first paid off: the names, signatures and sheet layouts were fixed in advance, so the report writer, although started last, joined the reader, the audit and the command line in two days without integration problems. Validation on a real programme gave a confidence that synthetic tests could not: the planning team ran the tool on a past project of about 1,000 activities, checked the findings in their own schedule and judged them correct.

## Plan and risks

| Date | Deliverable | Lead |
| --- | --- | --- |
| 2026-10-30 | Proposal submitted; Excel template and synthetic programme generator agreed | Arda Özcan |
| 2026-11-13 | Template reader and Excel-to-RDF mapping with tests | Aysu Akdüzen |
| 2026-11-27 | SHACL shapes and SPARQL queries for the twelve checks | Burak Sami Şirin |
| 2026-12-11 | Excel report, folder mode and validation with the planning team | Arda Özcan |
| 2026-12-18 | Tagged release v1.0 with test report | Arda Çiftçi |

| Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- |
| The firm's planners cannot export programmes in the template's columns | Medium | High | agree the template with the planning team in the first week and accept common column-name variants |
| Real programmes are confidential and cannot be used for testing | High | Medium | build the synthetic programme generator first; use one anonymised programme only for validation, never in the repository |
| Values in the export are stale because the schedule was not recalculated before export | Medium | Medium | show the data date on the summary sheet and state in the method sheet that values are taken as exported |
| Learning SHACL takes longer than planned | Medium | Medium | write the first two shapes in the first week as a spike and keep the other rules in the same form |

Repository: https://github.com/aozcan4482/schedule_quality_checker — Confirmed on GitHub 2026-10-16 (public, created 2026-10-16)

## References

1. Mosaic Project Services. WP1088: The DCMA 14-Point Schedule Assessment. https://mail.mosaicprojects.com.au/WhitePapers/WP1088_DCMA-14-Point.pdf
2. Deltek. Acumen 8.11: DCMA 14-Point Assessment Metric Descriptions. https://help.deltek.com/Product/Acumen/8.11/GA/DCMA%2014%20Point%20Assessment%20Metric%20Descriptions.html
3. W3C (2017). Shapes Constraint Language (SHACL). W3C Recommendation. https://www.w3.org/TR/shacl/
4. W3C (2013). SPARQL 1.1 Query Language. W3C Recommendation. https://www.w3.org/TR/sparql11-query/
5. RDFLib documentation. https://rdflib.readthedocs.io
6. pySHACL. https://github.com/RDFLib/pySHACL
7. Sweigart, A. (2025). Automate the Boring Stuff with Python, 3rd ed. No Starch Press.
8. Hagedorn, P., Cassandro, J., Sigalov, K., Mirarchi, C., Pavan, A., Koenig, M. (2025). Cost and resource ontologies for construction scheduling. LDAC 2025, Porto.

## Self-assessment

| Part | Weight | Grade | Criteria met |
| --- | --- | --- | --- |
| Team and work | 10% | 100/100 | 12 of 12 |
| Mission | 10% | 100/100 | 7 of 7 |
| Scope | 10% | 100/100 | 8 of 8 |
| Goal | 10% | 100/100 | 7 of 7 |
| Objective | 10% | 100/100 | 3 of 3 |
| Backlog | 15% | 100/100 | 10 of 10 |
| Course-specific | 5% | 100/100 | 1 of 1 |
| Plan and references | 5% | 100/100 | 3 of 3 |
| Delivery and evidence | 25% | 100/100 | 6 of 6 |
| Overall | 100% | 100/100 |  |

### Member grades (Final submission)

Project grade 100 (50%), team grade 100 (20%), individual contribution (30%).

| Member | Student number | Individual | Member grade |
| --- | --- | --- | --- |
| Arda Özcan | 2200004482 | 100 | 100 |
| Aysu Akdüzen | 2200004962 | 100 | 100 |
| Esra Kaya | 2200004278 | 100 | 100 |
| Eylem Sarıbal | 2000003742 | 100 | 100 |
| Burak Sami Şirin | 2200004655 | 100 | 100 |
| Arda Çiftçi | 2300005868 | 100 | 100 |
| Mehmet Mert Seyhan | 2300007247 | 100 | 100 |

