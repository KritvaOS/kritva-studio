# KOS-STUDIO-003 — Capability discovery and integration

Status: PROPOSED. Planning record only: no weight, no credit, not approved, not started. It is not authorisation to implement.
Local milestone: V2-M3-STUDIO-001 (program planning allocation, D-174; limited to approved contracts and the SDK boundary, not a delivery commitment).
Dependencies: KOS-STUDIO-001 approved; approved, versioned contracts of the capabilities Studio consumes (Sense 0.1.0 is APPROVED; Motion, Mind and Skill are not yet approved).

Objective: Define how Studio discovers the capabilities a project can use and integrates with them, by consuming existing Kritva contracts and never redefining them.

In scope:

- The capability discovery model and what Studio needs from each provider
- Integration points with the SDK and the Sense, Motion, Mind and Skill contracts
- Contract version pinning and compatibility reporting
- Behaviour when a contract is missing, draft or incompatible
- A dependency register of upstream contracts and their status

Out of scope:

- Defining or changing SDK, Sense, Motion, Mind or Skill interfaces
- Control Plane service or authorization policy
- Simulator implementation
- Pinning any draft or proposed contract

Deliverables:

- Capability discovery and integration contract (proposed)
- Contract dependency register
- Missing-contract behaviour

Evidence: reviewed documents at an immutable commit, owner review record, and the pull request record. No test result is claimed unless it ran on that commit.

Definition of done: acceptance criteria reviewed, pull request merged, evidence retained, and the matching kritva-program record exists.
