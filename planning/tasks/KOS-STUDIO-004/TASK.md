# KOS-STUDIO-004 — Developer workflows and documentation

Status: PROPOSED. Planning record only: no weight, no credit, not approved, not started. It is not authorisation to implement.
Local milestone: None yet. Program planning phase V2-M4 (kritva-program D-201, which allocates this task to V2-M4 and closes OD-12). A repository milestone is added only after the program records it.
Dependencies: KOS-STUDIO-001 to 003 approved.

Objective: Define the developer workflows Studio supports, the user experience around them, the Studio command-line interface (CLI) and the user documentation, including a demonstrable sample-project workflow. Studio owns the CLI; the SDK owns the Python developer API (D-201, OD-02).

In scope:

- Core developer workflows, from creating a project to running and reviewing results
- The Studio CLI: command inventory, project and workspace workflows, and the output and exit-code conventions
- User experience principles and interaction model
- User documentation and a sample-project walkthrough
- How workflows use only approved capabilities and the SDK

Out of scope:

- Workspace and capability contracts (KOS-STUDIO-002 and 003)
- The SDK Python developer API (SDK repository, KOS-SDK-010 and 011 proposals); Studio consumes it and does not redefine it
- Features that need a contract that is not approved
- Safety or physical validation claims

Deliverables:

- Workflow model (proposed)
- CLI command inventory and project and workspace workflows (proposed)
- User documentation outline and sample-project workflow
- UX principles

Evidence: reviewed documents at an immutable commit, owner review record, and the pull request record. No test result is claimed unless it ran on that commit.

Definition of done: acceptance criteria reviewed, pull request merged, evidence retained, and the matching kritva-program record exists.
