# Status report: kritva-studio

`status.json` is this repository's task-level report for the program (schema 2.0, `status.schema.json`). It reports facts only; acceptance and credit live in KritvaOS/kritva-program.

`tasks` lists the Studio tasks in the approved program baseline. Today that is KOS-STUDIO-001 (baseline v19, D-220), reported COMPLETE with the CI runs on its closing commit 9b38cf9 (pull request 17): planning-check, readme-check and secret-scan, all PASS. The owner accepted it in kritva-program D-219. KOS-STUDIO-002 to 004 are not baselined and are not reported. When another Studio task is baselined, add it here.

The report was added on 2026-12-09 against main 9b38cf9, when kritva-program D-224 brought the status-source onboarding forward (OD-06). The program does not expire a report on age (D-165): a task keeps its credit until this repository changes inside that task's scope, or in shared material, after `source.commit` (scopes are in `v2/planning/task_scopes.json` in KritvaOS/kritva-program). Refresh `updated_at` and `source.commit` when the facts are re-confirmed at a newer commit.

`status.schema.json` is copied from kritva-skill (via kritva-sdk); `status.schema.json.sha256` pins it.
