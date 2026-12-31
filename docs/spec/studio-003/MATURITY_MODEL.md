# Maturity Model

**Status:** PROPOSED, Part A specification of KOS-STUDIO-003 (see [README.md](README.md)). Documents only. It specifies what Studio must be able to report about maturity and what counts as evidence. It does not assess any capability, and it makes no implementation, runtime, release, safety or physical-validation claim (STUDIO-NFR-05).

## 1. Purpose

An approved contract does not mean a complete operational implementation exists. This model states how Studio reports maturity in layers so that it never reduces a capability to a single "available" flag (STUDIO-FR-14).

## 2. Principles

1. Maturity is reported per contract, in five layers (section 3). There is no aggregate, no score, no overall level and no derived "usable" or "ready" flag. A frontend MUST NOT compute or show one.
2. Each layer is reported on its own, with its own evidence and its own date, or with an explicit statement that no evidence is recorded.
3. Layers are independent. Evidence for one layer is not evidence for another. In particular, SDK support is not evidence of a runtime, a passing integration test or operational support.
4. No evidence recorded is not a negative finding. It means Studio has no verified evidence for that layer. It MUST NOT be reported as unsupported, failed or unavailable, and it MUST NOT be reported as supported either.
5. Evidence is recorded, not inferred. Studio MUST NOT derive a layer from the package version, the existence of a repository, the contract status or the layer below it.
6. This specification adds no status vocabulary (section 8).

## 3. The five layers

| # | Layer | Question it answers | Evidence that counts | Evidence that does not count |
|---|---|---|---|---|
| 1 | Contract | What status does the owning repository record for this contract version? | The owner's record of the status, at an exact revision (a decision record or approved contract manifest) | A planning register copied from another register without re-checking; a branch name |
| 2 | SDK interface | Does the installed SDK support this exact contract version? | The SDK's own report through `supported_contracts()` for the installed version | The existence of an adapter in a repository, the SDK package version, a draft interface |
| 3 | Runtime | Does the owning repository record a runtime implementation of the contract? | A tagged release or release artifact, or an owner record of the runtime, at an exact revision | A contract document, a schema, a reference validator or a conformance test alone |
| 4 | Integration test | Is there a recorded test result that exercises the contract with a consumer? | A CI or test record on an exact commit that states what was run and its result | A test that exists but whose result is not recorded; a result for a different commit |
| 5 | Operational support | Does the owner record support for operating it (supported versions, maintenance, known limits)? | An owner support statement at an exact revision | Any statement about safety, real-time behaviour or physical validation, which Studio does not make |

Layer 2 is the only layer that the first release can establish from the installed SDK at run time. Layers 1, 3, 4 and 5 are established only from register evidence (DEPENDENCY_REGISTER_RULE).

## 4. Layer 1: contract status

Layer 1 uses only the existing Kritva contract status terms, as the Studio dependency register and the SDK dependency register already use them:

| Term | Meaning as used here |
|---|---|
| APPROVED | The owner records the contract version as approved. Approval of a 0.x contract does not mean it cannot change |
| DRAFT | The owner records a draft; it may change or be withdrawn |
| PROPOSED | The owner records a proposal, possibly without a schema |
| NOT_AVAILABLE | No contract exists, or none is placed |

The meaning of each term is the owning repository's meaning; Studio reports the term and the evidence and does not reinterpret it. If an owner uses a term that is not in this list, Studio MUST report the owner's term as recorded, marked as not a recognised term, and MUST NOT map it silently to one of these. A status the owner records is not "approved by Studio"; Studio approves nothing.

## 5. Layers 2 to 5: evidence present or absent

For each of layers 2 to 5 a record is in exactly one of two forms:

| Form | Content |
|---|---|
| Evidence recorded | The evidence type, the exact revision (commit or release tag), the source location, the date observed, who observed it, and for layer 2 the SDK version observed |
| No evidence recorded | No further content. It carries no reason, because Studio holds no evidence either way |

