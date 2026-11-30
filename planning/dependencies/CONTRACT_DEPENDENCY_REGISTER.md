# Studio Contract Dependency Register

**Status:** PROPOSED / PLANNING_ONLY. A dated snapshot, not a contract-status authority. The format and the maintenance rule are in [docs/spec/studio-003/DEPENDENCY_REGISTER_RULE.md](../../docs/spec/studio-003/DEPENDENCY_REGISTER_RULE.md). Each upstream owner remains authoritative for the status of its own contract, and the SDK for what it supports. This register records the status an owner asserts, with the evidence that Studio observed it. It approves, promotes and pins nothing, and a DRAFT, PROPOSED or NOT_AVAILABLE contract is never pinned as APPROVED.

| Property | Value |
|---|---|
| Snapshot date | 2026-11-29 |
| Observed by | Claude (AI assistant), reading the repositories at the revisions below; not independent review. The owner reviews this snapshot in its pull request |
| Method | Each repository was cloned read-only and its files were read at the revision named. Nothing was built, run or executed. A fact below is "verified" when the named file at the named revision says it, and is otherwise listed as awaiting verification |
| Replaces | The earlier version of this file, whose statuses were copied from the SDK register of 2026-11-24 and not re-verified |
| Freshness at snapshot | Every entry was observed on the snapshot date, so every entry is current at that date |

All revisions are commit identifiers or release tags observed in the upstream repository, never branch names. A revision named "main at" means the commit that the default branch pointed to when it was read; the commit identifier, not the branch, is the evidence.

## 1. The SDK (the integration boundary)

| Item | Value | Evidence (revision; type; location) | State |
|---|---|---|---|
| Repository and package | `KritvaOS/kritva-sdk`, package `kritva_sdk` | main at `25d034c0c00a494bba889c82357d0811eb6b63d7`; package source; `pyproject.toml` | verified |
| Version | `0.1.0.dev0` | same revision; `src/kritva_sdk/_version.py` | verified |
| Release or tag | None: the repository has no tag | `git ls-remote --tags` returned no tag on 2026-11-29 | verified |
| Lifecycle | PLANNING | same revision; `README.md` property table | verified |
| Python and dependencies | Python 3.12 or later; no runtime dependencies | same revision; `pyproject.toml` (`requires-python`, `dependencies`) | verified |
| Supported contracts | `sense`, `stream` and `frame_graph`, each `("0.1.0",)` | same revision; source code; `src/kritva_sdk/compat.py` (`_SUPPORTED`, `supported_contracts()`) | verified by reading the source; at run time `supported_contracts()` is the authority |

Constraint for Studio: Part B is blocked until a compatible released SDK exists. Studio uses a supported version range and is tested against an exact version (OD-04).

## 2. Contract entries: layer 1 (contract status) and layer 2 (SDK interface)

The status term is the term the owner's own record uses. "Not stated" means the owner's record does not use one of the existing terms.

