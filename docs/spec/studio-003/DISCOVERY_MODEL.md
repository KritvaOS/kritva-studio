# Discovery Model

**Status:** PROPOSED, Part A specification of KOS-STUDIO-003 (see [README.md](README.md)). Documents only. Field names are illustrative, and the encoding, the commands that expose discovery and its output format are Part B and KOS-STUDIO-004 decisions.

## 1. Purpose

Define how Studio learns which capabilities a project can use, how it decides what it may say about each, and what it must be able to show, by consuming existing Kritva contracts through the SDK and never redefining them (STUDIO-FR-05, STUDIO-FR-06, STUDIO-NFR-07, STUDIO-NFR-10).

## 2. Terms

| Term | Meaning |
|---|---|
| Capability | A named area of the platform that a project can need, for example `sense`. It is the identifier a project lists in `required_capabilities` (KOS-STUDIO-002 PROJECT_CONTRACT) |
| Contract | A versioned interface definition owned by a capability repository, for example the `sense`, `stream` and `frame_graph` contracts. A capability can have several |
| Contract status | The status the owning repository records for a contract, in the existing Kritva terms (MATURITY_MODEL section 4) |
| SDK-supported | A contract and exact version that the installed SDK reports as supported (section 4.2) |
| Register | The curated Studio record of upstream metadata and evidence (DEPENDENCY_REGISTER_RULE). It is metadata only |
| Evidence | A reference that a fact was observed: an exact revision, its source location, its type, a date and who checked it (section 4.4) |
| Discovery | Reading the SDK and the register to produce the listing of section 6. It is read-only |

## 3. Four separate facts

Studio keeps these facts apart and MUST NOT collapse them into one "available" or "usable" state:

| Fact | Question | Decided by |
|---|---|---|
| Contract approval | What status does the owner record for this contract version? | The owning repository |
| SDK support | Does the installed SDK support this exact contract version? | The SDK |
| Maturity evidence | What is evidenced beyond the contract: SDK interface, runtime, integration test, operational support? | The evidence recorded per layer (MATURITY_MODEL) |
| Project compatibility | Does this project's declaration fit the facts above? | KOS-STUDIO-002 rules, fed by this specification's facts |

A fact being true does not make another true. An approved contract may have no SDK support. SDK support does not show that a runtime, a passing integration test or operational support exists.

## 4. Authority and evidence model

### 4.1 Sources and what each is authoritative for

| Source | Authoritative for | Not authoritative for |
|---|---|---|
| The owning capability repository | The status of its own contract and the contract text | What the SDK supports; whether Studio has verified the status |
| The SDK, through `supported_contracts()` and `require_supported()` | Which contract and exact version pairs it supports and accepts | Contract approval; runtime, test or operational maturity |
| The Studio register | Nothing by itself. It is a curated, dated, evidence-backed snapshot of what upstream owners assert, so that Studio can show a status the SDK does not carry | Approving or promoting any contract; any fact without evidence |

The register MUST NOT be described or used as a new contract-status authority (OD-17). It records the status an owner asserts, together with the evidence that Studio observed that assertion, and it does not decide the status.

### 4.2 What SDK-supported means

1. A contract and exact version are SDK-supported if and only if the installed SDK advertises that pair through `supported_contracts()`. The SDK's own check, `require_supported()`, is the validation boundary.
2. Support MUST NOT be inferred from the SDK package version, the existence of a repository, a draft specification, a planning record or a register entry.
3. Upstream violation codes are passed through unchanged (KOS-STUDIO-002 DIAGNOSTICS_AND_VALIDATION section 5).
4. If the SDK is absent, is outside the declared range, or cannot be queried, Studio MUST report that condition. It MUST NOT treat it as an empty list of supported contracts, and it MUST NOT report any contract as unsupported on that basis. The affected facts are UNAVAILABLE, not negative.

### 4.3 What the register may contain

Only metadata: the capability and contract identifiers, the owning repository, the version, the status the owner asserts, the evidence for each fact and its date. It MUST NOT contain a copy of a canonical schema, generated models or any vendored contract definition (STUDIO-NFR-10). A register entry is read, never edited, during discovery.

### 4.4 Evidence

An evidence record names: the exact revision observed (a commit identifier or a release tag, never a branch name), the type of evidence (for example a decision record, an approved contract manifest, a release artifact, a CI record), the source location within that revision, the date it was observed, and who observed it. A revision proves which source was inspected; it does not by itself prove that the owner approved the status, and the evidence type and location say what was relied on. No uniform file layout is required of upstream repositories. The detailed format and the maintenance rule are in DEPENDENCY_REGISTER_RULE.

### 4.5 Freshness

Evidence has a freshness condition that is independent of contract status. Evidence is current, due for review or stale; this is not a contract status and MUST NOT be reported as one. Stale or missing evidence means the fact is not currently verified. An old approval record is not current verification. The re-verification triggers and the proposed age limit are in DEPENDENCY_REGISTER_RULE; the age limit is a proposal until the owner approves it.

### 4.6 Combining the sources

A conflict never permits pinning. The reading that permits less always wins.

| SDK | Register | Result | Pin eligibility |
|---|---|---|---|
| Supports the exact version | Status APPROVED, evidence current | Consistent | Eligible, subject to the compatibility rules of KOS-STUDIO-002 |
| Supports the exact version | Status DRAFT, PROPOSED or NOT_AVAILABLE | Conflict | Not pinnable until reconciled |
| Supports the exact version | No entry, or stale evidence | Unverified: the SDK supports it but Studio cannot show a current status | Not eligible for a new pin until verified |
| Does not support the version, and no record claims that it does | Status APPROVED | Not SDK-supported; not a conflict | Not pinnable |
| Does not support the version, but a record claims that it does | Any | Conflict | Not pinnable until reconciled |
| Not queryable | Any | The SDK facts are UNAVAILABLE (section 4.2) | Not pinnable; the register facts are still shown |

