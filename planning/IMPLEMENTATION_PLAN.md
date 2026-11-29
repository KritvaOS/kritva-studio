# Studio Initial Implementation Plan

**Status:** APPROVED DIRECTION (owner, 2026-11-29, interim D-047, not independent). Approval covers KOS-STUDIO-001; on 2026-11-29 the owner also approved Part A (the specification) of KOS-STUDIO-002 and 003. Part B (implementation) of both and KOS-STUDIO-004 are not approved and each needs its own approval, and this plan allocates no program milestone. The program owns milestone allocation and the dates are D-160 planning dates, not delivery commitments.

## Approach

Build Studio contract-first and in small steps, each gated on the approved contracts it needs. Work starts only after the owner approves this plan and the task, and each task is accepted only through the program's evidence process.

## First release definition

A local developer workbench, contract-first edition, as described in [ARCHITECTURE.md](../ARCHITECTURE.md). It is useful without a robot, simulator, Control Plane or telemetry. Deferred: simulation, physical-robot deployment, live telemetry and Control Plane integration.

## Phases

| Phase | Task | Proposed program alignment | Delivers | Gate |
|---|---|---|---|---|
| 0 | KOS-STUDIO-001 | V2-M1, planning target 2026-12-31 | Architecture, requirements, dependency register, open decisions and this plan, reviewed and approved | Owner approval; matching kritva-program change if scope changes |
| 1 | KOS-STUDIO-002 | V2-M2, `V2-M2-STUDIO-001` (planning allocation, D-174; at risk, no SDK release) | Project and workspace contract, lifecycle model, versioning and migration rules; then a minimal local implementation if approved | KOS-STUDIO-001 approved; OD-03, OD-04, OD-05, OD-14, OD-15, OD-16 decided; an SDK release exists |
| 2 | KOS-STUDIO-003 | V2-M3, `V2-M3-STUDIO-001` (planning allocation, D-174) | Capability discovery and integration contract over approved contracts; dependency register kept current | KOS-STUDIO-001 approved; the contracts it lists are approved; draft contracts stay unpinned |
| 3 | KOS-STUDIO-004 | Not allocated (pending the D-144 re-plan of M4, D-174) | Developer workflows, templates, sample-project workflow and documentation | KOS-STUDIO-001 to 003 approved; OD-07 resolved |
| Later | Extension points | Not scheduled | Simulation, Control Plane (through the SDK) and telemetry | Approved upstream contract and its owner decision |

The V2-M2 and V2-M3 alignments are program planning allocations (D-174), not delivery commitments. KOS-STUDIO-004 is not allocated: the program phase M4 is titled Booking & Commercial, and the Studio developer-workflow rows sit at M4 in the plan register only as provisional planning anchors until the D-144 re-plan.

## Risks

| Risk | Effect | Mitigation |
|---|---|---|
| Upstream contracts stay draft | Studio scope shrinks to Sense | Show draft status honestly; keep extension points; do not pin drafts |
| SDK release not available when needed | KOS-STUDIO-002 blocked | Decide OD-04; plan around a released SDK version |
| Overlap with Community Studio rows | Duplicated credit or confusion | Resolve OD-07 before registering any weight |
| Scope growth into a runtime or simulator | Boundary violation | Keep the exclusions in [ARCHITECTURE.md](../ARCHITECTURE.md) and review against them |
| Repository is PUBLIC (OD-01) | Sensitive or unreviewed content becomes world-readable | Review every change for public release (no secrets, no private Enterprise material, no unapproved claims) before merge; follow SECURITY.md |

## Not in this plan

Code, dependencies, releases, program baseline entries, weights and credit.
