# Compatibility and Migration

**Status:** PROPOSED, Part A specification of KOS-STUDIO-002 (see [README.md](README.md)). Documents only. It states requirements on a future implementation; version-range syntax and migration code are Part B decisions.

## 1. Purpose

Define how Studio decides whether a project can be used with the Studio, SDK and contracts that are present, how a manifest from an older format is migrated, and when Studio refuses (STUDIO-FR-02, STUDIO-FR-04, STUDIO-NFR-07, STUDIO-NFR-10, STUDIO-NFR-11). Terms are in [PROJECT_CONTRACT.md](PROJECT_CONTRACT.md); states are in [LIFECYCLE.md](LIFECYCLE.md).

## 2. The four versions

| Axis | Version | Declared by | Compared with |
|---|---|---|---|
| 1. Manifest format | Integer `format_version` | The manifest | The range of formats this Studio release supports |
| 2. Studio | Studio's own Semantic Version | `requires.studio` (optional range) | The running Studio version |
| 3. SDK | The Kritva SDK package version | `requires.sdk` (range) | The SDK available to Studio |
| 4. Contracts | One exact version per pinned contract | `contract_requirements` | The contract versions the SDK reports as supported |

Studio's version is independent of every upstream contract version. A project records the contract versions it targets; Studio never infers them.

## 3. Compatibility policy

Studio MUST check the axes in the order above and MUST report every axis it could check, not only the first failure, unless a later axis cannot be evaluated because an earlier one failed (then that axis is reported as not evaluated).

### 3.1 Axis 1: manifest format

| Condition | Outcome |
|---|---|
| `format_version` equals the current format of this Studio | COMPATIBLE |
| Older, inside the supported range | COMPATIBLE_WITH_WARNING; a migration is available (section 5) |
| Older than the oldest supported format | INCOMPATIBLE; no migration is offered by this release |
| Newer than this Studio knows | INCOMPATIBLE; Studio MUST refuse and MUST NOT guess at the fields |
| Missing, not an integer, or less than 1 | INCOMPATIBLE; reported as a malformed field |

### 3.2 Axis 2: Studio

| Condition | Outcome |
|---|---|
| `requires.studio` absent | COMPATIBLE; no constraint is declared |
| The running Studio satisfies the range | COMPATIBLE |
| It does not | INCOMPATIBLE |

### 3.3 Axis 3: SDK and Python

| Condition | Outcome |
|---|---|
| The SDK cannot be found or imported | UNAVAILABLE |
| The SDK version satisfies `requires.sdk` | COMPATIBLE |
| The SDK version does not satisfy it | INCOMPATIBLE |
| The SDK is a pre-release build that satisfies the range | COMPATIBLE_WITH_WARNING, stating that it is a pre-release |
| `environment.python` is lower than the Python version the SDK requires | INCOMPATIBLE, because the manifest allows an interpreter the SDK does not support |

The SDK has a preview tag, `v0.1.0rc1` (kritva-sdk commit `347dd5fd9705593fe6896b36f8ad0cf483fddc10`, version `0.1.0rc1`), and carries a pre-release marker. It has no GitHub Release, and no published installable package has been verified; a tag is neither. So until a compatible release exists this axis can be evaluated only against a pre-release build, and an implementation (Part B) is blocked by OD-04.

Amendment (2026-12-31): the paragraph above said that the SDK had no release or tag. The Owner created the preview tag on 2026-12-24 under kritva-program D-241, so the statement about the tag is corrected; the statement about a release and the OD-04 block are unchanged. The evidence is in [PART_B_READINESS.md](../../../planning/tasks/KOS-STUDIO-002/PART_B_READINESS.md). Nothing else in this accepted Part A specification changes.

### 3.4 Axis 4: contracts

Studio MUST use the SDK's supported-contract declarations as the only authority and MUST NOT keep its own list of supported contracts (STUDIO-NFR-10). For each `contract_requirements` entry:

| Condition | Outcome |
|---|---|
| The SDK does not implement a contract of that name | UNAVAILABLE; the contract is never reported as supported |
| The SDK implements it and supports the exact version | COMPATIBLE |
| The SDK implements it but not that exact version, including a version written as a range | INCOMPATIBLE; the upstream code for an unsupported version is passed through unchanged (DIAGNOSTICS_AND_VALIDATION) |
| The version is not a string | INCOMPATIBLE; the upstream malformed-field code is passed through unchanged |

