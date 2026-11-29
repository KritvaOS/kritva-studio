# Discovery Diagnostics and Scenarios

**Status:** PROPOSED, Part A specification of KOS-STUDIO-003 (see [README.md](README.md)). Documents only. Code names are proposals. The scenarios are specification-level and are executed in Part B; none requires an implementation to exist. Presentation, exit codes and commands belong to KOS-STUDIO-004.

## 1. Purpose

Define the diagnostics that discovery adds, on the diagnostic record of KOS-STUDIO-002, and the scenarios that show discovery behaves as specified (STUDIO-FR-06, STUDIO-FR-07, AC-007, AC-014). This document defines no second diagnostic framework.

## 2. Use of the 002 record

Every discovery diagnostic is a record of KOS-STUDIO-002 DIAGNOSTICS_AND_VALIDATION section 2: `source`, `code`, `severity`, `blocking`, `path`, `expected`, `found`, `message`, `next_step`. The same rules apply: stable identity (source, code, path); deterministic order by path, code and message; `next_step` actionable and not tied to a command line; no timestamp or machine path in the content.

1. A violation raised by the SDK keeps the SDK's code, message and path unchanged with `source` `sdk`.
2. Codes originated by Studio are prefixed `STUDIO-`. The codes of this document are prefixed `STUDIO-CAP-`.
3. Where 002 already defines the diagnostic, 003 reuses it: the SDK missing, a contract the SDK does not implement, a required capability without a pinned contract, and an unsupported or malformed pinned version.
4. `blocking` follows the rule of DISCOVERY_MODEL section 7: contrary evidence blocks, and absence of current evidence warns. Discovery diagnostics are blocking only for a contract that a project pins; in a listing with no project they inform and block nothing.

## 3. Reused 002 diagnostics

| Situation | Diagnostic | Source |
|---|---|---|
| The SDK is not installed | `STUDIO-COMPAT-SDK-MISSING` (UNAVAILABLE, blocking) | 002 |
| The SDK is outside the declared range | `STUDIO-COMPAT-SDK-RANGE` (ERROR, blocking) | 002 |
| The SDK does not implement the pinned contract | `STUDIO-COMPAT-CONTRACT-UNKNOWN` (UNAVAILABLE, blocking) | 002 |
| The pinned version is unsupported | The SDK's unsupported-contract-version code, unchanged | sdk |
| The pinned version is not a string | The SDK's malformed-field code, unchanged | sdk |
| A required capability has no pinned contract | `STUDIO-CAPABILITY-UNPINNED` (WARNING, non-blocking) | 002 |

## 4. Diagnostics added by discovery

| Code | Severity | Blocking | Raised when |
|---|---|---|---|
| `STUDIO-CAP-SDK-QUERY-FAILED` | UNAVAILABLE | Yes, for a pin | The SDK is present but the supported contracts cannot be queried. It is never read as an empty list |
| `STUDIO-CAP-REGISTER-UNREADABLE` | UNAVAILABLE | No | The register that ships with Studio cannot be read or is malformed. The SDK facts are still shown, and register facts are unavailable |
| `STUDIO-CAP-UNKNOWN-CONTRACT` | UNAVAILABLE | Yes, for a pin | A name is in neither the SDK nor the register |
| `STUDIO-CAP-STATUS-NOT-APPROVED` | UNAVAILABLE | Yes, for a pin | A pinned contract is recorded DRAFT, PROPOSED or NOT_AVAILABLE. `found` carries the owner's term and revision |
| `STUDIO-CAP-SOURCE-CONFLICT` | UNAVAILABLE | Yes, for a pin | The SDK and the register disagree about support or status. Both facts are in `expected` and `found` |
| `STUDIO-CAP-EVIDENCE-MISSING` | WARNING | No | A supported contract has no register entry or no complete evidence record |
| `STUDIO-CAP-EVIDENCE-STALE` | WARNING | No | The evidence is stale by the freshness rule. A status is not changed by this |
| `STUDIO-CAP-MATURITY-INCONSISTENT` | WARNING | No | A higher layer has evidence and a lower layer has none |
| `STUDIO-CAP-OWNER-TERM-UNRECOGNISED` | WARNING | No | An owner records a status term that is not one of the existing terms. A pin of it is also reported by `STUDIO-CAP-STATUS-NOT-APPROVED` |

A pinned contract whose version the SDK does not support is reported by the SDK's own code, not by a `STUDIO-CAP-` code. A required capability that is not pinned is reported by 002's code. Discovery adds no diagnostic for a capability the project does not require.

## 5. Scenarios