SDK silence about a contract is not by itself a conflict. It is a conflict only when some record claims that the SDK supports it. A conflict is reported, never resolved silently, and the reconciliation is made upstream: by the SDK owner, the contract owner, or a corrected register entry.

## 5. Capabilities and contracts

A capability maps to one or more contracts, each with its own version, status, SDK support and maturity. Discovery lists contracts, grouped by capability. A capability has no status of its own: it MUST NOT be described as approved, supported or usable except by stating its contracts' facts. For example the `sense` capability lists the `sense`, `stream` and `frame_graph` contracts separately.

## 6. The listing

For every contract, discovery MUST be able to supply these fields. The names are illustrative.

| Field | Content |
|---|---|
| Capability | The capability identifier |
| Contract and version | The contract name and exact version |
| Owning repository | The repository that owns the contract |
| Contract status | The owner's status in the existing terms, with its evidence |
| SDK support | Supported, not supported, or unavailable (SDK absent or not queryable), with the SDK version observed |
| Maturity layers | The five layers of MATURITY_MODEL, each with its own evidence or an explicit "no evidence recorded" |
| Source | Which sources supplied each fact: the SDK, the register, or both |
| Freshness | The evidence freshness condition for each recorded fact |
| Pinnable | Whether the contract may be pinned now, and the reason if not (section 4.6) |
| Project relationship | When a project is given, its relationship to the contract (section 7) |

A frontend MUST be able to expose all of these fields. This specification says what information must be available, not how it is presented: commands, formats, exit codes and any interactive selection belong to KOS-STUDIO-004.

Draft, proposed and not-available contracts MUST appear in the listing with their status, marked not pinnable. They MUST NOT be presented as usable, offered as a pin choice, or relied on (STUDIO-FR-06).

## 7. Relationship to a project

Given a project, discovery reports observations. They are not a second compatibility model. KOS-STUDIO-002 owns the outcomes, the diagnostics and the manifest fields, and each observation below maps to them.

| Observation | Meaning | Mapped to the 002 model |
|---|---|---|
| Required and pinned, SDK-supported, status consistent | The declaration fits the facts | COMPATIBLE for the contract axis |
| Required but not pinned | The project needs a capability without a pinned contract | The project-level warning diagnostic of 002 for an unpinned capability; not an axis failure |
| Pinned, the SDK implements the contract but not that exact version | The version is not supported | INCOMPATIBLE for the contract axis, with the SDK's own code |
| Pinned, the SDK does not implement the contract, or cannot be queried | Support cannot be established | UNAVAILABLE for the contract axis |
| Pinned, the contract's status is not APPROVED, or the sources conflict | The contract may not be pinned | UNAVAILABLE for the contract axis, with the reason |
| Pinned, SDK-supported, evidence missing or stale | The status is not currently verified | A non-blocking warning. The SDK still supports the version, so an existing pin is not made invalid by an old snapshot; no new pin is offered until the evidence is current |
| Pinned but not listed in `required_capabilities`, or required but never pinned | Declaration inconsistency | Reported as an observation only; 002 decides its severity |
| Not required | No relationship | Listed with no project relationship |

The distinction in the last two evidence rows is deliberate: contrary evidence (a conflict or a non-approved status) blocks; absence of current evidence warns. The diagnostic codes are in DISCOVERY_DIAGNOSTICS_AND_SCENARIOS and use the 002 diagnostic record.

## 8. Fail-safe and read-only rules

1. Discovery MUST be read-only. It MUST NOT modify an upstream contract, the SDK, the register, a project file or the Studio state of a project.
2. Studio MUST NOT promote a draft or proposed contract, whether by relabelling, by pinning, or by treating it as approved.
3. Studio MUST NOT treat an unavailable dependency as supported, and MUST NOT treat an unqueryable SDK as an empty one.
4. Studio MUST NOT substitute a different contract version for an incompatible one silently. Any offered alternative is shown as an alternative, never applied.
5. Studio MUST NOT define a contract, a schema or a model of its own for a capability, and MUST NOT vendor a canonical schema. Where a contract is missing, unclear or contradictory, Studio reports it and the gap is raised with the owning repository (STUDIO-NFR-07).
6. Discovery MUST NOT use the network or query an upstream repository at run time in the first release (STUDIO-NFR-01). It reads the installed SDK and the register that ships with Studio.
7. The result MUST be deterministic for the same SDK, register and project (STUDIO-NFR-02), including the order of the listing.
8. Discovery MUST NOT collect telemetry (OD-11) and MUST NOT provide a plugin or extension mechanism for providers (OD-10).

## 9. Boundaries of the first release

| Item | Treatment |
|---|---|
| Sense, stream and frame_graph contracts at the versions the SDK supports | The only contracts that can be SDK-supported and pinnable, subject to section 4.6 |
| Motion, Mind and Skill | Listed with the status the register records (draft or proposed); not pinnable; not relied on |
| Control Plane API | Listed with its recorded status; not pinnable; integration is only through the SDK and only once a Control Plane contract is approved (OD-08) |
| Simulation | Listed as not available; no placement or interface exists |
| Core | Recorded as having no Python or network surface; Studio does not call it directly, and it is not a discovery provider |
| The SDK itself | A boundary, not a capability; the first release depends on a compatible SDK release, which does not yet exist (Part B is blocked on it) |

## 10. Open items for Part B

The register's shipped encoding and how Studio finds it; how the SDK is queried when several versions are installed; the form of the pin-eligibility result; the discovery diagnostic names (proposed in DISCOVERY_DIAGNOSTICS_AND_SCENARIOS); and how the listing is ordered. None is decided here.
