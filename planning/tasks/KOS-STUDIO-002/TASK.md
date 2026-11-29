# KOS-STUDIO-002 — Workspace and project lifecycle

Status: APPROVED_PLAN for Part A, the specification (owner, 2026-11-29, interim D-047, not independent). Part B, the implementation, is not approved and not started. The task is not complete or accepted, is not in a program baseline and earns no credit, and it is not authorisation to implement.
Local milestone: V2-M2-STUDIO-001 (program planning allocation, D-174; a planning target at risk because no SDK release exists, not a delivery commitment).
Dependencies: KOS-STUDIO-001 approved (done, D-171). Part A is independent of KOS-STUDIO-003 and of an SDK release. For Part B only, a compatible released SDK (OD-04).

Objective: Define the Studio workspace and project model: structure, configuration, and the lifecycle from creating a project to archiving it, so a developer can create, validate, migrate and reproduce a project from plain versioned files.

Decisions applied (owner, 2026-11-29): Python on Ubuntu Linux (OD-03, OD-14); versioned plain project files with the schema in this repository (OD-05); the SDK is consumed with a supported version range and no vendored schemas (OD-04); the project environment is defined by its outcome and stated limits, not by an environment manager (OD-15); the robot or target profile is an optional field validated for shape only (OD-16).

Approval boundary: the owner approval requested for this task covers Part A only, as authorisation of the specification work. Accepting Part A means the resulting documents were reviewed against the acceptance criteria and does not authorise Part B. Part B moves through its own stages (proposed, approved, accepted); a released SDK and passing tests are prerequisites for Part B approval but do not authorise it.

Two parts, approved separately:

- Part A, specification (this definition): documents only. It does not depend on an SDK release and can proceed first.
- Part B, minimal local implementation: project create, open, list, validate and migrate through the CLI. It is not started, is not approved by approving Part A, needs its own owner approval and a compatible released SDK, and needs tests that run on the evidence commit.

In scope (Part A):

- Workspace and project structure and naming (STUDIO-FR-01)
- Project manifest: versioned metadata, target contract versions and requirements (STUDIO-FR-02, STUDIO-NFR-08)
- Lifecycle states and transitions, including failure and recovery (STUDIO-FR-03)
- Format versioning, migration and refusal rules; no silent modification (STUDIO-FR-04, STUDIO-NFR-09)
- Compatibility policy for Studio version, SDK version range, manifest version and contract version: how an incompatibility is detected and handled, without a full compatibility matrix
- Project environment: the developer outcome and its stated isolation limits (STUDIO-FR-11); Studio is not a package manager
- Optional robot or target profile field, shape only (STUDIO-FR-12)
- Validation through the SDK's typed models and the diagnostics requirements: which field failed, what was expected, what was found, error or warning or unavailable dependency, and what to do next; upstream error codes unchanged (STUDIO-FR-07). How diagnostics are presented in CLI commands belongs to KOS-STUDIO-004
- A validation strategy at specification level: test scenarios and expected outcomes, not a harness or implementation

Out of scope:

- Capability discovery logic (KOS-STUDIO-003)
- User interface, CLI command design, templates, documentation and developer workflows (KOS-STUDIO-004)
- Defining or vendoring any upstream contract or schema
- Any runtime, storage or code before the owner approves Part B

Deliverables (Part A):

- Workspace and project contract (proposed), including the manifest schema description
- Lifecycle state model
- Versioning, migration and compatibility rules
- Project environment outcome and limits
- Diagnostics specification
- Validation strategy: scenarios and expected outcomes (valid project; missing or malformed manifest; unsupported manifest version; SDK and contract version incompatibility; migration success and refusal; interrupted lifecycle operation and recovery; unavailable or invalid environment; diagnostic completeness), to be executed in Part B
- Requirement traceability: each requirement assigned to this task is mapped to a deliverable section

Evidence: reviewed documents at an immutable commit, owner review record, and the pull request record. No test result is claimed unless it ran on that commit.

Definition of done (Part A): acceptance criteria reviewed, pull request merged, evidence retained, and the matching kritva-program record exists. Part B has its own definition of done when approved.
