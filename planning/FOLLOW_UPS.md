# Studio Follow-ups

**Status:** PLANNING_ONLY index. It tracks obligations, accepted limitations, upstream observations and dependencies that need future attention. It is not a requirements register, a task register or a decision register: it points at the authoritative source of each item and never redefines it, and it duplicates none of [TASKS.md](TASKS.md), [OPEN_DECISIONS.md](OPEN_DECISIONS.md) or the [contract dependency register](dependencies/CONTRACT_DEPENDENCY_REGISTER.md). Creating a row resolves nothing, and no row authorises Part B. Part B of KOS-STUDIO-002 and 003 is not approved and not started.

Created after the owner accepted Part A of KOS-STUDIO-002 and KOS-STUDIO-003 on 2026-11-30 (chat; interim D-047 owner role, not independent). The Part A review evidence is at kritva-studio commit `518cb98` (the review records [KOS-STUDIO-002](tasks/KOS-STUDIO-002/PART_A_REVIEW.md) and [KOS-STUDIO-003](tasks/KOS-STUDIO-003/PART_A_REVIEW.md)); those records, not this file, are the primary acceptance evidence. The program record of the acceptance is not yet merged; when it is, its reference is added to the rows that need it.

## Kinds

| Kind | Meaning |
|---|---|
| ACCEPTED_LIMITATION | A limitation the owner explicitly accepted as part of Part A acceptance. It is not an ordinary open task |
| PART_B_OPEN_ITEM | Work or a decision the specification explicitly defers to Part B, or a Part A review limitation that Part B must address |
| UPSTREAM_OBSERVATION | An observation about an upstream repository. Studio cannot resolve it; it is raised with the owning repository only if the owner decides to |
| PLANNING_DEPENDENCY | A program or milestone dependency outside Studio's control |
| EDITORIAL | Documentation consistency or maintenance |

## States

| State | Meaning | Required to enter the state |
|---|---|---|
| OPEN | Requires action or a disposition | Nothing |
| DEFERRED | Explicitly postponed | A stated reason and a revisit trigger or date in the row |
| RESOLVED | Completed | A reference in the Reference column: a repository with an immutable commit, a pull request or a decision |
| WITHDRAWN | No longer applicable | An explicit owner decision, referenced |

"Who acts" takes one of: Owner, Studio, or Upstream owner (raised by the owner). The Task column is mandatory and can list more than one task.

## Rules

1. The specification remains the authoritative description of an item. A row carries a short description and the exact source, not a copy.
2. Every independently actionable item has its own row. Items are grouped only when they share an owner, an action and a resolution, and the row then names every underlying source (rows FU-003, FU-008, FU-012, FU-029 and FU-030 are such rows).
3. An ACCEPTED_LIMITATION keeps its meaning. It is never silently dropped, narrowed, broadened or relabelled. It changes state only by RESOLVED with a reference, or WITHDRAWN by the owner; a withdrawn row keeps its acceptance record.
4. An upstream observation is not an instruction. The row names the intended actor; the owner decides whether and when to raise it. Studio does not change an upstream contract, term or record.
5. A row is closed by changing its state and adding a reference in a pull request. A row is never deleted, and IDs (`STUDIO-FU-nnn`, local) are never reused.
6. **Part B approval gate.** Any Part B approval proposal MUST identify the OPEN PART_B_OPEN_ITEM and ACCEPTED_LIMITATION rows relevant to it and propose a disposition for each: resolve, mitigate, retain with a rationale, or defer by an explicit owner decision. The owner decides whether the proposed dispositions are sufficient. This rule is a requirement on preparing a proposal. It does not authorise Part B, does not require every row to be fixed first, and adds no acceptance criterion to a task. It was approved by the owner as a governance rule on 2026-11-30 (chat) and is to be recorded in kritva-program.
7. The register re-verification (FU-057) is a maintenance item with a date. It is separate from the 90-day maximum age, which is the approved freshness rule of DEPENDENCY_REGISTER_RULE.
8. The first version is documentation only. A mechanical check of IDs, kinds, states and references is a later, separate proposal.

