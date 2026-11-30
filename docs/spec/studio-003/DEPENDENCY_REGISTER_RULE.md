# Contract Dependency Register Rule

**Status:** PROPOSED, Part A specification of KOS-STUDIO-003 (see [README.md](README.md)). Documents only. This document defines the register's format, its evidence rules, freshness and maintenance. The current instance is [planning/dependencies/CONTRACT_DEPENDENCY_REGISTER.md](../../../planning/dependencies/CONTRACT_DEPENDENCY_REGISTER.md), a dated snapshot refreshed in the same pull request. The encoding that ships with Studio is a Part B decision.

## 1. Purpose

The SDK reports which contract versions it supports, but not the status an owner records for a contract, not contracts the SDK does not implement, and not the evidence behind either. The register supplies that metadata so Studio can list every contract with its status and refuse to present a draft, proposed or unavailable contract as usable or pinned (STUDIO-FR-05, STUDIO-FR-06). It also gives each upstream dependency a verifiable record (AC-002).

## 2. What the register is and is not

1. It is a curated, dated, evidence-backed snapshot of upstream metadata.
2. It is not a contract-status authority and does not compete with the existing Kritva status terms (OD-17). The owning repository decides a contract's status; the SDK decides what it supports; the register records what was observed.
3. It contains metadata only: identifiers, owner, version, the owner's status term, and evidence. It MUST NOT contain a copy of a canonical schema, generated models or any vendored contract text (STUDIO-NFR-10).
4. It MUST NOT contain a credential, token or private key (STUDIO-NFR-04).
5. It records the status the owner asserts and, separately, whether Studio has verified that assertion. An owner's assertion is never recorded as Studio's own finding.

## 3. Entry format

Every entry has these fields. Names are illustrative.

| Field | Rule |
|---|---|
| Capability | The capability identifier a project can require |
| Contract and version | The contract name and the exact version. A contract with no version is recorded as having none; no version is invented |
| Owner repository | The repository that owns the contract |
| Owner's status | The owner's wording, and the existing term it uses (APPROVED, DRAFT, PROPOSED, NOT_AVAILABLE). If the owner uses another term it is recorded as written and marked not recognised (MATURITY_MODEL section 4) |
| Layer 1 evidence | An evidence record (section 4) for the status |
| Layer 2 to 5 evidence | For each layer, an evidence record or the explicit statement "no evidence recorded" (MATURITY_MODEL section 5) |
| Verification state | Verified or awaiting verification (section 5) |
| Notes | Observations, including gaps to raise with the owner (section 8) |

The SDK itself is recorded separately as the integration boundary, with its version, its release or tag (or the statement that there is none), its Python and dependency constraints, and its supported contracts. It is not a capability.

## 4. Evidence record

An evidence record has five parts. A record missing any part is not evidence.

| Part | Rule |
|---|---|
| Revision | An exact commit identifier or release tag in the upstream repository. A branch name is never a revision. Where the default branch was read, the commit it pointed to is recorded |
| Evidence type | What was relied on: for example a contract document status row, a decision record, an approved contract manifest, a release artifact, a CI record, or SDK source code |
| Location | The path within that revision, and the part of the file, for example a status row or a function |
| Date | The date it was observed |
| Observer | Who observed it, and whether the observation was independent. The interim owner review of D-047 is not independent review and is recorded as such |

Rules:

1. A revision proves which source was inspected. It does not by itself prove that the owner approved the status; the evidence type and location say what was relied on.
2. No uniform file layout is required of an upstream repository. An owner's status may be in a contract document, a decision record or a manifest, and the record names where.
3. Evidence for one layer MUST NOT be reused for another layer.
4. A fact observed only by reading source code is recorded as such. The register never claims a test was run, a build succeeded or a runtime works unless a recorded result on a named revision says so.
5. A fact copied from another register, from a planning record or from memory is not evidence and MUST NOT be recorded as verified.

## 5. Verification state

An entry, or a field within it, is in one of two states:

| State | Meaning |
|---|---|
| Verified | The evidence record is complete and the named file at the named revision says what the entry says |
| Awaiting verification | A value is recorded for information but its evidence is missing or incomplete |

