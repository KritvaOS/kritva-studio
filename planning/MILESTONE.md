# Milestone Mapping

This file is a reading aid. It adds no task, closes no milestone and creates no program credit. The program owns the V2 milestone plan in kritva-program (`v2/planning/milestones.json`); the program record wins on any disagreement.

| Task | Repository milestone | Program phase and planning date (D-160) | State |
|---|---|---|---|
| KOS-STUDIO-001 | `V2-M1-STUDIO-001` (D-167) | V2-M1, 2026-12-31 | Task COMPLETE here, accepted in kritva-program D-219 (approved direction D-171); task and milestone in the program baseline from v19 (D-220) |
| KOS-STUDIO-002 | `V2-M2-STUDIO-001` (D-174) | V2-M2, 2027-02-15 | Task APPROVED_PLAN for Part A only; planning allocation at risk |
| KOS-STUDIO-003 | `V2-M3-STUDIO-001` (D-174) | V2-M3, 2027-04-15 | Task APPROVED_PLAN for Part A only; planning allocation |
| KOS-STUDIO-004 | None yet (no repository milestone) | V2-M4 planning allocation (D-201) | Task PROPOSED |

- Allocations are planning targets with the D-160 dates. They are not task approvals, not delivery commitments and not baseline entries, and they carry no weight or credit.
- `V2-M2-STUDIO-001` depends on a compatible released SDK and the SDK package foundation. The SDK has no release yet and its package-foundation milestone shares the date, so M2 is at risk. The project and workspace contract, lifecycle and migration design can proceed independently; only SDK-dependent implementation and acceptance are gated.
- `V2-M3-STUDIO-001` depends on the SDK integration boundary and the approved Sense 0.1.0 contract. Motion, Mind, Skill, the Control Plane API and simulation are shown as draft, proposed or unavailable and are not relied on.
- No Studio repository milestone exists for V2-M4 yet. D-201 allocates KOS-STUDIO-004 (workflows, the Studio CLI and user documentation) to V2-M4 as a planning target, carried by the plan register rows PROPOSED-NEW-COMMUNITY-011-01 and 011-02.
- Repository milestones list no tasks; the program baseline links a task to its milestone when the task enters it.

Do not add a milestone here, and do not place tasks under a milestone, before the program records it.