These are descriptions, not status terms. A human-readable label such as "Evidence recorded" and "No evidence recorded" MAY be shown, and MUST NOT be presented as a status on a scale. Evidence also has the freshness condition of DISCOVERY_MODEL section 4.5, which is reported separately from the evidence and is not a maturity level.

## 6. Reading rules

1. A higher layer with evidence and a lower layer without is inconsistent, for example a recorded integration test for a contract the SDK does not support. Studio MUST report it as an inconsistency to be reconciled upstream and MUST NOT correct either layer.
2. Layer 1 APPROVED with layer 2 showing no evidence means the contract is approved but Studio cannot show SDK support. It MUST NOT be presented as usable.
3. Layer 2 evidence for a contract means only that the installed SDK supports that exact version. A project may validate against it. It does not mean that Studio runs a workflow for it.
4. The listing MUST show all five layers for every contract, including layers with no evidence recorded, so that an absent layer is visible rather than silently omitted.
5. Maturity is read at the SDK version and register snapshot that were used. A different SDK or snapshot can give a different report, and the report MUST name both.

## 7. What a frontend must be able to show

The information in sections 3 to 6 for every listed contract: the layer, its value (the layer 1 term, or evidence recorded or not), the evidence reference and date, the freshness, and any inconsistency. This specification does not prescribe how it is shown. A frontend MUST NOT merge the layers into one indicator, a colour scale or a count.

## 8. Vocabulary

Per OD-17, the existing contract status terms are reused and a new term needs a recorded owner decision. This specification adds none:

| Item | Source of the term |
|---|---|
| APPROVED, DRAFT, PROPOSED, NOT_AVAILABLE | The existing Kritva contract status terms (section 4) |
| Evidence recorded, no evidence recorded | Descriptive wording, not a status term (section 5) |
| Current, stale | Freshness wording for evidence, not a contract status (DISCOVERY_MODEL section 4.5) |
| COMPATIBLE, COMPATIBLE_WITH_WARNING, INCOMPATIBLE, UNAVAILABLE | KOS-STUDIO-002 compatibility outcomes, reused and not redefined |

If a later change needs a term that is not in this table, it is an OD-17 addition and needs a recorded owner decision before it is used. No such addition is proposed here.

## 9. First-release reading (illustrative)

This table shows how the model reads for the contracts known today. It is illustrative and is not the register. The verified, dated register is [planning/dependencies/CONTRACT_DEPENDENCY_REGISTER.md](../../../planning/dependencies/CONTRACT_DEPENDENCY_REGISTER.md); where this table and the register differ, the register is right.

| Contract | Layer 1 (as the existing registers record it) | Layer 2 | Layers 3 to 5 |
|---|---|---|---|
| Sense, stream and frame graph 0.1.0 | APPROVED | Evidence from the SDK's `supported_contracts()` for a pre-release SDK that has a preview tag (`v0.1.0rc1`) but no release | No evidence recorded |
| Motion 0.1.0 | DRAFT (0.1.0-draft) | No evidence recorded | No evidence recorded |
| Mind 0.1.0 | PROPOSED (0.1.0-draft) | No evidence recorded | No evidence recorded |
| Skill | PROPOSED, no schema | No evidence recorded | No evidence recorded |
| Control Plane API | DRAFT (a 0.x proposal, not approved) | No evidence recorded | No evidence recorded |
| Simulation | NOT_AVAILABLE | No evidence recorded | No evidence recorded |

Reading Sense: the contract can be listed and a project can be validated against it through the SDK. Nothing in this table says that Studio runs a Sense workflow, that an integration test passed, or that it is supported in operation.

## 10. Open items for Part B

How the register carries per-layer evidence; how an inconsistency is encoded and reported; how the SDK version observed is recorded; and which owner records count as a support statement for layer 5. None is decided here.