A contract that is draft, proposed or not available is not pinnable: it is reported UNAVAILABLE or INCOMPATIBLE by the rules above and is never presented as supported. How its maturity is established and shown is owned by KOS-STUDIO-003. A required capability without a pinned contract is reported as a project-level diagnostic and is not by itself an axis failure.

## 4. Outcomes and the compatibility report

| Outcome | Meaning | Blocks validation |
|---|---|---|
| COMPATIBLE | The axis is satisfied | No |
| COMPATIBLE_WITH_WARNING | The axis is satisfied with a stated caveat, for example a pre-release SDK or an older format that can be migrated | No |
| INCOMPATIBLE | A version that is present does not satisfy the project or this Studio | Yes |
| UNAVAILABLE | What the check needs is not present, so no compatibility judgement can be made | Yes for validation; see DIAGNOSTICS_AND_VALIDATION for dependencies needed only later |

The overall outcome is the most severe axis outcome in the order INCOMPATIBLE, UNAVAILABLE, COMPATIBLE_WITH_WARNING, COMPATIBLE. "Unavailable" and "incompatible" MUST stay distinct: a missing SDK is not a known-bad version.

A compatibility report MUST be deterministic for the same inputs and MUST contain, for each axis in the order of section 2: the outcome, the requirement as the project declared it, what was found, and the diagnostics that explain it, plus the overall outcome. It MUST NOT contain a timestamp or any value that changes between identical runs; a time MAY be added to the validation record outside the report.

## 5. Migration

Migration changes a manifest from an older supported format to a newer one.

1. **Explicit only.** Migration MUST run only on a developer's explicit request. Opening, listing or validating a project MUST NOT migrate it (STUDIO-NFR-09).
2. **Forward only.** Studio MUST NOT downgrade a manifest. A manifest newer than Studio knows is refused.
3. **Deterministic and composable.** Migration from format N to N+1 is a defined step; a migration across several versions is the ordered composition of those steps. The same input MUST produce the same output.
4. **Dry run.** Studio MUST offer a dry run that reports exactly what would change without writing any file.
5. **Backup.** Before replacing the manifest, Studio MUST keep a copy of the previous file. A backup is Studio-managed, needed until the developer removes it, and Studio MUST NOT delete it.
6. **Atomic replacement and verification.** The migrated manifest MUST be validated for structure before it replaces the old one, and the replacement MUST follow LIFECYCLE section 6.
7. **Preservation.** A migration MUST keep every key it does not need to change, including unknown keys. It MUST either keep comments and formatting or state before it runs that they will not be kept. It MUST NOT change pinned contract versions, the SDK range or any other developer decision unless the format change requires it, and then it MUST report each such change.
8. **Result state.** After a migration the project is CONFIGURED or STALE (LIFECYCLE section 4); the old validation no longer applies because the format version is in the fingerprint.
9. **No-op.** Migrating a manifest that is already current changes nothing and says so.

### 5.1 Refusal

Studio MUST refuse to migrate, and change no file, when the manifest is newer than known, older than the oldest supported format, malformed so that it cannot be read, in an ARCHIVED project, in a project that needs recovery, or while another write operation holds the project. Each refusal MUST say why and what the developer can do next.

## 6. Version policy

| Topic | Proposal |
|---|---|
| Supported formats | Each Studio release declares the range of manifest formats it reads and migrates; the range is part of that release's documentation |
| First release | The only format is 1. The migration mechanism is specified here, and no migration step exists yet |
| Dropping a format | A release that stops supporting a format MUST say so in its release notes and SHOULD keep a documented way to migrate before removal |
| Studio versioning | Studio follows Semantic Versioning; a breaking change to the manifest format is a new format version, and a new format version is an owner-reviewed change to this specification |
| No full matrix | Studio is not required to publish a matrix of every Studio, SDK and contract combination in the first release; it MUST detect and report an incompatibility when it meets one |

## 7. Open items for Part B

The version-range syntax for `requires.studio` and `requires.sdk` (the SDK is a Python package, so the Python packaging specifier syntax is the reference candidate); how the SDK version and its supported contracts are read; the backup location and naming; and how a pre-release SDK is treated once releases exist. None is decided here.
