# Diagnostics and Validation

**Status:** PROPOSED, Part A specification of KOS-STUDIO-002 (see [README.md](README.md)). Documents only. Code names, the record's encoding and any test harness are Part B decisions; the scenarios are specification-level and are executed in Part B.

## 1. Purpose

Define what a diagnostic is, how SDK errors map to it, how validation proceeds, and the scenarios that show it works (STUDIO-FR-07, STUDIO-NFR-02, STUDIO-NFR-07, STUDIO-NFR-10). How diagnostics are shown in commands, and exit codes, belong to KOS-STUDIO-004.

## 2. The diagnostic record

| Field | Rule |
|---|---|
| `source` | `sdk` for a violation raised through the SDK, or `studio` for one Studio originates |
| `code` | An SDK violation keeps the upstream code unchanged, for example the unsupported-contract-version code. A Studio code is prefixed `STUDIO-` |
| `severity` | ERROR, WARNING or UNAVAILABLE |
| `blocking` | Whether the diagnostic prevents validation from passing (section 3) |
| `path` | The location, in the form `file#field path`, for example `studio.toml#contract_requirements[0].version`; for an SDK violation, the upstream path appended to the file or payload it was found in |
| `expected` | What was required, or null when not applicable |
| `found` | What was present, or null when not applicable |
| `message` | For an SDK violation, the upstream message unchanged; for a Studio diagnostic, a clear statement |
| `next_step` | What the developer can do next. Required for every ERROR and UNAVAILABLE |

A diagnostic has a stable identity: the tuple (`source`, `code`, `path`). The same input MUST produce the same identities. Studio MUST NOT parse an upstream message to fill `expected` or `found`; it fills them only when it has the values itself, and otherwise leaves them null.

## 3. Severity and blocking

| Kind | Severity | Blocking |
|---|---|---|
| Validation error: the project does not meet a requirement | ERROR | Yes |
| Validation warning: something is allowed but the developer should know | WARNING | No |
| Unavailable dependency needed for validation, for example no SDK | UNAVAILABLE | Yes |
| Unavailable dependency needed only for a later operation, for example an environment not yet created | UNAVAILABLE | No |

Validation passes if and only if there is no blocking diagnostic. `blocking` is recorded explicitly because severity alone does not say whether an unavailable dependency stops validation or only a future operation.

## 4. Codes

SDK codes are whatever the SDK defines and are never renamed, wrapped or translated. The Studio codes below are a proposed initial catalogue; their names are proposals.

| Code | Severity | Blocking | Raised when |
|---|---|---|---|
| `STUDIO-MANIFEST-UNPARSEABLE` | ERROR | Yes | `studio.toml` cannot be parsed or exceeds the size limit |
| `STUDIO-MANIFEST-MISSING-FIELD` | ERROR | Yes | A required field is absent |
| `STUDIO-MANIFEST-UNKNOWN-FIELD` | WARNING | No | An unknown key is present in a known table |
| `STUDIO-NAME-INVALID` | ERROR | Yes | The project name breaks the naming rule |
| `STUDIO-NAME-DUPLICATE` | WARNING | No | Two projects in one workspace share a name |
| `STUDIO-PATH-INVALID` | ERROR | Yes | A declared path is absolute or leaves the project |
| `STUDIO-FORMAT-NEWER` | ERROR | Yes | The format version is newer than Studio knows |
| `STUDIO-FORMAT-UNSUPPORTED` | ERROR | Yes | The format is older than the oldest supported, or malformed |
| `STUDIO-FORMAT-MIGRATION-AVAILABLE` | WARNING | No | An older supported format can be migrated |
| `STUDIO-COMPAT-STUDIO-RANGE` | ERROR | Yes | The running Studio does not satisfy `requires.studio` |
| `STUDIO-COMPAT-SDK-MISSING` | UNAVAILABLE | Yes | The SDK cannot be found |
| `STUDIO-COMPAT-SDK-RANGE` | ERROR | Yes | The SDK does not satisfy `requires.sdk` |
| `STUDIO-COMPAT-SDK-PRERELEASE` | WARNING | No | The SDK is a pre-release build |
| `STUDIO-COMPAT-PYTHON` | ERROR | Yes | `environment.python` is below the SDK's requirement |
| `STUDIO-COMPAT-CONTRACT-UNKNOWN` | UNAVAILABLE | Yes | The SDK implements no contract of the pinned name |
| `STUDIO-CAPABILITY-UNPINNED` | WARNING | No | A required capability has no pinned contract |
| `STUDIO-LIFECYCLE-ARCHIVED` | ERROR | Yes | A write or validate operation targets an archived project |
| `STUDIO-LIFECYCLE-RECOVERY-NEEDED` | ERROR | Yes | An interrupted operation was detected |
| `STUDIO-LIFECYCLE-LOCKED` | ERROR | Yes | Another write operation holds the project |
| `STUDIO-ENV-MISSING` | UNAVAILABLE | No | No project environment exists |
| `STUDIO-ENV-MISMATCH` | WARNING | No | The environment does not match the declaration |
| `STUDIO-ENV-INCOMPLETE` | ERROR | No | A create did not complete |