## Accepted limitations (exact wording)

The wording below is copied from the review records and must not be edited to change its meaning.

### STUDIO-FU-001: KOS-STUDIO-002, AC-008

> The criterion asks that each diagnostic state the expected and found values. The record has both fields, but allows null where they do not apply, and Studio does not parse an upstream SDK message to fill them. The criterion is still satisfied because the failing field, severity and next step are always present and Studio fills expected and found whenever it holds the values. The remaining limitation is that an SDK-originated violation may carry no expected or found value.

| Field | Value |
|---|---|
| Original task and criterion | KOS-STUDIO-002, AC-008 |
| Review record | [tasks/KOS-STUDIO-002/PART_A_REVIEW.md](tasks/KOS-STUDIO-002/PART_A_REVIEW.md), AC-008, at commit `518cb98` |
| Accepted by | Dinesh (owner, interim D-047 role, not independent), 2026-11-30, in chat: "I accept the two noted limitations (002 AC-008 and 003 AC-002)" |
| Program record | Pending; not yet merged |

### STUDIO-FU-002: KOS-STUDIO-003, AC-002

> Every entry names the owner repository, version, status term and its evidence (exact commit or tag, type, location, date, observer). Three entries cannot carry every field because the thing does not exist: Skill has no contract version or schema, Simulation has no owner repository or contract, and Core declares no status term in the Kritva terms. Each is recorded as such and none is guessed. The criterion is still satisfied because the register states what the owners record.

| Field | Value |
|---|---|
| Original task and criterion | KOS-STUDIO-003, AC-002 |
| Review record | [tasks/KOS-STUDIO-003/PART_A_REVIEW.md](tasks/KOS-STUDIO-003/PART_A_REVIEW.md), AC-002, at commit `518cb98` |
| Accepted by | Dinesh (owner, interim D-047 role, not independent), 2026-11-30, in chat: "I accept the two noted limitations (002 AC-008 and 003 AC-002)" |
| Program record | Pending; not yet merged |

## Items

