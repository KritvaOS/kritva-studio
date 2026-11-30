# KOS-STUDIO-002 Part A: Workspace and Project Lifecycle Specification

**Status:** PROPOSED, complete specification. Acceptance of Part A is the owner's decision and is recorded in kritva-program, not in this file. This is the Part A specification of [KOS-STUDIO-002](../../../planning/tasks/KOS-STUDIO-002/TASK.md), approved as a specification task only (D-176). It is documents only: no code, no schema files, no implementation. Part B, the implementation, is not approved and not started; it needs its own owner approval, a compatible released SDK and tests that run on its evidence commit. Nothing here is in a program baseline or credit-bearing, and nothing here authorises Part B.

The specification was delivered in two pull requests. The first added this index, [PROJECT_CONTRACT.md](PROJECT_CONTRACT.md) and [LIFECYCLE.md](LIFECYCLE.md). The second added [COMPATIBILITY_AND_MIGRATION.md](COMPATIBILITY_AND_MIGRATION.md), [ENVIRONMENT.md](ENVIRONMENT.md) and [DIAGNOSTICS_AND_VALIDATION.md](DIAGNOSTICS_AND_VALIDATION.md) and completed the traceability below.

## Normative terms

In these documents MUST, MUST NOT, SHOULD, SHOULD NOT and MAY state requirements on a future implementation of this specification, and only if the owner accepts it. They are proposals, not facts about an existing system. "Illustrative" marks an example that is not a normative schema.

## Decisions applied

| Decision | Applied as |
|---|---|
| OD-03, OD-14 | Python on Ubuntu Linux; the SDK constraint of Python 3.12 or later applies (STUDIO-NFR-11) |
| OD-04 | The SDK is consumed with a declared version range and no vendored schemas; Part B is blocked until a compatible SDK release exists |
| OD-05 | Plain, versioned project files with the schema described in this repository |
| OD-15 | The project environment is an outcome with stated limits, not an environment manager |
| OD-16 | The robot or target profile is an optional field validated for shape only |
| OD-17 | Maturity terms reuse the existing Kritva contract status terms (owned by KOS-STUDIO-003) |

## Documents

| Document | Subject | Pull request |
|---|---|---|
| [PROJECT_CONTRACT.md](PROJECT_CONTRACT.md) | Workspace and project layout, file ownership, naming, the manifest model | PR1 |
| [LIFECYCLE.md](LIFECYCLE.md) | States, transitions, atomicity, failure and recovery | PR1 |
| [COMPATIBILITY_AND_MIGRATION.md](COMPATIBILITY_AND_MIGRATION.md) | Format versioning, the compatibility policy, migration | PR2 |
| [ENVIRONMENT.md](ENVIRONMENT.md) | The project environment outcome and its limits | PR2 |
| [DIAGNOSTICS_AND_VALIDATION.md](DIAGNOSTICS_AND_VALIDATION.md) | Diagnostic record, SDK mapping, validation scenarios | PR2 |

## Boundaries

| Concern | Owner |
|---|---|
| Workspace, project, manifest, lifecycle, compatibility, migration, environment, diagnostics requirements | KOS-STUDIO-002 (this specification) |
| How capabilities are discovered, how maturity is established, the contract dependency register | KOS-STUDIO-003; this specification only references it |
| CLI commands, command-line presentation, exit codes, templates, onboarding and tutorials | KOS-STUDIO-004 |
| Architecture and system boundaries | KOS-STUDIO-001 ([ARCHITECTURE.md](../../../ARCHITECTURE.md)) |
| Canonical capability schemas and models | The owning capability repositories and the SDK |

This specification states how a project declares the capabilities it needs and the contract versions it pins. KOS-STUDIO-003 owns how those contracts are discovered and how their maturity is established. The two specifications reference each other and never define the same contract metadata twice.

## Traceability

| Requirement | Subject | Section |
|---|---|---|
| STUDIO-FR-01 | Create, open and list projects from plain, versioned files | PROJECT_CONTRACT sections 3 to 7; LIFECYCLE section 5 |
| STUDIO-FR-02 | Target contract versions recorded; unsupported or missing version rejected | PROJECT_CONTRACT section 6; COMPATIBILITY_AND_MIGRATION |
| STUDIO-FR-03 | Defined lifecycle states; failed transitions leave the project recoverable | LIFECYCLE sections 2 to 8 |
| STUDIO-FR-04 | Migrate from an older supported format, or refuse | PROJECT_CONTRACT sections 6 and 8; COMPATIBILITY_AND_MIGRATION |
| STUDIO-FR-07 | Validation through the SDK's typed models; upstream error codes unchanged | PROJECT_CONTRACT section 6; DIAGNOSTICS_AND_VALIDATION |
| STUDIO-FR-11 | Declare, create and inspect an isolated Python environment; not a package manager | PROJECT_CONTRACT section 6; ENVIRONMENT |
| STUDIO-FR-12 | Optional robot or target profile, shape only | PROJECT_CONTRACT section 6 |
| STUDIO-NFR-08 | Portable, reproducible project from plain files | PROJECT_CONTRACT section 9 |
| STUDIO-NFR-09 | No silent modification of project configuration | PROJECT_CONTRACT section 8; LIFECYCLE section 9 |
| STUDIO-NFR-10 | Capabilities only through the SDK; no vendored canonical schema | PROJECT_CONTRACT section 6; DIAGNOSTICS_AND_VALIDATION section 7 |
| STUDIO-NFR-11 | Respect the SDK's Python version and dependency constraints | PROJECT_CONTRACT section 6 |

Acceptance criteria AC-001 to AC-014 are in [planning/tasks/KOS-STUDIO-002/ACCEPTANCE_CRITERIA.md](../../../planning/tasks/KOS-STUDIO-002/ACCEPTANCE_CRITERIA.md). Every criterion is addressed by the complete specification; whether each is met is for the owner's Part A review. PR1 covered AC-001, AC-002, AC-004 (project side), AC-007 and AC-010 in part; PR2 covered AC-003, AC-005, AC-006, AC-008 and AC-013 and completed the rest.

## Out of scope

Any code, schema file, template, CLI command design, runtime, storage engine or journal format; capability discovery and maturity (KOS-STUDIO-003); any claim of release readiness, safety or physical validation.