The unsupported-contract-version and malformed-field findings for a pinned contract come from the SDK and keep the SDK's codes. Codes for capability discovery and maturity belong to KOS-STUDIO-003.

## 5. Mapping from the SDK

The SDK reports a contract violation as a code, a path and a message, ordered by path, code and message, and reports an unsupported contract version with a dedicated code. Studio maps each to a diagnostic with `source` `sdk`, the code and message unchanged, severity ERROR and `blocking` true, and the path placed after the file or payload name. Studio adds only `next_step`. Studio MUST NOT reinterpret, merge or reword an SDK violation (STUDIO-FR-07, STUDIO-NFR-07).

## 6. Order and completeness

1. Diagnostics MUST be ordered deterministically by path, then code, then message, matching the SDK's ordering, so that the same project and the same pinned contracts always give the same list (STUDIO-NFR-02).
2. A diagnostic MUST carry every field of section 2. `expected` and `found` MAY be null only where they do not apply.
3. A diagnostic's content MUST NOT contain a timestamp, a random value or an absolute path of the developer's machine; those MAY appear in the validation record metadata.
4. `next_step` MUST be actionable and specific, naming the file, field or kind of action, and MUST NOT depend on a particular command line, whose form belongs to KOS-STUDIO-004.

## 7. Validation procedure

Validation runs these stages in order. A failure in stage 1 stops the later stages because there is nothing to read; in every other case later stages still run, so the developer sees all diagnostics at once, except where a stage names a prerequisite.

| Stage | Work | Needs |
|---|---|---|
| 1. Read | Locate `studio.toml`, check the size, parse it | The file |
| 2. Structure | Required fields, types, naming, paths, unknown keys, secret-free manifest | Stage 1 |
| 3. Compatibility | The four axes and the report (COMPATIBILITY_AND_MIGRATION) | Stage 2 |
| 4. Contracts | Validate the pinned contracts and, when requested, a named payload or fixture against a pinned contract, through the SDK's typed models | Stage 3 has no UNAVAILABLE SDK |
| 5. Environment | Inspect the project environment; report only | Nothing |

The first release declares no fixtures in the manifest. Validating a payload or fixture is an explicit operation whose inputs are a file and a pinned contract identity; how a project might declare fixtures is an open item (section 10). Studio MUST NOT validate against a copy of a canonical schema (STUDIO-NFR-10).

The result is PASSED if there is no blocking diagnostic, and FAILED otherwise. On PASSED, Studio records the fingerprint (LIFECYCLE section 3), and the project is VALIDATED. Validation changes only the validation record and diagnostics under `.studio/`; it never writes the manifest (STUDIO-NFR-09).

