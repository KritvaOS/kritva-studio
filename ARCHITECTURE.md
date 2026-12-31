# Kritva Studio Architecture

**Status:** APPROVED DIRECTION for KOS-STUDIO-001 (owner, 2026-11-29, interim D-047, not independent). The task is not complete or accepted and no implementation exists. Choices marked DECIDED were decided by the owner; every other choice stays a proposal with the alternatives it was weighed against, and open items are in [planning/OPEN_DECISIONS.md](planning/OPEN_DECISIONS.md).

## Purpose and position

Kritva Studio is the developer workbench of the Kritva platform. It helps a developer create a robot-application project, discover which approved capabilities the project can use, validate the project against those capabilities' contracts, and (later) run it in simulation or against the Control Plane and review results.

**Proposed first release: a local developer workbench, contract-first edition.** It is useful with no robot, simulator, Control Plane or live telemetry. It covers workspaces, projects created from versioned templates, a project manifest, discovery of locally available approved contracts, validation of a project's declarations against supported contract versions, a command-line interface, at least one verified runnable offline starter project, a limited project Python environment, and documentation. Simulation, physical-robot deployment, live telemetry and Control Plane integration are deferred. A graphical IDE, visual workflow editor, robot dashboard, simulator UI and deployment manager are not part of the first release.

Studio sits at the developer end of the stack and consumes what the other components own. In the Community architecture Studio is drawn above the SDK ("Studio uses SDK"), and the SDK reaches the Control Plane over a versioned API.

```text
Developer
   |
Kritva Studio  (this repository)
   +-- front-ends (CLI first; others deferred)
   +-- Studio Core (headless)
   |     workspace and project | capability registry | validation | templates and docs
   +-- extension points (none implemented): simulation, Control Plane, telemetry
   |
Kritva SDK  (kritva-sdk; contract-first typed models and validators)
   |
Approved, versioned contracts owned by Sense, Motion, Mind, Skill, Control Plane API
```

## Principles

1. **Contract-first.** Studio consumes approved, versioned contracts and never redefines them. A draft, proposed or not-available contract is shown as such and is never relied on or pinned.
2. **Through the SDK.** The SDK is Studio's supported integration boundary to Kritva capabilities. Studio consumes versioned SDK interfaces and contract metadata. It may validate project-level declarations, but it does not vendor or maintain its own copies of canonical capability schemas, does not implement competing capability models, and does not redefine or own a capability contract. If a needed SDK interface does not exist yet, the dependency is recorded as BLOCKED or NOT_AVAILABLE; Studio does not build a substitute, and the gap is raised with the owning repository.
3. **Headless core, thin front-ends.** All behaviour lives in a front-end-independent core so a CLI, a desktop shell, a web UI or an editor extension can sit on top without duplicating logic. Only the first front-end is in scope for the first release.
4. **Local first.** Studio's workspace, project-management and contract-validation workflows must work locally, with no live robot, simulator or Control Plane connection. This does not mean every capability can run offline.
5. **Honest evidence.** Simulation output is labelled simulation and is never physical or safety validation. Studio makes no real-time or safety guarantee.
6. **Secrets stay out.** Studio never stores or ships Control Plane or provider credentials in this repository, and any future credential handling goes through the SDK and the owning service.

## Decisions and proposals

DECIDED means the owner adopted the position (see [planning/OPEN_DECISIONS.md](planning/OPEN_DECISIONS.md)). PROPOSED and OPEN positions are not decisions. Only the owner decides.

| Decision | Proposed position | Status |
|---|---|---|
| Core and front-end separation | Headless Studio Core | APPROVED DIRECTION |
| First interface | CLI, justified by early validation needs and CI testability | DECIDED (OD-02) |
| Implementation language | Python, to match the SDK | DECIDED (OD-03) |
| Project configuration | Versioned plain files, inspectable and diff-friendly, never modified silently; schema in this repository | DECIDED (OD-05) |
| Capability integration | SDK-mediated; consume the SDK with a supported version range, no vendored schemas; blocked until an SDK release exists | DECIDED (OD-04) |
| Initial developer platform | Ubuntu Linux | DECIDED (OD-14) |
| Desktop UI | Deferred extension point, no date | PROPOSED |
| Editor integration (for example VS Code) | Deferred extension point, no date | PROPOSED |

## Proposed components

