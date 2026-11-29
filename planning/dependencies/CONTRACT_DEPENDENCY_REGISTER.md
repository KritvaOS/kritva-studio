# Studio Contract Dependency Register

**Status:** PROPOSED / PLANNING_ONLY. Statuses are copied from the kritva-sdk contract dependency register as verified on 2026-11-24 and from the repositories' own labels; they were not independently re-verified for this proposal and can change. A DRAFT, PROPOSED or NOT_AVAILABLE contract is never pinned as APPROVED.

| Dependency | Owner | Contract or source | Status | Studio use | Constraint |
|---|---|---|---|---|---|
| Kritva SDK | kritva-sdk | Python package `kritva_sdk` | Pre-release: no tag or release found on 2026-11-29; Sense, stream and frame-graph adapters present, later adapters conditional; requires Python 3.12 or later, no runtime dependencies | Integration boundary: typed models, validation, compatibility declarations | BLOCKED until a release exists; then a supported version range, tested against an exact version (OD-04) |
| Sense | kritva-sense | Sense, stream and frame-graph contracts 0.1.0 | APPROVED (0.x contracts that may still change) | First capabilities Studio can list and validate | Pin the recorded commit; follow upstream changes |
| Motion | kritva-motion | Motion contract 0.1.0-draft | DRAFT, untagged | Shown as draft; not relied on | Do not pin |
| Mind | kritva-mind | Mind contract 0.1.0-draft | DRAFT (preview tag exists) | Shown as draft; not relied on | Do not pin |
| Skill | kritva-skill | Mind-Skill interface | PROPOSED, no schema | Shown as proposed; not relied on | Do not pin |
| Control Plane API | kritva-control-plane-api | v0.1 draft | 0.x proposal, not approved | Future extension point, through the SDK only | Wait for an approved, tagged contract |
| Simulation | placement open (D-144) | none | NOT_AVAILABLE | Future extension point | Wait for a placement decision and artifact interface |
| Core | kritva-core | C++ API, R1.0 | APPROVED (released); no Python or network surface | None identified | Studio does not call Core directly |

Maturity here is the contract status only. An approved contract does not mean the SDK interface, a runtime implementation or integration testing exists; Studio records those separately (see ARCHITECTURE.md, capability maturity).

Studio's own contracts (project file format, capability registry output) are KOS-STUDIO-002 and KOS-STUDIO-003 deliverables and are not listed as dependencies.
