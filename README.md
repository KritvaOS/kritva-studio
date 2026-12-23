# Kritva Studio

> Developer workbench for building on the Kritva Open Robotic Computing Platform. This repository is in planning: no Studio code exists yet.

| Property | Value |
|---|---|
| Project | KritvaOS |
| Repository | `KritvaOS/kritva-studio` |
| Repository Type | Application (planned developer tool) |
| Visibility Class | PUBLIC (owner decision, 2026-11-29, interim D-047 not independent; kritva-program record D-172; no release review is recorded) |
| GitHub Setting | PUBLIC, the same as the class; OWNER-ATTESTED, UNVERIFIED: no independent check of the setting and no verification date is recorded here |
| Lifecycle Status | PLANNING |
| Repository Owner | Project owner |
| Architecture | [ARCHITECTURE.md](ARCHITECTURE.md) (approved direction for [KOS-STUDIO-001](planning/tasks/KOS-STUDIO-001/TASK.md); task COMPLETE here and accepted in kritva-program D-219) |
| Milestones | [planning/MILESTONE.md](planning/MILESTONE.md) (local mapping; none allocated or closed) |
| Tasks | [planning/TASKS.md](planning/TASKS.md) (KOS-STUDIO-001 COMPLETE, accepted in kritva-program D-219; KOS-STUDIO-002 and 003 APPROVED_PLAN with Part A accepted; KOS-STUDIO-004 proposed; no implementation started) |
| Acceptance Criteria | [planning/tasks/](planning/tasks/KOS-STUDIO-001/ACCEPTANCE_CRITERIA.md) (one file per task) |
| Status Reporting | [status/status.json](status/status.json) (schema 2.0), registered as a program status source under kritva-program D-224 |
| License | [LICENSE](LICENSE) (Apache-2.0) |

## Purpose and Scope

Kritva Studio is the planned developer workbench for Kritva: workspace and project handling, discovery of the capabilities a project can use, and developer workflows on top of them. It consumes the contracts that the other Kritva components own. It does not redefine them.

This repository currently holds planning records only. A proposal here is not an approved program task or milestone, and nothing here claims implementation, test results or release readiness.

## Position in the KritvaOS Ecosystem

Studio sits at the developer end of the platform. It is expected to use the Kritva SDK and the approved Sense, Motion, Mind and Skill contracts, and to reach the Control Plane and simulation only through approved interfaces. These relationships are the approved direction of [KOS-STUDIO-001](planning/tasks/KOS-STUDIO-001/TASK.md) (kritva-program D-171); they are not integrations that exist.

Placement history: kritva-program D-144 placed Studio inside `kritvaos-community`; D-166 (2026-11-29) superseded that for Studio and registered this repository. The owner confirmed the split on 2026-12-22: Studio implementation belongs in this repository and Studio planning and acceptance in kritva-program (see Ownership and Escalation).

## Documents to Read First

[AGENTS.md](AGENTS.md) for agent and contributor rules, [planning/TASKS.md](planning/TASKS.md) for the task register, [planning/README.md](planning/README.md) for how planning records are organised, and the KOS-STUDIO-001 deliverables: [ARCHITECTURE.md](ARCHITECTURE.md), [REQUIREMENTS.md](REQUIREMENTS.md), [planning/OPEN_DECISIONS.md](planning/OPEN_DECISIONS.md) and [planning/IMPLEMENTATION_PLAN.md](planning/IMPLEMENTATION_PLAN.md). Their direction is owner-approved (D-171); choices not marked DECIDED stay proposals.

## Repository Structure and File Responsibilities

| Path | Responsibility |
|---|---|
| `ARCHITECTURE.md`, `REQUIREMENTS.md` | Studio architecture and requirements (KOS-STUDIO-001; approved direction, D-171) |
| `planning/` | Task register, milestone mapping, dependency register, open decisions, implementation plan, and one folder per task with its definition and acceptance criteria |
| `scripts/` | Planning check, status report check, README check, commit-message, commit-format, merge-conflict-marker and action-pin checks |
| `tests/` | Tests for those scripts |
| `.github/` | Code owners, pull request template and workflows |

## Architecture

The architecture is in [ARCHITECTURE.md](ARCHITECTURE.md): a local developer workbench with a headless core, contract-first and SDK-mediated. The owner approved its direction for KOS-STUDIO-001 (D-171); only the positions marked DECIDED there are decisions.

## Milestones and Implementation Plan

The program records `V2-M1` (phase STUDIO, planning target 2026-12-31) in kritva-program. A repository milestone for Studio is not yet registered there; [planning/MILESTONE.md](planning/MILESTONE.md) explains the local mapping and why it is provisional.

## Status Reporting and Program Integration