| Component | Responsibility | Task |
|---|---|---|
| Workspace and project manager | Project structure, project manifest (identity, version, requirements, capabilities, optional target profile), lifecycle states, migration | KOS-STUDIO-002 |
| Project environment | Declare, create and inspect an isolated Python environment per project. It is not a general package manager. | KOS-STUDIO-002 |
| Capability registry | Discovers locally available approved contracts through the SDK, and reports version, maturity and compatibility | KOS-STUDIO-003 |
| Validation engine | Validates project configuration, payloads and fixtures through SDK models | KOS-STUDIO-002, 003 |
| Templates and documentation | Starter projects, sample-project workflow, developer documentation | KOS-STUDIO-004 |
| CLI front-end | First front-end over Studio Core | KOS-STUDIO-004 |
| Extension points | Simulation adapter, Control Plane client (through the SDK), telemetry and result viewer | Not scheduled; each waits for an approved upstream contract |

## What Studio is not

Studio is not a second runtime, orchestration engine, simulator, Control Plane or contract authority. It does not own Core, Sense, Motion, Mind, Skill or SDK contracts, robot safety policy, drivers or motion loops, and it does not handle payment credentials.

## Options considered

| Decision | Options | Proposal | Why |
|---|---|---|---|
| Front-end form | CLI; desktop application; web application; editor extension | Headless core with a CLI first; the rest deferred | Lowest cost to the first release, testable in CI, and keeps every later front-end possible. The owner decides (OD-02). |
| Implementation language | Python; TypeScript; C++ | Python, to match the SDK | The SDK is Python-first and Studio reuses its typed models directly. The owner decides (OD-03). |
| SDK relationship | Consume the SDK as the integration boundary; vendor schemas; re-implement | Consume the SDK; declare a supported SDK version range; test each Studio release against an exact SDK version or immutable commit | Avoids two sources of truth and contract drift. A preview tag exists (`v0.1.0rc1`, kritva-program D-241) but no SDK release, so this is blocked until one does (OD-04). |
| Project file format | Plain files with a versioned schema; embedded database | Plain, versioned, diff-friendly files with an optional robot or target profile field, so a later assembly model needs no redesign | Works with version control and local use. A full robot assembly model is deferred. The schema is a KOS-STUDIO-002 deliverable (OD-05, OD-16). |

## Capability maturity

An approved contract does not mean a complete operational implementation exists. Capability discovery must not reduce this to one available flag. It reports, per capability and as far as the SDK and contracts can tell: contract status, SDK interface availability, runtime implementation availability, integration test status and operational support. Use the existing Kritva contract status vocabulary where one exists and do not create a competing status standard (OD-17). For example, Sense 0.1.0 can be discovered and used for project validation without any claim that Studio runs a Sense workflow.

## Wording rules for Studio documents

Say "Sense contract discovery and project validation", not "Studio supports Sense". Say "future contract integration, subject to approval" for Motion, Mind and Skill. Simulation, robot deployment, telemetry and Control Plane integration are deferred or out of scope, and desktop, web and editor front-ends are extension points. Python (OD-03) and CLI first (OD-02) are owner decisions; other technology choices stay proposals until decided. "Isolation" of a project environment must state its actual mechanism and limits and implies no security guarantee.

## Dependencies and constraints

Most upstream surfaces do not exist yet. The SDK has a preview tag (`v0.1.0rc1`) but no release, no installable package has been verified, and it keeps a pre-release marker; it requires Python 3.12 or later and has no runtime dependencies, and Studio must respect both. Only the Sense 0.1.0 contracts are approved; Motion, Mind and Skill are draft or proposed; the Control Plane API is a 0.x proposal; Sim is placed in the separate repository `kritva-sim` (kritva-program D-206, D-208) and has no approved artifact interface yet. The full table is in [planning/dependencies/CONTRACT_DEPENDENCY_REGISTER.md](planning/dependencies/CONTRACT_DEPENDENCY_REGISTER.md). The first release is therefore limited to what approved contracts allow, and anything else is an extension point.

## Security and safety

Studio is a developer tool. It processes project files and contract payloads locally. Any future network use follows the SDK and Control Plane API rules, validates input, and never logs credentials or sensitive payloads. A plugin or extension mechanism, if ever proposed, needs its own security review before it is built.

## Versioning

Studio's own SemVer is independent of upstream contract versions. Each project records the contract versions it targets, and Studio rejects an unsupported version with a clear error.

## Not decided here

The front-end beyond the CLI, any plugin mechanism, telemetry and privacy rules, release and distribution, and the program milestones for tasks 002 to 004. See [planning/OPEN_DECISIONS.md](planning/OPEN_DECISIONS.md).