| Capability | Contract and version | Owner repository | Owner's status (verbatim or close paraphrase) | Term | Layer 1 evidence (revision; type; location) | State |
|---|---|---|---|---|---|---|
| sense | `sense` 0.1.0 | `kritva-sense` | "APPROVED: contract 0.1.0 approved by the owner ... still a 0.x contract" | APPROVED | main at `ceb79d043d5d7ddeada866ebcd2fdfe74557a462`; contract document; `contract/SENSE_CONTRACT.md` status row. Release tag `v0.1.0` is commit `07c48d5398bea19e58f7bd4c7a5af55041b28df5` | verified |
| sense | `stream` 0.1.0 | `kritva-sense` | "APPROVED as stream contract v0.1.0 by the owner (program decision D-088) ... A 0.x contract" | APPROVED | same revision; `contract/STREAM_CONTRACT.md` status row | verified |
| sense | `frame_graph` 0.1.0 | `kritva-sense` | "APPROVED as frame graph contract v0.1.0 by the owner (program decision D-085) ... A 0.x contract" | APPROVED | same revision; `contract/FRAME_GRAPH_CONTRACT.md` status row | verified |
| motion | Motion command and state 0.1.0-draft | `kritva-motion` | "DRAFT revision 5 ... not tagged ... no other repository may rely on it until it is reviewed and tagged v0.1.0" | DRAFT | main at `1b39e1dbc452bfced16fcb18e0ed260acafab424`; contract document; `contract/MOTION_CONTRACT.md` header | verified |
| mind | Mind request, context and result 0.1.0-draft | `kritva-mind` | "PROPOSED, 0.1.0-draft ... not accepted, not released, and not an interface other repositories may rely on" | PROPOSED | main at `f7160641b1096f4eb529b4f850ff2ad2bd1c132e`; contract README; `contract/README.md` heading and first paragraph. Tag `v0.1.0` is commit `8cc33291919ce5599d60351d0cf181ea19cdf0ff`, annotated "first preview, contract 0.1.0-draft" | verified |
| skill | Skill manifest and execution contract: no version, no schema | `kritva-skill` | "PROPOSED ... NORMATIVE CONTRACT APPROVAL PENDING UPSTREAM REVIEW"; normative schemas not yet implemented | PROPOSED | main at `6c2e04d4ae5d7769740e9f79f127b178693c8f25`; architecture package; `docs/architecture/README.md` package status and `README.md` implementation state | verified |
| control-plane | Control Plane API v0.1 | `kritva-control-plane-api` | "DRAFT, PROPOSAL, NOT APPROVED ... a 0.x proposal"; a draft decision accepted is not approval of a contract version | DRAFT | main at `24a417a5d7528ab689bc417f4855721c63fb5837`; contract draft; `docs/contract-draft.md` status line; `README.md` | verified |
| simulation | None | None: placement open | "Sim placement stays open" | NOT_AVAILABLE | kritva-program main at `b8a1f221cc19a3309d960e8008f6c43174907494`; decision record; `v2/DECISIONS.md` row D-144. No interface or artifact contract exists | verified |
| core | Kritva Core R1.0 (C++ API) | `kritva-core` | A C++ library, lifecycle ACTIVE, released as 1.0.0 (`CHANGELOG.md`); release tag `kritva-core-r1.0` is commit `4acce3b60833abfe33168c4766405ab86ea73edc`. The README says a label is a role, not an approval, and neither the README nor `API.md` declares a contract status in the Kritva terms | Not stated | main at `42253f9d9a81dd0823d383895d3c3f34d9a236bd`; `README.md` property table and document list, `API.md` header, `CHANGELOG.md`, `VERSION` | verified that no status term is declared; not a Studio dependency |

Layer 2 (SDK interface) evidence:

| Contract | Layer 2 evidence | State |
|---|---|---|
| `sense` 0.1.0, `stream` 0.1.0, `frame_graph` 0.1.0 | The SDK at `25d034c0c00a494bba889c82357d0811eb6b63d7` lists each at `("0.1.0",)` in `_SUPPORTED` in `src/kritva_sdk/compat.py` (source read on 2026-11-29; SDK version `0.1.0.dev0`, pre-release, no tag) | verified by reading the source |
| Motion, Mind, Skill, Control Plane API, Simulation | No evidence recorded: the SDK source at the same revision has no adapter for them (`src/kritva_sdk/` holds `sense.py`, `stream.py` and `frame_graph.py` only) | verified absence of an adapter; this is "no evidence recorded", not a claim that support is impossible |

## 3. Layers 3 to 5

No evidence recorded for any contract. Studio has no source for runtime, integration-test or operational-support evidence in the first release. Owner records exist that were not verified for this snapshot and are not evidence here: the Sense release note `RELEASE.md` and completion record, and the Motion and Mind completion records. They are leads for a later re-verification and carry no weight in the listing.

## 4. Observations to raise with the owners

Recorded under STUDIO-NFR-07. Studio does not change any upstream contract or term, and these are for the owner to raise with the owning repository.

1. Motion uses the term DRAFT and Mind uses PROPOSED for a contract that is at 0.1.0-draft and not approved. Both mean not approved, but the two terms differ for the same state. Studio reports each as recorded (MATURITY_MODEL section 4).
2. The Mind tag `v0.1.0` and the Mind task KOS-MIND-001 being accepted with waivers do not make the Mind contract approved: the contract README still says PROPOSED and not an interface others may rely on. The tag could be misread as a release of an approved contract.
3. The Skill repository has no contract version or schema, so no version can be recorded for it.
4. The SDK has no release, so Studio has no released SDK version to depend on.
5. Core declares no contract status in the Kritva terms, so none is recorded for it (section 2). It has no Python or network surface that Studio uses and is not a discovery provider.

## 5. Maintenance

The rule is in DEPENDENCY_REGISTER_RULE: re-verify an entry when an upstream status or version changes and at each Studio release candidate; an entry is stale 90 calendar days after its observation date, a maximum the owner approved on 2026-11-30 (so every entry of this snapshot is stale from 2027-02-27 unless re-verified earlier); every entry carries a revision, an evidence type, a location, a date and an observer; a branch name is never evidence.