This repository reports task facts in [status/status.json](status/status.json) (see [status/README.md](status/README.md)); today that is KOS-STUDIO-001, COMPLETE. kritva-program owns the baseline, approvals and generated progress views, and this repository never changes them. Studio counts in program status once kritva-program registers this report as a source (D-224). The 45 validation scenarios of the Part A specifications (VS-01 to VS-20 and DS-01 to DS-25) are defined but not executed: 0 of 45 have run, no harness exists, and no validation is claimed; personas are not defined and are to be decided by the Owner (see [status/README.md](status/README.md), audit finding KCI-STUDIO-04).

## Dependencies and Interfaces

Studio will consume approved, versioned contracts owned by Sense, Motion, Mind, Skill, the SDK and the Control Plane. Draft contracts stay unpinned. The dependency record is part of KOS-STUDIO-003.

## Tasks and Acceptance Criteria

KOS-STUDIO-001 is COMPLETE in this repository (plan and architecture direction approved by the owner on 2026-11-29; evidence in [planning/tasks/KOS-STUDIO-001/EVIDENCE.md](planning/tasks/KOS-STUDIO-001/EVIDENCE.md)); the owner accepted it in kritva-program D-219 (2026-12-08), and it is in the program baseline from v19 (D-220). KOS-STUDIO-002 and KOS-STUDIO-003 are APPROVED_PLAN for Part A, the specification, only (owner, 2026-11-29); KOS-STUDIO-004 is PROPOSED; neither is in the program baseline. These planning records carry no weight or credit (credit is recorded only in kritva-program) and do not authorise implementation. See [planning/TASKS.md](planning/TASKS.md). The Part A specifications of KOS-STUDIO-002 and KOS-STUDIO-003 are in [docs/spec/](docs/spec/); the owner accepted both on 2026-11-30 (kritva-program D-188). They are documents only.

## Toolchain and Development Workflow

There is no build or runtime yet. The only tooling is the planning, status report, README, commit-message, commit-format, merge-conflict-marker and action-pin checks; `make check` runs the planning, status report and README checks and the checkers' unit tests, and the commit checks run in CI on each pull request (`make commit-format` runs the format check locally; the `commit-message-check` workflow also runs `scripts/security/check_conflict_markers.py` over the files a pull request changes, and `scripts/security/check_action_pins.py`, which fails when a workflow `uses:` reference is not pinned to a full commit SHA with a version comment).

## Build, Test, Regression and Validation

`make check` runs `scripts/check_planning.py`, `scripts/check_status.py` (validates `status/status.json` against its schema), the README check and the unit tests. A passing check shows that the planning records are well-formed. It does not show that any Studio feature exists or works.

## Git Workflow and Review

Work on a branch and open a pull request; do not push to `main`. Commit messages use `type(scope): summary` with exactly one `Task:` or `Tasks:` footer (`Tasks: None (reason)` only for docs or chore). Do not add AI-session trailers. See [CONTRIBUTING.md](CONTRIBUTING.md).

Every push command is given with its pull-request title and body (see the rule in [CONTRIBUTING.md](CONTRIBUTING.md)).

## Safety and Security

Never commit credentials, tokens, private keys, production data or personal data. See [SECURITY.md](SECURITY.md). Studio is a developer tool and makes no safety or physical-validation claim.

## Release and Versioning

No release exists and none is planned in this repository yet. Release rules will be defined when the owner approves an implementation plan.

## Ownership and Escalation

The project owner decides scope, architecture and releases; AI advice is advisory only. Security issues go through the private route in [SECURITY.md](SECURITY.md).

Where Studio work lives (owner decision of 2026-12-22: "Keep Studio implementation in `kritva-studio` and planning/acceptance in `kritva-program`."; audit finding KCI-X-08):

| Concern | Repository | What it holds |
|---|---|---|
| Studio implementation | `kritva-studio` (this repository) | Studio code, tests and build, once the owner approves an implementation plan, and the Studio task definitions, specifications, evidence and status report that exist here today. Studio is implemented in no other repository |
| Studio planning and acceptance | [kritva-program](https://github.com/KritvaOS/kritva-program) | The authoritative planning and acceptance records for Studio: decisions, the program baseline and plan register, approvals, task acceptance, credit and milestone closure. The task definitions, review evidence and status report kept here feed those records and do not replace them |

This states where the work belongs. It does not approve or start implementation: Part B of KOS-STUDIO-002 and KOS-STUDIO-003 stays unapproved and not started, and no Studio code exists.

## Related Repositories and References

[kritva-program](https://github.com/KritvaOS/kritva-program) (decisions, baseline, approvals), [kritvaos-community](https://github.com/KritvaOS/kritvaos-community), [kritva-sdk](https://github.com/KritvaOS/kritva-sdk), and the Sense, Motion, Mind and Skill repositories under `KritvaOS`.

## License

Apache-2.0. See [LICENSE](LICENSE).
