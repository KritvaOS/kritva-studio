# Workspace and Project Contract

**Status:** PROPOSED, Part A specification of KOS-STUDIO-002 (see [README.md](README.md)). Documents only. The layout and example below are illustrative and are not an approved schema.

## 1. Purpose

Define what a Studio workspace and project are, which files belong to the developer and which to Studio, how things are named, and the logical model of the project manifest, so that a project can be created, opened, listed, validated and reproduced from plain, versioned files (STUDIO-FR-01, STUDIO-NFR-08).

## 2. Terms

| Term | Meaning |
|---|---|
| Workspace | A directory that contains zero or more projects. It has no manifest of its own in the first release. |
| Project | A directory identified by a manifest file at its root. |
| Manifest | The owner-authored file `studio.toml` at the project root. It declares what the project is and needs. |
| Studio state | Files under `.studio/` in the project that Studio writes and manages. |
| Format version | The integer version of the manifest format (see COMPATIBILITY_AND_MIGRATION, PR2). |

## 3. Layout (illustrative)

```text
my-robot-project/
  studio.toml        owner-authored manifest
  .studio/           Studio-managed state
    state.json       archive flag and the last successful validation record
    validation.json  last validation diagnostics (disposable)
    journal.json     only while a multi-file operation is in progress, if Part B needs one
  src/               project sources (owned by the developer)
  tests/             project tests (owned by the developer)
```

A project MUST be recognised by `studio.toml` at its root. Studio MUST NOT infer a project from any other file. A workspace listing MUST report each direct child directory that contains a `studio.toml`, and MUST NOT follow symbolic links that leave the workspace.

## 4. File ownership

| Path | Owner | Studio MAY | Studio MUST NOT |
|---|---|---|---|
| `studio.toml` | Developer | Read; write only through an explicit edit or migration operation | Rewrite it on open, list or validate; add, remove or reorder content silently |
| `.studio/` | Studio | Create, read, replace and remove its own files | Store credentials, tokens or private keys; treat these files as the source of truth for project configuration |
| Everything else in the project | Developer | Read when a declared path points to it | Modify it |

The files under `.studio/` are classified in LIFECYCLE section 8 as required for recovery or disposable. Deleting a disposable file MUST NOT lose project configuration.

## 5. Naming

| Item | Rule |
|---|---|
| Project name | 1 to 64 characters; lower-case letters, digits and hyphen; MUST start with a letter; MUST NOT end with a hyphen |
| Project version | A Semantic Versioning 2.0.0 string, set by the developer |
| Directory name | Need not equal the project name; the manifest name is the identity |
| Paths in the manifest | Relative to the project root, with forward slashes; MUST NOT be absolute and MUST NOT contain `..` segments that leave the project |

Names are compared case-sensitively and, because the rule allows only lower case, uniquely. Two projects in one workspace MAY have the same name only if the developer chooses; Studio MUST report the duplication as a warning and MUST NOT rename either.

## 6. Manifest logical model

The model below is the contract. The TOML encoding in section 7 is one rendering of it. Field names are proposals for owner review.

| Field | Required | Type | Rule | Requirement |
|---|---|---|---|---|
| `format_version` | Yes | Integer, 1 or greater | The manifest format version; governed by the compatibility policy | STUDIO-FR-04 |
| `project.name` | Yes | String | Section 5 naming rule | STUDIO-FR-01 |
| `project.version` | Yes | String | Semantic Versioning 2.0.0 | STUDIO-FR-01 |
| `project.description` | No | String | Free text, at most 500 characters | |
| `requires.studio` | No | String | A version range of Studio the project supports | STUDIO-FR-02 |
| `requires.sdk` | Yes | String | A version range of the Kritva SDK the project supports. The SDK is consumed through that declared range and no schema is vendored | STUDIO-NFR-10, STUDIO-NFR-11 |
| `required_capabilities` | No | List of strings | What the project needs, by capability identifier (for example `sense`). It states a need; it does not imply that the capability or its contract is available or approved | STUDIO-FR-02 |
| `contract_requirements` | No | List of entries | Each entry has `contract` (the contract identifier as the SDK names it) and `version` (an exact version string). It is the exact contract identity used to validate the declared needs | STUDIO-FR-02 |
| `environment.python` | Yes | String | The minimum Python version, which MUST NOT be lower than the SDK's own requirement (currently 3.12) | STUDIO-NFR-11, STUDIO-FR-11 |
| `environment.requirements` | No | String | A relative path to a developer-owned file that lists the project's Python requirements | STUDIO-FR-11 |
| `target_profile` | No | Table | An optional robot or target profile. Studio stores it and validates only its shape: a table whose keys are strings and whose values are strings, numbers, booleans or lists of those. Studio MUST NOT give it meaning in the first release | STUDIO-FR-12 |

