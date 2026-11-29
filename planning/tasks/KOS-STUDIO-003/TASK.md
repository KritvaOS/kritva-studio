# KOS-STUDIO-003 — Capability discovery and integration

Status: APPROVED_PLAN for Part A, the specification (owner, 2026-11-29, interim D-047, not independent). Part B, the implementation, is not approved and not started. The task is not complete or accepted, is not in a program baseline and earns no credit, and it is not authorisation to implement.
Local milestone: V2-M3-STUDIO-001 (program planning allocation, D-174; limited to approved contracts and the SDK boundary, not a delivery commitment).
Dependencies: KOS-STUDIO-001 approved (done, D-171); approved, versioned contracts of the capabilities Studio consumes (Sense 0.1.0 is APPROVED; Motion, Mind and Skill are not yet approved); Part A can proceed independently of KOS-STUDIO-002 completing: it uses the proposed KOS-STUDIO-002 project contract as an input, and any incompatible change is reconciled before implementation. Part B needs a compatible released SDK, approved contracts and the agreed KOS-STUDIO-002 project contract.

Objective: Define how Studio discovers the capabilities a project can use and reports their maturity, by consuming existing Kritva contracts through the SDK and never redefining them.

Decisions applied (owner, 2026-11-29): the SDK is the only integration boundary and no canonical schema is vendored (OD-04, STUDIO-NFR-10); Control Plane integration goes through the SDK only and only once a Control Plane contract is approved (OD-08); capability maturity reuses the existing Kritva contract status terms, and a new term needs a recorded owner decision (OD-17); no plugin mechanism and no Studio telemetry in the first release (OD-10, OD-11).

Approval boundary: the owner approval requested for this task covers Part A only, as authorisation of the specification work. Accepting Part A means the resulting documents were reviewed against the acceptance criteria and does not authorise Part B. Part B moves through its own stages (proposed, approved, accepted); a released SDK and passing tests are prerequisites for Part B approval but do not authorise it.

Two parts, approved separately:

- Part A, specification (this definition): documents only.
- Part B, minimal local implementation of discovery and compatibility reporting over approved contracts: not started, not approved by approving Part A, needs its own owner approval, a compatible released SDK and tests that run on the evidence commit.

In scope (Part A):

- The discovery model and what Studio needs from each provider, reached only through the SDK
- Layered maturity reporting: contract, SDK interface, runtime, integration test and operational support, never a single available flag (STUDIO-FR-14)
- Listing capabilities with owning repository, contract version, approval status and compatibility with the project (STUDIO-FR-05)
- Behaviour when a contract is missing, draft, proposed, unavailable or incompatible; such contracts are shown with that status, never presented as usable or pinned (STUDIO-FR-06)
- Contract version pinning and compatibility reporting
- Discovery is read-only and fails safely: Studio never modifies an upstream contract, never promotes a draft or proposed contract, never treats an unavailable dependency as supported and never substitutes an incompatible version silently
- A contract dependency register with a stated way to keep it current: owner repository, contract version, approval status, the exact commit or release tag it was verified against (never a mutable branch name) and the verification date
- First scope limited to approved contracts (Sense 0.1.0) and the SDK boundary; Motion, Mind, Skill, the Control Plane API and simulation are represented as draft, proposed or not available

Out of scope:

- Defining or changing SDK, Sense, Motion, Mind or Skill interfaces
- Control Plane service or authorization policy
- Simulator implementation
- Pinning any draft or proposed contract
- Developer-facing CLI commands, workflow design, documentation and onboarding for discovery (KOS-STUDIO-004)
- Operational integration with a capability whose contract is not approved

Deliverables (Part A):

- Capability discovery and integration contract (proposed)
- Maturity reporting model using the existing status terms
- Contract dependency register and its maintenance rule
- Missing, draft and incompatible contract behaviour
- Requirement traceability: each requirement assigned to this task is mapped to a deliverable section

Evidence: reviewed documents at an immutable commit, owner review record, and the pull request record. No test result is claimed unless it ran on that commit.

Definition of done (Part A): acceptance criteria reviewed, pull request merged, evidence retained, and the matching kritva-program record exists. Part B has its own definition of done when approved.