These are descriptions of a register entry, not contract statuses and not maturity levels. An entry awaiting verification MUST be shown as such and MUST NOT be presented as a current fact or used to make a contract pinnable. An entry not yet checked is recorded as awaiting verification and never guessed.

## 6. Freshness

Freshness is a condition of the evidence, independent of the contract's status. A stale entry is not a new contract status, and an old approval record is not current verification.

| Condition | Meaning |
|---|---|
| Current | The evidence is younger than the maximum age and no re-verification trigger has occurred since it was observed |
| Stale | The maximum age has been reached, or a trigger occurred and the entry was not re-verified |

Re-verification triggers (event-driven):

1. An upstream owner changes a contract's status, version or tag.
2. The SDK changes its supported contracts or its version, or issues a release.
3. A Studio release candidate is prepared.
4. The kritva-program planning inventory or a program decision changes the recorded status of a contract.
5. A conflict or an inconsistency is reported (DISCOVERY_MODEL section 4.6, MATURITY_MODEL section 6).

Age-based limit: the maximum age of register evidence is 90 days. The owner approved this maximum on 2026-11-30 (chat; to be recorded in kritva-program). Evidence is stale on and after the date that is 90 calendar days after its observation date, counting UTC dates: evidence observed on 2026-11-29 is current through 2027-02-26 and stale from 2027-02-27. Where an observation time is recorded it MAY be kept, but the date rule decides. Only the maximum age is approved. No warning threshold before 90 days, no automatic re-verification mechanism and no implementation behaviour is approved or implied, and an intermediate state is not defined here; the first release SHOULD NOT claim a freshness guarantee beyond the maximum age.

A release candidate review is an additional checkpoint. It does not replace the event-driven triggers or the age limit.

## 7. Maintenance

1. The register is changed only by a pull request in kritva-studio that states what was re-verified and at which revisions.
2. Every changed entry carries a complete evidence record and a new date. An entry whose evidence cannot be recorded is changed to awaiting verification.
3. Each pull request SHOULD cross-check the SDK's supported contracts and the kritva-program planning records, and records any disagreement as a conflict or a gap instead of resolving it (section 8).
4. A mechanical check that every revision is a commit identifier or a tag and none is a branch name, that every entry has all five evidence parts, and that no entry in awaiting verification is shown as verified, is a Part B item. Until it exists the reviewer checks these by reading.
5. The register is read, never edited, during discovery (DISCOVERY_MODEL section 8).
6. Studio MUST NOT read the register from a network location in the first release. How the snapshot ships with Studio and how Studio finds it are Part B decisions.
7. The register covers the contracts Studio lists. Adding a capability is a register change, not a Studio change, and it does not make a draft contract pinnable.

## 8. Gaps, conflicts and owner terms

Studio does not correct upstream contracts, terms or records (STUDIO-NFR-07). When the register finds one of the following it records it in the entry's notes and in the register's list of observations to raise with the owner, and does not resolve it:

1. The SDK and an owner's record disagree about support or status.
2. An owner's status term is not one of the existing terms, or two owners use different terms for the same state.
3. A tag or a task acceptance could be misread as approval of a contract that the owner still records as not approved.
4. A contract has no version or no schema.
5. A status record is missing, ambiguous or contradicts another record of the same owner.

The register reports the owner's term as written. It maps nothing silently to another term.

## 9. Scope of the first release

The register lists the SDK, the Sense, stream and frame graph contracts, and the Motion, Mind, Skill, Control Plane API and Simulation entries, with their recorded states. Only contracts that the SDK supports and that are recorded APPROVED with current verified evidence can be pinned (DISCOVERY_MODEL section 4.6). Core is recorded for completeness and is not a discovery provider. Control Plane integration is only through the SDK (OD-08).

## 10. Open items for Part B

The shipped encoding and its version; how Studio finds the snapshot and states its date; the mechanical checks of section 7; whether the age limit is configurable and how an observation time is recorded; and whether a project can record the snapshot it was validated against. None is decided here. The maximum age of 90 days is approved; an early-warning threshold would be a separate owner decision.
