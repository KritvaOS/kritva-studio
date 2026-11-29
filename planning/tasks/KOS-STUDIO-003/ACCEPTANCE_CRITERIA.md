# Acceptance Criteria — KOS-STUDIO-003

Status: APPROVED_PLAN for Part A (owner, 2026-11-29, interim D-047, not independent). The owner-approval criterion is recorded for the specification work, not for its acceptance. These criteria cover Part A, the specification. Part A acceptance does not satisfy or authorise Part B, which has its own criteria and approval. Each criterion is verified against a specific document at the evidence commit; none is verified by implementation.

| ID | Criterion | Verification |
|---|---|---|
| AC-001 | The discovery model is specified, reaches capabilities only through the SDK, and is traced to the contracts it consumes (STUDIO-NFR-10). | design review |
| AC-002 | Every upstream dependency names the owning repository, contract version, approval status, and the exact commit or release tag and date it was verified against, never a mutable branch name. | dependency review |
| AC-003 | Capability maturity is reported in layers (contract, SDK interface, runtime, integration test, operational support) and never as a single available flag (STUDIO-FR-14). | design review |
| AC-004 | The listing shows owning repository, contract version, approval status and compatibility with the project (STUDIO-FR-05). | design review |
| AC-005 | Draft, proposed and not-available contracts are recorded as unpinned, shown with their status and not relied on (STUDIO-FR-06). | dependency review |
| AC-006 | Maturity uses the existing Kritva contract status terms; any added term is listed with its recorded owner decision (OD-17). | vocabulary review |
| AC-007 | Behaviour for a missing, draft, unavailable or incompatible contract is specified, including what the developer sees and does next. | design review |
| AC-008 | The first scope is limited to approved contracts and the SDK boundary; Motion, Mind, Skill, the Control Plane API and simulation are represented as not available, and Control Plane integration is only through the SDK (OD-08). | boundary review |
| AC-009 | No upstream contract is redefined; gaps are raised with the owning repository (STUDIO-NFR-07). | boundary review |
| AC-010 | A way to keep the dependency register current is specified. | dependency review |
| AC-011 | Every requirement assigned to this task is traced to a deliverable section. | traceability review |
| AC-012 | No implementation, runtime or release readiness is claimed, and Part B is stated as not started and gated on its own approval and a compatible released SDK. | documentation review |
| AC-013 | The project owner approves the specification (authorising Part A work); this approval is separate from acceptance and from any Part B approval. | owner approval |
| AC-014 | Discovery is specified as read-only and fail-safe: it never modifies an upstream contract, never promotes a draft or proposed contract, never treats an unavailable dependency as supported and never substitutes an incompatible version silently. | design review |
| AC-015 | Any scope or acceptance change is mirrored by a reviewed kritva-program change. | program PR record |
