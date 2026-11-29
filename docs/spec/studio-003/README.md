# KOS-STUDIO-003 Part A: Capability Discovery and Integration Specification

**Status:** PROPOSED, first of two pull requests. This is the Part A specification of [KOS-STUDIO-003](../../../planning/tasks/KOS-STUDIO-003/TASK.md), approved as a specification task only (D-176). It is documents only: no code, no schema files, no CLI, no implementation. Part B, the implementation, is not approved and not started. Nothing here is accepted by the owner, in a program baseline, or credit-bearing.

This pull request contains this index, [DISCOVERY_MODEL.md](DISCOVERY_MODEL.md) and [MATURITY_MODEL.md](MATURITY_MODEL.md). A second pull request adds the dependency register rule and a refreshed register, the behaviour for contracts that are missing, draft, proposed, unavailable, incompatible, in conflict or stale, the discovery diagnostics and scenarios, and completes the traceability below. Until then the rows marked "PR2" are placeholders for documents that do not exist yet.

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
| DEPENDENCY_REGISTER_RULE.md | The register format, evidence rules, freshness and maintenance | PR2 |
| CONTRACT_STATES_AND_BEHAVIOUR.md | What Studio shows and does for each contract state | PR2 |
| DISCOVERY_DIAGNOSTICS_AND_SCENARIOS.md | Discovery diagnostics on the 002 record, and scenarios | PR2 |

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
| STUDIO-FR-06 | A draft, proposed or not-available contract is shown with that status and never presented as usable or pinned | DISCOVERY_MODEL sections 4 and 6; CONTRACT_STATES_AND_BEHAVIOUR (PR2) |
| STUDIO-FR-07 | Validation through the SDK; upstream codes unchanged (shared with KOS-STUDIO-002) | DISCOVERY_MODEL section 4.2; DISCOVERY_DIAGNOSTICS_AND_SCENARIOS (PR2) |
| STUDIO-FR-14 | Maturity in layers, never a single available flag | MATURITY_MODEL sections 2 to 6 |
| STUDIO-NFR-07 | No upstream contract is redefined; gaps are raised with the owner | DISCOVERY_MODEL sections 8 and 9 |
| STUDIO-NFR-10 | Capabilities only through the SDK; no vendored canonical schema | DISCOVERY_MODEL sections 4 and 8 |

Acceptance criteria AC-001 to AC-015 are in [planning/tasks/KOS-STUDIO-003/ACCEPTANCE_CRITERIA.md](../../../planning/tasks/KOS-STUDIO-003/ACCEPTANCE_CRITERIA.md). PR1 addresses AC-001, AC-003, AC-004, AC-006, AC-008, AC-009, AC-012 and AC-014; AC-002, AC-005, AC-007, AC-010 and AC-011 follow in PR2, which also completes the traceability. AC-013 and AC-015 are owner and program actions after the specification is complete.

## Out of scope

Any code, schema file, CLI command design, runtime, storage engine or telemetry; defining or changing any SDK, Sense, Motion, Mind, Skill or Control Plane interface; pinning any draft or proposed contract; any claim of implementation, runtime or release readiness, safety or physical validation.
