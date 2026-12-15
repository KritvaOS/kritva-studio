# KOS-STUDIO-001 — Studio scope and architecture

Status: COMPLETE. The owner approved the plan and architecture direction on 2026-11-29 (interim D-047, not independent). The deliverables are reviewed against AC-001 to AC-008 in [EVIDENCE.md](EVIDENCE.md). The owner accepted the task in kritva-program D-219 (2026-12-08, interim D-047, not independent), and it is in the program baseline from v19 (D-220); acceptance and credit are recorded only in kritva-program. It is not authorisation to implement.
Local milestone: V2-M1-STUDIO-001 (registered by the program as PROPOSED, D-167).
Dependencies: Studio ownership location decided (done, D-166); capability contract review of the V2-M1 exit conditions.

Objective: Define what Studio is and is not: product scope, system boundaries, the architecture and the open decisions, so the owner can approve an implementation plan.

In scope:

- Studio purpose, users and non-goals
- Ownership boundaries against Core, Sense, Motion, Mind, Skill, SDK, Sim and the Control Plane
- Candidate architecture and technology options with trade-offs, recorded as proposals
- Open decisions register, including repository visibility and status-source onboarding
- Initial implementation plan for the later tasks

Out of scope:

- Any Studio code, dependency or build
- Redefining any upstream contract
- Control Plane or simulator implementation
- Release or safety claims

Deliverables:

- ARCHITECTURE.md (proposed)
- REQUIREMENTS.md (proposed)
- Boundary map and open-decisions register
- Initial implementation plan

Evidence: reviewed documents at an immutable commit, owner review record, and the pull request record. No test result is claimed unless it ran on that commit.

Definition of done: acceptance criteria reviewed, pull request merged, evidence retained, and the matching kritva-program record exists.