## 8. Validation scenarios

These scenarios are the validation strategy of Part A. Each states the condition and the expected outcome, and none requires an implementation to exist. Part B implements and executes them.

| ID | Scenario | Expected outcome |
|---|---|---|
| VS-01 | A valid project with compatible versions | PASSED; no blocking diagnostic; project VALIDATED; the manifest is byte-identical |
| VS-02 | A directory without `studio.toml` | Not recognised as a project; not listed; nothing written |
| VS-03 | A malformed manifest | `STUDIO-MANIFEST-UNPARSEABLE`, blocking, with the location; later stages not run; no file changed |
| VS-04 | A required field is missing | One `STUDIO-MANIFEST-MISSING-FIELD` per missing field; project NEW; nothing else changed |
| VS-05 | A manifest format newer than Studio knows | `STUDIO-FORMAT-NEWER`; compatibility INCOMPATIBLE; refused; no file changed |
| VS-06 | An older supported format | `STUDIO-FORMAT-MIGRATION-AVAILABLE` warning; not blocking; the manifest unchanged; applies once an older format exists |
| VS-07 | The SDK is not installed | `STUDIO-COMPAT-SDK-MISSING`; UNAVAILABLE; blocking; stage 4 not run |
| VS-08 | The SDK is outside the declared range | `STUDIO-COMPAT-SDK-RANGE` with `expected` and `found`; INCOMPATIBLE; blocking |
| VS-09 | A pinned contract version the SDK does not support | The SDK's unsupported-version code passed through unchanged; `source` `sdk`; INCOMPATIBLE; blocking |
| VS-10 | A pinned contract the SDK does not implement, for example one that is only a draft | `STUDIO-COMPAT-CONTRACT-UNKNOWN`; UNAVAILABLE; blocking; never reported as supported |
| VS-11 | A migration succeeds | A dry run reports the change and writes nothing; the real run keeps a backup, replaces the manifest atomically, and the project is CONFIGURED or STALE |
| VS-12 | A migration is refused | Newer, too old, malformed, archived, needing recovery or locked: refused with the reason and next step; no file changed |
| VS-13 | An operation is interrupted | Detected on next open as `STUDIO-LIFECYCLE-RECOVERY-NEEDED`; the previous valid content remains; a write is refused until recovery; nothing is deleted |
| VS-14 | The project environment is missing, incomplete or mismatched | `STUDIO-ENV-MISSING`, `STUDIO-ENV-INCOMPLETE` or `STUDIO-ENV-MISMATCH` reported; validation of configuration is unaffected |
| VS-15 | The manifest changes after a pass | The project becomes STALE; a change of the SDK version or its supported contracts also makes it STALE |
| VS-16 | Opening and listing | No file is changed, nothing is migrated or validated, and the network is not used |
| VS-17 | An archived project | Validate, edit and migrate are refused with `STUDIO-LIFECYCLE-ARCHIVED`; restore recomputes the state |
| VS-18 | A payload fails SDK validation | The SDK's codes, paths and messages are reported unchanged with `source` `sdk` |
| VS-19 | Completeness and order | Every diagnostic has all fields; the list is in the same order on every run for the same inputs; upstream codes are never renamed |
| VS-20 | Two write operations at once | The second is refused with `STUDIO-LIFECYCLE-LOCKED`; the first completes |

## 9. Boundaries

| Concern | Owner |
|---|---|
| The diagnostic record and the validation procedure | This specification |
| Command-line presentation, exit codes and the machine-readable output format | KOS-STUDIO-004 |
| How maturity and availability of capabilities are established and shown | KOS-STUDIO-003 |
| The meaning of an SDK or contract violation | The SDK and the owning capability repository |

## 10. Open items for Part B

The record's encoding; the code names; how an SDK violation's path is combined with the file path; how a project might declare fixtures; whether a stage can be skipped on request; and the test harness that executes the scenarios.
