# Status report: kritva-studio

`status.json` is this repository's task-level report for the program (schema 2.0, `status.schema.json`). It reports facts only; acceptance and credit live in KritvaOS/kritva-program.

`tasks` lists the Studio tasks in the approved program baseline. Today that is KOS-STUDIO-001 (baseline v19, D-220), reported COMPLETE with the CI runs on its closing commit 9b38cf9 (pull request 17): planning-check, readme-check and secret-scan, all PASS. The owner accepted it in kritva-program D-219. KOS-STUDIO-002 to 004 are not baselined and are not reported. When another Studio task is baselined, add it here.

The report was added on 2026-12-09 against main 9b38cf9, when kritva-program D-224 brought the status-source onboarding forward (OD-06). It was last refreshed on 2026-12-31 against main 63bb7ec. The program does not expire a report on age (D-165): a task keeps its credit until this repository changes inside that task's scope, or in shared material, after `source.commit` (scopes are in `v2/planning/task_scopes.json` in KritvaOS/kritva-program). Refresh `updated_at` and `source.commit` when the facts are re-confirmed at a newer commit.

`status.schema.json` is copied from kritva-skill (via kritva-sdk); `status.schema.json.sha256` pins it.

## Validation scenarios: not executed

Recorded on 2026-12-23 for audit finding KCI-STUDIO-04 (Owner decision of 2026-12-22: "Report the 45 Studio scenarios as unexecuted.").

| Scenarios | Where they are defined | Defined | Executed | Harness |
|---|---|---|---|---|
| VS-01 to VS-20 | [docs/spec/studio-002/DIAGNOSTICS_AND_VALIDATION.md](../docs/spec/studio-002/DIAGNOSTICS_AND_VALIDATION.md) section 8 | 20 | 0 | none |
| DS-01 to DS-25 | [docs/spec/studio-003/DISCOVERY_DIAGNOSTICS_AND_SCENARIOS.md](../docs/spec/studio-003/DISCOVERY_DIAGNOSTICS_AND_SCENARIOS.md) section 5 | 25 | 0 | none |
| Total | | 45 | 0 | none |

The scenarios are specified, not executed. No harness exists to run them (follow-up STUDIO-FU-012 in [planning/FOLLOW_UPS.md](../planning/FOLLOW_UPS.md)), and there is no Studio code for them to run against: Part B of KOS-STUDIO-002 and KOS-STUDIO-003 is not approved and not started. No scenario has passed or failed, and nothing in this repository claims that any of them is validated. The Owner's acceptance of the Part A specifications (kritva-program D-188) covered the scenarios as written; it did not execute them.

Studio's intended users (personas) are undecided, by the Owner's decision of 2026-12-29: they stay undecided until Part B of KOS-STUDIO-002 is approved (chat: "Agree with all seven", in answer to "5. **Studio's users:** record them as undecided until Studio Part B is approved."). Until then no scenario or requirement is tied to a persona, and choosing them is part of the Part B decision.

`status.json` does not carry these counts: its schema (2.0) has no field for them, and KOS-STUDIO-002 and 003 are not in the program baseline, so they are not reported there.
