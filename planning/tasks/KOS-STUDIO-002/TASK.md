# KOS-STUDIO-002 — Workspace and project lifecycle

Status: PROPOSED. Planning record only: no weight, no credit, not approved, not started. It is not authorisation to implement.
Local milestone: V2-M2-STUDIO-001 (program planning allocation, D-174; a planning target at risk because no SDK release exists, not a delivery commitment).
Dependencies: KOS-STUDIO-001 approved.

Objective: Define the Studio workspace and project model: structure, configuration, and the lifecycle from creating a project to archiving it.

In scope:

- Workspace and project structure and naming
- Project configuration and versioned project metadata
- Lifecycle states and transitions, including failure and recovery
- Project-level contract and version pinning rules
- Compatibility and migration rules for project files

Out of scope:

- Capability discovery logic (KOS-STUDIO-003)
- User interface and developer workflows (KOS-STUDIO-004)
- Any runtime or storage implementation before the owner approves the plan

Deliverables:

- Workspace and project contract (proposed)
- Lifecycle state model
- Versioning and migration rules

Evidence: reviewed documents at an immutable commit, owner review record, and the pull request record. No test result is claimed unless it ran on that commit.

Definition of done: acceptance criteria reviewed, pull request merged, evidence retained, and the matching kritva-program record exists.