Rules on the model:

1. `required_capabilities` and `contract_requirements` are separate on purpose. A required capability does not imply an available contract, and a pinned contract does not by itself make a capability required.
2. A contract version MUST be exact; a range is not accepted for a contract. Only a contract that the installed SDK reports as supported MAY be pinned. A draft, proposed or not-available contract MUST NOT be pinned as supported (KOS-STUDIO-003 owns how that status is established).
3. Validation of the declared needs and pinned contracts goes through the SDK's typed models and supported-contract declarations. Studio MUST NOT validate against a copy of a canonical schema and MUST NOT define a competing model (STUDIO-NFR-10, STUDIO-FR-07).
4. The manifest MUST NOT contain a credential, token or private key (STUDIO-NFR-04).
5. Unknown keys in a known table MUST produce a warning diagnostic and MUST NOT make the manifest invalid by themselves. A `format_version` newer than Studio knows MUST be refused (COMPATIBILITY_AND_MIGRATION, PR2).

## 7. Encoding

| Aspect | Proposal |
|---|---|
| Format | TOML, UTF-8, file name `studio.toml` |
| Reading | By a TOML parser that implements the TOML specification; the Python 3.12 standard-library parser is the reference choice |
| Key order | Not significant for meaning; significant for diffs, so any Studio write MUST be deterministic |
| Size | Studio SHOULD refuse a manifest larger than 1 MiB with a clear diagnostic |

The logical model in section 6 is independent of the encoding. A different encoding would need a new format version and an owner decision.

## 8. Writes to the manifest

1. Studio MUST NOT write `studio.toml` while creating a listing, opening or validating a project (STUDIO-NFR-09).
2. Studio MAY write the manifest only in a creation, an explicit edit or an explicit migration operation, each requested by the developer.
3. Every write MUST be deterministic for the same input, validated before it replaces the file, and atomic (LIFECYCLE section 6).
4. A write MUST either preserve the developer's comments and formatting or state before it runs that they will not be preserved. A specification of the writer is not part of Part A, and this document does not mandate a TOML writer or library.
5. A migration MUST leave a backup of the previous file before replacing it (COMPATIBILITY_AND_MIGRATION, PR2).

## 9. Portability and reproducibility

A project SHOULD be reproducible on another machine, subject to its declared prerequisites (STUDIO-NFR-08):

- Everything the project depends on is declared in plain files that can be version-controlled: the manifest and the requirements file it names.
- Declared paths are relative, so the project directory can move.
- Studio state under `.studio/` is not needed to reproduce the project; it MAY be excluded from version control, and its loss MUST NOT change the project's configuration.
- Behaviour is deterministic for the same manifest and the same pinned contracts (STUDIO-NFR-02).
- Reproducibility is limited to what the project declares; it does not extend to operating-system libraries, hardware or an undeclared environment (see ENVIRONMENT, PR2).

## 10. Illustrative manifest

This example is not a schema and uses no approved field beyond the proposals above.

```toml
format_version = 1
required_capabilities = ["sense"]

[project]
name = "line-follower"
version = "0.1.0"
description = "Example project"

[requires]
sdk = ">=0.1.0rc1,<0.2"

[[contract_requirements]]
contract = "sense"
version = "0.1.0"

[environment]
python = "3.12"
requirements = "requirements.txt"

[target_profile]
name = "bench-rig"
```

Amendment (2026-12-23; audit finding KCI-X-17; Owner decision of 2026-12-22: "Prepare the SDK pre-release and Studio compatibility update; the Owner creates the tag after commit and tree verification."): the example `requires.sdk` range was `">=0.1,<0.2"`. Under PEP 440 that range admits no pre-release of 0.1.0 for two reasons: a pre-release sorts before its final release, so `0.1.0.dev0` (the SDK version at the time) and the proposed pre-release `0.1.0rc1` are both lower than `0.1` and fail `>=0.1`; and a range admits pre-releases only when one of its own bounds names one. The example now reads `">=0.1.0rc1,<0.2"`: it admits `0.1.0rc1`, later 0.1 pre-releases and the final 0.1.x releases, and keeps the upper bound `<0.2`. The lower bound is final only once the owner confirms the SDK pre-release tag name; until then it is the proposed value. The example stays illustrative: the range syntax (section 11) and how a pre-release SDK is treated once releases exist (COMPATIBILITY_AND_MIGRATION section 7) stay open. Nothing else in this accepted Part A specification changes.

## 11. Open items for Part B

The exact field names and the machine-readable schema; the version-range syntax; whether a workspace needs its own manifest; the writer and its comment-preservation behaviour; and the validation of the shape-only target profile. Each is decided in the Part B design or by the owner, and none is decided here.