Each scenario states the condition and the expected outcome. They are executed in Part B.

| ID | Scenario | Expected outcome |
|---|---|---|
| DS-01 | Sense, stream and frame_graph 0.1.0 with the SDK supporting them and current verified register entries | Each listed APPROVED with SDK support evidenced; pinnable; layers 3 to 5 "no evidence recorded"; no blocking diagnostic |
| DS-02 | Motion 0.1.0-draft is listed | Status DRAFT with the owner's wording; not pinnable; not offered as a pin choice |
| DS-03 | Mind 0.1.0-draft is listed, with its tag and its accepted task in the register notes | Status PROPOSED as the owner records it; not pinnable; the tag and the task acceptance are not shown as approval |
| DS-04 | Skill is listed | Status PROPOSED, no version shown, no schema; not pinnable |
| DS-05 | Control Plane API v0.1 is listed | Status DRAFT; not pinnable; no direct client; integration only through the SDK and only once approved (OD-08) |
| DS-06 | Simulation is listed | NOT_AVAILABLE with the reason; nothing to pin |
| DS-07 | A project requires a capability and pins no contract | 002's unpinned-capability warning; not an axis failure; the listing is unchanged |
| DS-08 | A project pins a draft contract | `STUDIO-CAP-STATUS-NOT-APPROVED`, UNAVAILABLE, blocking; the contract is not treated as supported |
| DS-09 | A project pins a name that neither source knows | `STUDIO-CAP-UNKNOWN-CONTRACT`, UNAVAILABLE, blocking, with the next step of CONTRACT_STATES_AND_BEHAVIOUR 3.2 |
| DS-10 | A project pins an unsupported version of a supported contract | The SDK's unsupported-version code, unchanged, with expected and found versions; a supported version is shown as an alternative and not applied |
| DS-11 | The SDK is not installed | `STUDIO-COMPAT-SDK-MISSING`; the SDK facts are UNAVAILABLE; the register facts are shown; no contract is reported unsupported on that basis |
| DS-12 | The SDK is present but `supported_contracts()` fails | `STUDIO-CAP-SDK-QUERY-FAILED`; not read as an empty list |
| DS-13 | The SDK supports a version the register lists as DRAFT | `STUDIO-CAP-SOURCE-CONFLICT`; not pinnable; neither source is changed |
| DS-14 | The register lists APPROVED and the SDK is silent | Not SDK-supported and not a conflict; not pinnable; no conflict diagnostic unless a record claims SDK support |
| DS-15 | A record claims SDK support the SDK does not have | `STUDIO-CAP-SOURCE-CONFLICT`; not pinnable |
| DS-16 | The SDK supports a contract with no register entry | `STUDIO-CAP-EVIDENCE-MISSING`, WARNING, non-blocking; not offered as a new pin; an existing pin still validates |
| DS-17 | The register evidence passes the age limit | `STUDIO-CAP-EVIDENCE-STALE`, WARNING; the status is unchanged and not shown as currently verified |
| DS-18 | A higher layer has evidence and a lower one has none | `STUDIO-CAP-MATURITY-INCONSISTENT`; both layers shown as recorded; neither corrected |
| DS-19 | An owner records a status term outside the existing terms | `STUDIO-CAP-OWNER-TERM-UNRECOGNISED`; the term shown as written and not mapped |
| DS-20 | The register is unreadable | `STUDIO-CAP-REGISTER-UNREADABLE`, non-blocking; the SDK facts and project validation continue; no register fact is invented |
| DS-21 | A listing is requested twice with the same SDK, register and project | Identical content and order (STUDIO-NFR-02) |
| DS-22 | Discovery runs with no network | It completes, and it makes no network or upstream query (STUDIO-NFR-01) |
| DS-23 | Read-only check | After discovery, every upstream contract, the SDK, the register and every project file are unchanged, and no project state is written |
| DS-24 | A listing with no project | No project relationship is shown and no diagnostic is blocking |
| DS-25 | Completeness | Every diagnostic has all fields of the 002 record; every `next_step` is actionable; no code of the SDK is renamed |

## 6. Boundaries

| Concern | Owner |
|---|---|
| The diagnostic record, ordering and validation procedure | KOS-STUDIO-002 |
| The discovery diagnostics, the states and the scenarios | This specification |
| Commands, output format, exit codes and presentation | KOS-STUDIO-004 |
| The meaning of an SDK violation or a contract status | The SDK and the owning capability repository |

## 7. Open items for Part B

The code names; how the pin-eligibility and the conflict diagnostics are composed in one report; how the register snapshot is named in the report; and the test harness that executes the scenarios. None is decided here.
