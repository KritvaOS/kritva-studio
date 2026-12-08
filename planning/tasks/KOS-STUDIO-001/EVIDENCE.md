# KOS-STUDIO-001 — Evidence against AC-001 to AC-008

**Prepared:** 2026-12-08 by Claude (advisory). This is not the owner's review: the task is accepted only when the owner reviews this record under the interim roles of D-047 (not independent) and kritva-program records the acceptance.
**Reviewed:** the KOS-STUDIO-001 deliverables at kritva-studio `main` `c9f97349c029805c0663299cc204593c98c83348` (after PR #16), plus the corrections in the pull request that adds this file. The owner approved the plan and architecture direction at PR #4 (merge `bfe264ee385eae953f55710765945b0d7861a037`; kritva-program D-171).
**Criteria:** [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md). The criteria table is unchanged since PR #1 (`948d040`); only the status line changed, when the owner approved the direction (PR #4, `fabf044`).

## 1. Criteria

| ID | Criterion | Verdict | Evidence |
|---|---|---|---|
| AC-001 | Purpose, users, scope and non-goals documented | MET | [ARCHITECTURE.md](../../../ARCHITECTURE.md) "Purpose and position" (the developer as user; first-release scope: local, contract-first workbench; deferred items) and "What Studio is not"; [REQUIREMENTS.md](../../../REQUIREMENTS.md) (14 functional, 11 non-functional requirements, each with the task that would deliver it). |
| AC-002 | Ownership boundaries against every neighbouring component mapped; none redefines an upstream contract | MET | ARCHITECTURE.md principles 1 and 2 and "What Studio is not" (Core, Sense, Motion, Mind, Skill and SDK contracts are not Studio's); Control Plane and simulation only through the SDK as extension points (OD-08, OD-09); per-component state in [CONTRACT_DEPENDENCY_REGISTER.md](../../dependencies/CONTRACT_DEPENDENCY_REGISTER.md); STUDIO-NFR-07 and NFR-10 forbid redefining or vendoring a contract. No Studio document defines a capability schema. |
| AC-003 | Candidate architecture and options documented and marked proposed | MET | ARCHITECTURE.md "Decisions and proposals" (each row DECIDED, APPROVED DIRECTION or PROPOSED), "Proposed components", "Options considered" (four decisions, alternatives and reasons). |
| AC-004 | Open decisions, including visibility and status-source onboarding, recorded with an owner | MET | [OPEN_DECISIONS.md](../../OPEN_DECISIONS.md): 17 decisions, each with options, default, owner and state. Visibility is OD-01 (DECIDED PUBLIC, D-172); status-source onboarding is OD-06 (DECIDED by D-201: onboard after the first owner-approved implementation task and before any central credit request). OD-09 and OD-13 stay OPEN. |
| AC-005 | Plan splits later work into tasks respecting the AGENTS.md lifecycle | MET | [IMPLEMENTATION_PLAN.md](../../IMPLEMENTATION_PLAN.md) phases 0 to 3 map to KOS-STUDIO-001 to 004, each with a gate; [TASKS.md](../../TASKS.md) uses only the AGENTS.md statuses (PROPOSED, APPROVED_PLAN, IN_PROGRESS, COMPLETE); KOS-STUDIO-002 and 003 split into Part A and Part B so approving a task never authorises implementation (D-176). |
| AC-006 | No implementation, runtime or release readiness claimed | MET | The repository holds documents, planning records and check scripts only. ARCHITECTURE.md status line ("no implementation exists"), REQUIREMENTS.md ("Nothing here is implemented or tested"), IMPLEMENTATION_PLAN.md "Not in this plan"; STUDIO-NFR-05 forbids real-time, safety or physical claims. |
| AC-007 | Owner approves the architecture and plan | MET | Owner approval in chat, 2026-11-29 ("I approve KOS-STUDIO-001"; plan and architecture direction, proposed defaults adopted), recorded in PR #4 and kritva-program D-171. Interim D-047 owner role, not independent. |
| AC-008 | Any scope or acceptance change mirrored by a reviewed kritva-program change | MET | Every scope-changing pull request has its program record: PR #1 (D-166, D-167, D-168); PRs #3 and #4 (D-171); PR #5 (D-172); PR #6 (D-173); PR #7 (D-174, D-175); PRs #8 and #9 (D-176); PRs #10 to #14 (D-188, Part A acceptance); PR #16 (D-201). PR #15 adds a follow-ups index and changes no scope. The acceptance of this task needs its own program record (section 4). |

## 2. Findings corrected in this pull request

None of these changes scope or acceptance; they bring stale text in line with decisions already recorded.

| ID | Where | Stale statement | Correction |
|---|---|---|---|
| S-01 | README.md | Architecture and requirements "not approved"; relationships "proposals until KOS-STUDIO-001 is reviewed"; "All of it is proposed and unapproved" | Approved direction under D-171; only DECIDED rows are decisions |
| S-02 | README.md | Part A of KOS-STUDIO-002 "not accepted" | Accepted on 2026-11-30 (D-188), for 002 and 003 |
| S-03 | ARCHITECTURE.md wording rules | "Python" and "CLI first" are proposals | Decided (OD-03, OD-02) |
| S-04 | ARCHITECTURE.md dependencies | "Sim has no placement" | Placed in `kritva-sim` (D-206, D-208); no approved artifact interface yet |
| S-05 | IMPLEMENTATION_PLAN.md | KOS-STUDIO-004 "not allocated", M4 "Booking & Commercial"; OD-07 risk unresolved | V2-M4 planning allocation (D-201); M4 is developer experience (D-186); OD-07 resolved (D-169, D-170) |
| S-06 | OPEN_DECISIONS.md | OD-09 waits on a Sim placement that has since been decided | Note added; OD-09 stays OPEN pending the artifact interface (KOS-SIM-003) |

Task status moves from APPROVED_PLAN to COMPLETE in TASKS.md, TASK.md, MILESTONE.md and README.md. Under AGENTS.md, COMPLETE means done here with program acceptance pending.

## 3. Known limitations, not changed here

- [CONTRACT_DEPENDENCY_REGISTER.md](../../dependencies/CONTRACT_DEPENDENCY_REGISTER.md) is a dated 2026-11-29 snapshot. Since then Motion, Mind and Skill gained annotated `v0.1.0` preview tags (still DRAFT contracts) and Sim was placed. The register says how it is maintained (section 5); refreshing it is KOS-STUDIO-003 work, not this task's.
- The kritva-program plan register still shows `PROPOSED-NEW-STUDIO-001` as NOT_STARTED, and the program's pinned source for this repository's `planning/TASKS.md` is commit `f285e13` (two changes behind even before this pull request). Both are program-side updates for the acceptance record.
- OD-06: the STUDIO workstream has no status source. D-201 requires one before any central credit request, which matters for the baseline amendment, not for acceptance.

## 4. What acceptance needs

1. The owner reviews this record and the corrected documents after this pull request merges.
2. kritva-program records the acceptance against the merge commit, re-pins the STUDIO `planning/TASKS.md` source to it, and updates the plan register row.
3. Credit needs a separately frozen baseline amendment, and before any credit request the STUDIO status source is onboarded (OD-06, D-201).
