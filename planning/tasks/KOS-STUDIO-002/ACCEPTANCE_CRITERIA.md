# Acceptance Criteria — KOS-STUDIO-002

Status: APPROVED_PLAN for Part A (owner, 2026-11-29, interim D-047, not independent). The owner-approval criterion is recorded for the specification work, not for its acceptance. These criteria cover Part A, the specification. Part A acceptance does not satisfy or authorise Part B, which has its own criteria and approval. Each criterion is verified against a specific document at the evidence commit; none is verified by implementation.

| ID | Criterion | Verification |
|---|---|---|
| AC-001 | The workspace and project structure is specified so a project can be created, opened and listed from plain versioned files (STUDIO-FR-01). | design review |
| AC-002 | The lifecycle states, transitions, failure handling and recovery are specified; a failed transition leaves the project recoverable (STUDIO-FR-03). | design review |
| AC-003 | The manifest and format are versioned; migration from an older supported format, or refusal with a clear message, is specified; no configuration is modified silently (STUDIO-FR-04, STUDIO-NFR-09). | contract review |
| AC-004 | A project records its target contract versions; a missing or unsupported version is rejected with a specified error; pinning is specified without redefining any upstream contract (STUDIO-FR-02, STUDIO-NFR-07). | dependency review |
| AC-005 | The compatibility policy for Studio version, SDK version range, manifest version and contract version states how an incompatibility is detected and handled. | contract review |
| AC-006 | The project environment is specified as a developer outcome with stated isolation limits, mandates no particular environment manager and does not make Studio a package manager (STUDIO-FR-11). | design review |
| AC-007 | The optional robot or target profile field is specified as shape-only validated (STUDIO-FR-12). | contract review |
| AC-008 | Validation is specified through the SDK's typed models, upstream error codes are reported unchanged, and each diagnostic states the failing field, the expected and found values, its severity and the next step (STUDIO-FR-07). | design review |
| AC-009 | The contract is consistent with the approved KOS-STUDIO-001 architecture and the decided open decisions OD-03, OD-04, OD-05, OD-14, OD-15 and OD-16. | architecture review |
| AC-010 | Every requirement assigned to this task is traced to a deliverable section. | traceability review |
| AC-011 | No implementation, runtime or release readiness is claimed, and Part B is stated as not started and gated on its own approval and a compatible released SDK. | documentation review |
| AC-012 | The project owner approves the specification (authorising Part A work); this approval is separate from acceptance and from any Part B approval. | owner approval |
| AC-013 | A validation strategy lists the specification-level scenarios and expected outcomes (valid project; missing or malformed manifest; unsupported manifest version; SDK and contract version incompatibility; migration success and refusal; interrupted lifecycle operation and recovery; unavailable or invalid environment; diagnostic completeness) without requiring a harness or implementation. | design review |
| AC-014 | Any scope or acceptance change is mirrored by a reviewed kritva-program change. | program PR record |
