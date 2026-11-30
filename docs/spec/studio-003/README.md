# KOS-STUDIO-003 Part A: Capability Discovery and Integration Specification

**Status:** PROPOSED, complete specification. Acceptance of Part A is the owner's decision and is recorded in kritva-program, not in this file. This is the Part A specification of [KOS-STUDIO-003](../../../planning/tasks/KOS-STUDIO-003/TASK.md), approved as a specification task only (D-176). It is documents only: no code, no schema files, no CLI, no implementation. Part B, the implementation, is not approved and not started; it needs its own owner approval, a compatible released SDK and tests that run on its evidence commit. Nothing here is in a program baseline or credit-bearing, and nothing here authorises Part B.

The specification was delivered in two pull requests. The first added this index, [DISCOVERY_MODEL.md](DISCOVERY_MODEL.md) and [MATURITY_MODEL.md](MATURITY_MODEL.md). The second added [DEPENDENCY_REGISTER_RULE.md](DEPENDENCY_REGISTER_RULE.md), a refreshed register, [CONTRACT_STATES_AND_BEHAVIOUR.md](CONTRACT_STATES_AND_BEHAVIOUR.md) and [DISCOVERY_DIAGNOSTICS_AND_SCENARIOS.md](DISCOVERY_DIAGNOSTICS_AND_SCENARIOS.md), and completed the traceability below.

## Normative terms

In these documents MUST, MUST NOT, SHOULD, SHOULD NOT and MAY state requirements on a future implementation of this specification, and only if the owner accepts it. They are proposals, not facts about an existing system. "Illustrative" marks an example that is not a normative schema.

## Decisions applied

| Decision | Applied as |
|---|---|
| OD-04 | The SDK is the only integration boundary; no canonical schema is vendored |
| OD-08 | Control Plane integration only through the SDK, and only once a Control Plane contract is approved |
| OD-10 | No plugin or extension mechanism in the first release |
| OD-11 | No Studio telemetry in the first release |
| OD-17 | Maturity reuses the existing Kritva contract status terms; this specification adds no term (MATURITY_MODEL section 8) |

## Documents

| Document | Subject | Pull request |
|---|---|---|
| [DISCOVERY_MODEL.md](DISCOVERY_MODEL.md) | What discovery is, the authority and evidence model, the listing, the relationship to a project, the read-only rules | PR1 |
| [MATURITY_MODEL.md](MATURITY_MODEL.md) | The five maturity layers, what counts as evidence, the vocabulary | PR1 |
| [DEPENDENCY_REGISTER_RULE.md](DEPENDENCY_REGISTER_RULE.md) | The register format, evidence rules, freshness and maintenance | PR2 |
| [CONTRACT_STATES_AND_BEHAVIOUR.md](CONTRACT_STATES_AND_BEHAVIOUR.md) | What Studio shows and does for each contract state | PR2 |
| [DISCOVERY_DIAGNOSTICS_AND_SCENARIOS.md](DISCOVERY_DIAGNOSTICS_AND_SCENARIOS.md) | Discovery diagnostics on the 002 record, and scenarios | PR2 |

## Boundaries

| Concern | Owner |
|---|---|
| Discovery, maturity, the register, and what a frontend must be able to show | KOS-STUDIO-003 (this specification) |
| The project manifest, `required_capabilities`, `contract_requirements`, the compatibility outcomes and the diagnostic record | KOS-STUDIO-002 ([specification](../studio-002/README.md)); this specification reuses them and never redefines them |
| CLI commands, command-line presentation, exit codes, selection and onboarding | KOS-STUDIO-004 |
| Architecture and system boundaries | KOS-STUDIO-001 ([ARCHITECTURE.md](../../../ARCHITECTURE.md)) |
| Contract definitions, schemas and models, and the status of each contract | The owning capability repositories; the SDK for what it supports |

## Traceability

| Requirement | Subject | Section |
|---|---|---|
| STUDIO-FR-05 | List capabilities with owning repository, contract version, approval status and compatibility with the project | DISCOVERY_MODEL sections 5 to 7 |
| STUDIO-FR-06 | A draft, proposed or not-available contract is shown with that status and never presented as usable or pinned | DISCOVERY_MODEL sections 4 and 6; CONTRACT_STATES_AND_BEHAVIOUR sections 2 to 4 |
| STUDIO-FR-07 | Validation through the SDK; upstream codes unchanged (shared with KOS-STUDIO-002) | DISCOVERY_MODEL section 4.2; DISCOVERY_DIAGNOSTICS_AND_SCENARIOS sections 2 to 5 |
| STUDIO-FR-14 | Maturity in layers, never a single available flag | MATURITY_MODEL sections 2 to 6 |
| STUDIO-NFR-07 | No upstream contract is redefined; gaps are raised with the owner | DISCOVERY_MODEL sections 8 and 9; DEPENDENCY_REGISTER_RULE section 8 |
| STUDIO-NFR-10 | Capabilities only through the SDK; no vendored canonical schema | DISCOVERY_MODEL sections 4 and 8 |

Acceptance criteria AC-001 to AC-015 are in [planning/tasks/KOS-STUDIO-003/ACCEPTANCE_CRITERIA.md](../../../planning/tasks/KOS-STUDIO-003/ACCEPTANCE_CRITERIA.md).

| Criterion | Addressed in |
|---|---|
| AC-001 Discovery through the SDK, traced to the contracts | DISCOVERY_MODEL sections 4 and 5 |
| AC-002 Upstream dependencies with owner, version, status, exact revision and date | DEPENDENCY_REGISTER_RULE sections 3 and 4; the register |
| AC-003 Layered maturity, never a single flag | MATURITY_MODEL sections 2 and 3 |
| AC-004 The listing | DISCOVERY_MODEL section 6 |
| AC-005 Draft, proposed and not-available contracts unpinned and shown with their status | CONTRACT_STATES_AND_BEHAVIOUR sections 3.3 to 3.5 |
| AC-006 Existing status terms; additions with their decision | MATURITY_MODEL section 8 (none added) |
| AC-007 Behaviour and the next step for missing, draft, unavailable and incompatible | CONTRACT_STATES_AND_BEHAVIOUR sections 3.2, 3.3, 3.5 and 3.6 |
| AC-008 First scope limited to approved contracts and the SDK | DISCOVERY_MODEL section 9; the register |
| AC-009 No upstream contract redefined | DISCOVERY_MODEL section 8; DEPENDENCY_REGISTER_RULE section 8 |
| AC-010 A way to keep the register current | DEPENDENCY_REGISTER_RULE sections 6 and 7 |
| AC-011 Each assigned requirement traced | The table above |
| AC-012 No implementation or readiness claim; Part B gated | This README; every document status line |
| AC-013 Owner approval of the specification work | An owner action; recorded in the program, not by this specification |
| AC-014 Read-only and fail-safe | DISCOVERY_MODEL section 8; DISCOVERY_DIAGNOSTICS_AND_SCENARIOS DS-23 |
| AC-015 Scope or acceptance change mirrored in kritva-program | A program action when the owner accepts Part A |

Every criterion that is a design or documentation matter is addressed by the complete specification; whether each is met is for the owner's Part A review.

## Out of scope

Any code, schema file, CLI command design, runtime, storage engine or telemetry; defining or changing any SDK, Sense, Motion, Mind, Skill or Control Plane interface; pinning any draft or proposed contract; any claim of implementation, runtime or release readiness, safety or physical validation.