| ID | Kind | Task | Source | Item | Who acts | Revisit trigger or date | State | Reference | Related |
|---|---|---|---|---|---|---|---|---|---|
| STUDIO-FU-001 | ACCEPTED_LIMITATION | 002 | planning/tasks/KOS-STUDIO-002/PART_A_REVIEW.md AC-008; docs/spec/studio-002/DIAGNOSTICS_AND_VALIDATION.md sections 2, 5, 6 | An SDK-originated violation may carry no expected or found value (exact wording in the accepted limitations section above) | Studio | Part B proposal | OPEN | — | FU-007 |
| STUDIO-FU-002 | ACCEPTED_LIMITATION | 003 | planning/tasks/KOS-STUDIO-003/PART_A_REVIEW.md AC-002; docs/spec/studio-003/DEPENDENCY_REGISTER_RULE.md sections 3, 4; register sections 1, 2 | Skill has no contract version or schema, Simulation has no owner repository or contract, and Core declares no Kritva status term (exact wording in the accepted limitations section above) | Studio | Part B proposal | OPEN | — | FU-049, FU-050, FU-056 |
| STUDIO-FU-003 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/COMPATIBILITY_AND_MIGRATION.md section 7; docs/spec/studio-002/PROJECT_CONTRACT.md section 11 | Version-range syntax for `requires.studio` and `requires.sdk` | Owner | Part B proposal | OPEN | — | — |
| STUDIO-FU-004 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/COMPATIBILITY_AND_MIGRATION.md section 7 | How the SDK version and its supported contracts are read | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-005 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/COMPATIBILITY_AND_MIGRATION.md section 7 | Backup location and naming for migration | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-006 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/COMPATIBILITY_AND_MIGRATION.md section 7 | How a pre-release SDK is treated once releases exist | Owner | SDK release | OPEN | — | FU-051 |
| STUDIO-FU-007 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/DIAGNOSTICS_AND_VALIDATION.md section 10 | Encoding of the diagnostic record | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-008 | PART_B_OPEN_ITEM | 002, 003 | docs/spec/studio-002/DIAGNOSTICS_AND_VALIDATION.md section 10; docs/spec/studio-003/DISCOVERY_DIAGNOSTICS_AND_SCENARIOS.md section 7; docs/spec/studio-003/DISCOVERY_MODEL.md section 10 | Names of the `STUDIO-` and `STUDIO-CAP-` diagnostic codes | Studio | Part B proposal | OPEN | — | FU-044 |
| STUDIO-FU-009 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/DIAGNOSTICS_AND_VALIDATION.md section 10 | How an SDK violation's path is combined with the file path | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-010 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/DIAGNOSTICS_AND_VALIDATION.md section 10 | How a project might declare fixtures for validation | Owner | Part B proposal | OPEN | — | — |
| STUDIO-FU-011 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/DIAGNOSTICS_AND_VALIDATION.md section 10 | Whether a validation stage can be skipped on request | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-012 | PART_B_OPEN_ITEM | 002, 003 | docs/spec/studio-002/DIAGNOSTICS_AND_VALIDATION.md section 10; docs/spec/studio-003/DISCOVERY_DIAGNOSTICS_AND_SCENARIOS.md section 7 | The test harness that executes the scenarios VS-01 to VS-20 and DS-01 to DS-25 | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-013 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/ENVIRONMENT.md section 9 | The environment manager | Owner | Part B proposal | OPEN | — | — |
| STUDIO-FU-014 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/ENVIRONMENT.md section 9 | The location of the project environment | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-015 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/ENVIRONMENT.md sections 4, 9 | Whether the validating SDK and the project environment are the same installation | Studio | Part B proposal | OPEN | — | FU-051 |
| STUDIO-FU-016 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/ENVIRONMENT.md section 9 | How an unpinned requirement is detected | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-017 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/ENVIRONMENT.md section 9 | How a requirements file that names a credentialed source is detected | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-018 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/LIFECYCLE.md section 10 | The validation fingerprint algorithm | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-019 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/LIFECYCLE.md section 10 | The journal format and the recovery algorithm | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-020 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/LIFECYCLE.md section 10 | How single-writer exclusion is achieved | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-021 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/LIFECYCLE.md section 10 | The exact trigger for revalidation | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-022 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/PROJECT_CONTRACT.md section 11 | The exact field names and the machine-readable schema | Owner | Part B proposal | OPEN | — | FU-044 |
| STUDIO-FU-023 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/PROJECT_CONTRACT.md section 11 | Whether a workspace needs its own manifest | Owner | Part B proposal | OPEN | — | — |
| STUDIO-FU-024 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/PROJECT_CONTRACT.md section 11 | The manifest writer and its comment-preservation behaviour | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-025 | PART_B_OPEN_ITEM | 002 | docs/spec/studio-002/PROJECT_CONTRACT.md section 11 | Validation of the shape-only target profile | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-026 | PART_B_OPEN_ITEM | 003 | docs/spec/studio-003/CONTRACT_STATES_AND_BEHAVIOUR.md section 5 | How the alternative versions of section 3.6 are chosen and shown | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-027 | PART_B_OPEN_ITEM | 003 | docs/spec/studio-003/CONTRACT_STATES_AND_BEHAVIOUR.md section 5 | How a reconciled conflict is re-evaluated | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-028 | PART_B_OPEN_ITEM | 003 | docs/spec/studio-003/CONTRACT_STATES_AND_BEHAVIOUR.md section 5 | Whether a pin held against a stale entry should ever escalate after a longer age | Owner | Part B proposal | OPEN | — | FU-034 |
| STUDIO-FU-029 | PART_B_OPEN_ITEM | 003 | docs/spec/studio-003/DEPENDENCY_REGISTER_RULE.md section 10; docs/spec/studio-003/DISCOVERY_MODEL.md section 10 | The register's shipped encoding and its version | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-030 | PART_B_OPEN_ITEM | 003 | docs/spec/studio-003/DEPENDENCY_REGISTER_RULE.md section 10; docs/spec/studio-003/DISCOVERY_MODEL.md section 10 | How Studio finds the register snapshot and states its date | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-031 | PART_B_OPEN_ITEM | 003 | docs/spec/studio-003/DEPENDENCY_REGISTER_RULE.md sections 7, 10 | The mechanical evidence checks (commit or tag not a branch name, all five evidence parts, no awaiting-verification entry shown as verified) | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-032 | PART_B_OPEN_ITEM | 003 | docs/spec/studio-003/DEPENDENCY_REGISTER_RULE.md section 10 | Whether the age limit is configurable, and how an observation time is recorded | Owner | Part B proposal | OPEN | — | — |
| STUDIO-FU-033 | PART_B_OPEN_ITEM | 003 | docs/spec/studio-003/DEPENDENCY_REGISTER_RULE.md section 10 | Whether a project can record the register snapshot it was validated against | Owner | Part B proposal | OPEN | — | — |
| STUDIO-FU-034 | PART_B_OPEN_ITEM | 003 | docs/spec/studio-003/DEPENDENCY_REGISTER_RULE.md section 10 | An early-warning threshold before the 90-day maximum age is not approved and would be a separate owner decision | Owner | Part B design of staleness reporting | DEFERRED | — | FU-057 |
| STUDIO-FU-035 | PART_B_OPEN_ITEM | 003 | docs/spec/studio-003/DISCOVERY_DIAGNOSTICS_AND_SCENARIOS.md section 7 | How the pin-eligibility and conflict diagnostics are composed in one report | Studio | Part B proposal | OPEN | — | FU-038 |
| STUDIO-FU-036 | PART_B_OPEN_ITEM | 003 | docs/spec/studio-003/DISCOVERY_DIAGNOSTICS_AND_SCENARIOS.md section 7 | How the register snapshot is named in a report | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-037 | PART_B_OPEN_ITEM | 003 | docs/spec/studio-003/DISCOVERY_MODEL.md section 10 | How the SDK is queried when several versions are installed | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-038 | PART_B_OPEN_ITEM | 003 | docs/spec/studio-003/DISCOVERY_MODEL.md section 10 | The form of the pin-eligibility result | Studio | Part B proposal | OPEN | — | FU-035 |
| STUDIO-FU-039 | PART_B_OPEN_ITEM | 003 | docs/spec/studio-003/DISCOVERY_MODEL.md section 10 | How the listing is ordered | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-040 | PART_B_OPEN_ITEM | 003 | docs/spec/studio-003/MATURITY_MODEL.md section 10 | How the register carries per-layer evidence | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-041 | PART_B_OPEN_ITEM | 003 | docs/spec/studio-003/MATURITY_MODEL.md section 10 | How a maturity inconsistency is encoded and reported | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-042 | PART_B_OPEN_ITEM | 003 | docs/spec/studio-003/MATURITY_MODEL.md section 10 | How the SDK version observed is recorded | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-043 | PART_B_OPEN_ITEM | 003 | docs/spec/studio-003/MATURITY_MODEL.md section 10 | Which owner records count as a support statement for layer 5 | Owner | Part B proposal | OPEN | — | — |
| STUDIO-FU-044 | PART_B_OPEN_ITEM | 002, 003 | planning/tasks/KOS-STUDIO-002/PART_A_REVIEW.md limitation 3; docs/spec/studio-002/PROJECT_CONTRACT.md section 7; docs/spec/studio-002/DIAGNOSTICS_AND_VALIDATION.md section 4 | The TOML encoding and the `STUDIO-` codes are proposals that acceptance endorsed as direction, not as an approved schema; Part B confirms or changes them by owner decision | Owner | Part B proposal | OPEN | — | FU-008, FU-022 |
| STUDIO-FU-045 | PART_B_OPEN_ITEM | 003 | planning/tasks/KOS-STUDIO-003/PART_A_REVIEW.md limitation 2; register section 3 | Layers 3 to 5 record no evidence for any contract; owner records exist that were not verified (Sense release note and completion record, Motion and Mind completion records) and are leads | Studio | Part B proposal or next register re-verification | OPEN | — | — |
| STUDIO-FU-046 | PART_B_OPEN_ITEM | 003 | planning/tasks/KOS-STUDIO-003/PART_A_REVIEW.md limitation 5; planning/tasks/KOS-STUDIO-003/TASK.md dependencies | 003 uses the proposed 002 project contract as an input; any incompatible change is reconciled before implementation | Studio | Part B proposal | OPEN | — | — |
| STUDIO-FU-047 | UPSTREAM_OBSERVATION | 003 | Register section 4 item 1 | Motion records DRAFT and Mind records PROPOSED for the same not-approved state; the terms differ | Upstream owner (raised by the owner) | Owner's choice | OPEN | — | — |
| STUDIO-FU-048 | UPSTREAM_OBSERVATION | 003 | Register section 4 item 2 | The Mind tag v0.1.0 and the accepted task KOS-MIND-001 could be misread as approval of a contract the owner records as PROPOSED | Upstream owner (raised by the owner) | Owner's choice | OPEN | — | — |
| STUDIO-FU-049 | UPSTREAM_OBSERVATION | 003 | Register section 4 item 3 | The Skill repository has no contract version or schema, so no version can be recorded | Upstream owner (raised by the owner) | Skill contract work | OPEN | — | FU-002 |
| STUDIO-FU-050 | UPSTREAM_OBSERVATION | 003 | Register section 4 item 5 | Core declares no contract status in the Kritva terms; relevant only if Studio ever depends on Core | Upstream owner (raised by the owner) | A Studio dependency on Core | OPEN | — | FU-002 |
| STUDIO-FU-051 | PLANNING_DEPENDENCY | 002, 003 | Register section 4 item 4; planning/OPEN_DECISIONS.md OD-04; both review records | The SDK has a preview tag (`v0.1.0rc1`, 2026-12-24, kritva-program D-241) but no release, and no installable package has been verified; Part B needs a compatible released SDK | Owner | SDK release | OPEN | — | FU-006, FU-015 |
| STUDIO-FU-052 | PLANNING_DEPENDENCY | 002, 003 | planning/OPEN_DECISIONS.md OD-06 | Status-source onboarding (OD-06) is open | Owner | First credit request | RESOLVED | kritva-program D-224 (amends the D-201 timing of OD-06); `status/status.json` added in this repository; the OD-06 row records D-224 (OPEN_DECISIONS.md is in KOS-STUDIO-001's credited scope, so the status report is refreshed after that change) | — |
| STUDIO-FU-053 | PLANNING_DEPENDENCY | 003 | planning/OPEN_DECISIONS.md OD-09 | Simulation integration timing (OD-09) is open | Owner | Simulation placement decision | OPEN | — | — |
| STUDIO-FU-054 | PLANNING_DEPENDENCY | 002, 003 | planning/OPEN_DECISIONS.md OD-13 | Release and distribution (OD-13) is open | Owner | First release | OPEN | — | — |
| STUDIO-FU-055 | PLANNING_DEPENDENCY | 002, 003 | planning/TASKS.md KOS-STUDIO-004 | KOS-STUDIO-004 stays unallocated until the program's D-144 re-plan of M4 resolves its scope | Owner | D-144 re-plan of M4 | RESOLVED | kritva-program D-201 (allocates KOS-STUDIO-004 to V2-M4 as a planning target and sets its scope: the CLI inventory, project and workspace workflows, the sample-project workflow and user documentation) | — |
| STUDIO-FU-056 | PLANNING_DEPENDENCY | 003 | Register section 2 (Simulation); kritva-program D-144 | Simulation placement is open; the register records Simulation as NOT_AVAILABLE | Owner | Simulation placement decision | OPEN | — | FU-002, FU-053 |
| STUDIO-FU-057 | EDITORIAL | 003 | Register snapshot of 2026-11-29; DEPENDENCY_REGISTER_RULE.md section 6 | Re-verify the register: its evidence is stale from 2027-02-27 (90 days after 2026-11-29) and sooner if an upstream status or version changes | Studio | 2027-02-27, or an upstream change | OPEN | — | FU-045 |
| STUDIO-FU-058 | EDITORIAL | 003 | planning/tasks/KOS-STUDIO-003/PART_A_REVIEW.md limitation 3; docs/spec/studio-003/MATURITY_MODEL.md section 9 | The first-release reading table repeats facts the register holds and can drift; remove it or keep it aligned (no normative change) | Studio | Next change to MATURITY_MODEL or the register | OPEN | — | — |

## Source reconciliation

Every item in the sources below is mapped to a row. There are 46 source items in the ten "Open items for Part B" sections; they became 41 rows (FU-003 to FU-043) because five groups of duplicates were merged: version-range syntax (two sources, FU-003), diagnostic code names (three, FU-008), the test harness (two, FU-012), the register's shipped encoding (two, FU-029) and how Studio finds the register snapshot (two, FU-030). Row FU-034 (an early-warning threshold) comes from a sentence in DEPENDENCY_REGISTER_RULE section 10, not from an item in a list.

| Source | Rows |
|---|---|
| studio-002 COMPATIBILITY_AND_MIGRATION section 7 (4 items) | FU-003 to FU-006 |
| studio-002 DIAGNOSTICS_AND_VALIDATION section 10 (6 items) | FU-007 to FU-012 |
| studio-002 ENVIRONMENT section 9 (5 items) | FU-013 to FU-017 |
| studio-002 LIFECYCLE section 10 (4 items) | FU-018 to FU-021 |
| studio-002 PROJECT_CONTRACT section 11 (5 items, one shared with COMPATIBILITY_AND_MIGRATION) | FU-003, FU-022 to FU-025 |
| studio-003 CONTRACT_STATES_AND_BEHAVIOUR section 5 (3 items) | FU-026 to FU-028 |
| studio-003 DEPENDENCY_REGISTER_RULE section 10 (5 items and a sentence) | FU-029 to FU-034 |
| studio-003 DISCOVERY_DIAGNOSTICS_AND_SCENARIOS section 7 (4 items) | FU-008, FU-012, FU-035, FU-036 |
| studio-003 DISCOVERY_MODEL section 10 (6 items) | FU-008, FU-029, FU-030, FU-037 to FU-039 |
| studio-003 MATURITY_MODEL section 10 (4 items) | FU-040 to FU-043 |
| KOS-STUDIO-002 review: limitations 1 to 4 | 1 is a statement that nothing is implemented (no row); 2 is covered by the rows above; 3 is FU-044; 4 is FU-051 and the Part B gate |
| KOS-STUDIO-003 review: limitations 1 to 7 | 1 is a statement that nothing is implemented (no row); 2 is FU-045; 3 is FU-058; 4 is covered by the rows above; 5 is FU-046; 6 is FU-057; 7 is FU-051 and the Part B gate |
| Register section 4: observations 1 to 5 | FU-047, FU-048, FU-049, FU-051, FU-050 |
| OPEN_DECISIONS.md open rows, and the KOS-STUDIO-004 allocation | FU-052 to FU-055 |
| Simulation placement (register section 2; the Simulation part of accepted limitation FU-002) | FU-056 |
| The two accepted limitations | FU-001, FU-002 |

## Maintenance

Rows are added or closed only by a pull request in kritva-studio. A pull request that closes a row cites its reference in the row. Before any Part B approval proposal is prepared, the author re-reads this file and the OPEN rows it lists (rule 6). Adding a row for an item found later is always allowed; removing or rewriting an accepted limitation is not (rule 3).
