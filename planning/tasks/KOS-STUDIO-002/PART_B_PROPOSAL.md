# KOS-STUDIO-002 Part B: implementation proposal

**Status:** PROPOSED for Owner review. Part B is not approved and not started, and this document authorises nothing. Prepared by Claude (AI assistant, advisory only); not independent review. Merging it records a proposal. It is not an approval of Part B, which the Owner gives separately and kritva-program records.

| Read with | For |
|---|---|
| [PART_B_READINESS.md](PART_B_READINESS.md) | Evidence for the SDK, the dependencies and the documentation corrections |
| [PART_B_ACCEPTANCE_CHECKLIST.md](PART_B_ACCEPTANCE_CHECKLIST.md) | The proposed criteria, PB-AC-01 to PB-AC-26, and the 20 scenarios |
| [docs/spec/studio-002/](../../../docs/spec/studio-002/README.md) | The accepted Part A specification, which stays authoritative. Where this proposal and the specification differ, the specification is right |

## 1. Summary

Part B would build a small Python package, `kritva-studio`, that lets a developer create, open, list, validate and migrate a project from plain files, inspect the project's Python environment, and see clear diagnostics. All behaviour is in a core library with a thin command line on top. The 20 accepted scenarios, VS-01 to VS-20, run automatically as the main proof.

**It cannot start yet.** The Owner has not approved it, and no installable SDK artifact has been verified. The Owner is asked for 14 decisions (section 9). The first three decide whether and when work starts.

## 2. What this proposal assumes

| Item | Value |
|---|---|
| Studio base | `KritvaOS/kritva-studio` `main` at `b8527ef7567ec1bbc4acb394a9e69f86e9937f7b` |
| SDK version | `kritva-sdk` `0.1.0rc1`, a preview and not a stable release |
| SDK commit | `347dd5fd9705593fe6896b36f8ad0cf483fddc10`, tag `v0.1.0rc1` (kritva-program D-241) |
| Range in the example manifest | `>=0.1.0rc1,<0.2` (Studio #31; illustrative) |
| Contracts that this SDK supports | `sense`, `stream` and `frame_graph`, each 0.1.0 |
| SDK artifact | **Unresolved.** No GitHub Release was found, and no installable package has been verified in any channel (PART_B_READINESS section 2 lists what was and was not checked). The proposal assumes the wheel `kritva_sdk-0.1.0rc1-py3-none-any.whl` with the recorded SHA-256 `b78e50d52c4752ee1b34b34514f81eeafeb8d8d65c89bf16bf9d4fb8a87287db`, once it can be obtained from an approved channel (PBD-02) |
| Platform | Ubuntu Linux (OD-14), Python 3.12 or later (OD-03, STUDIO-NFR-11) |

If the Owner chooses another SDK version or commit, sections 4.5 and 6 and the readiness assessment are checked again before work starts.

## 3. Scope

### 3.1 What Part B builds

| Area | Result | Specification | Requirements |
|---|---|---|---|
| Package and CLI foundation | Installable package `kritva_studio`, core separate from the CLI, a provisional command line, tests in CI | ARCHITECTURE principle 3 | STUDIO-NFR-03, NFR-06, NFR-11 |
| Workspace | A plain directory of projects; no manifest of its own | PROJECT_CONTRACT sections 2 to 5 | FR-01 |
| Project workflows | Create, open and list, with the state computed each time | LIFECYCLE sections 2 to 9 | FR-01, FR-03, NFR-09 |
| Manifest validation | Structure checks by Studio; contract checks by the SDK's typed models | PROJECT_CONTRACT section 6; DIAGNOSTICS_AND_VALIDATION sections 5 to 7 | FR-02, FR-07, FR-12, NFR-10 |
| Migration | Explicit, with dry run, backup, refusal and no-op | COMPATIBILITY_AND_MIGRATION section 5 | FR-04, NFR-09 |
| Environment | Declaration and inspection. Create and remove only if PBD-09 approves them | ENVIRONMENT | FR-11 |
| Diagnostics | One record type for every finding, as text and as JSON | DIAGNOSTICS_AND_VALIDATION sections 2 to 6 | FR-07, NFR-02 |
| Scenario tests | VS-01 to VS-20, automated | DIAGNOSTICS_AND_VALIDATION section 8 | All of the above |

The scenarios also need four supporting operations that the specification defines but the usual list of workflows leaves out: edit, archive, restore and recover (VS-12, VS-13, VS-17). PBD-10 asks the Owner to include them in their smallest form.

### 3.2 What Part B does not build

- Capability discovery, maturity and the register at run time (KOS-STUDIO-003), including the scenarios DS-01 to DS-25.
- The final CLI design, templates, a sample project and user documentation (KOS-STUDIO-004).
- Any network use except an explicit environment create, and any telemetry or plugin mechanism (OD-10, OD-11).
- Any release, tag or published package of Studio (OD-13 stays open).
- Any change to an SDK or capability contract. A gap is raised with its owner (STUDIO-NFR-07).

### 3.3 The accepted limitation stays

AC-008 was accepted with a limitation (STUDIO-FU-001): an SDK-originated violation may carry no expected or found value. Part B keeps it exactly. The SDK's violation at the assumed commit holds only a path, a code and a message. Studio leaves `expected` and `found` null in that case and never reads them out of a message. PB-AC-14 tests this.

## 4. Proposed design

Names of modules, files and commands are proposals. A choice that needs the Owner is marked with its decision.

### 4.1 Package and CLI foundation

- Distribution `kritva-studio`, import package `kritva_studio`, source under `src/`, built with a pinned setuptools as in kritva-sdk.
- Core modules: `diagnostics`, `manifest`, `storage` (atomic writes, lock, journal), `project`, `sdk_adapter`, `compatibility`, `validation`, `migration`, `environment`. The front end is `cli`, and no core module imports it.
- Commands: `create`, `list`, `open`, `validate`, `migrate`, `edit`, `archive`, `restore`, `recover`, `env inspect`, and `env create` and `env remove` if approved. Output is text, or JSON with `--format json`.
- Exit codes: 0 success, 1 a blocking diagnostic or a refusal, 2 wrong usage, 3 an internal error.
- KOS-STUDIO-004 owns the CLI inventory, output and exit codes (D-201) and is not approved. So the commands and codes above are marked provisional in `--help` and in the documentation, and KOS-STUDIO-004 may change them without a compatibility promise (PBD-08).
- One run-time dependency is proposed, `packaging`, for version ranges (PBD-05).

### 4.2 Workspace, create, open and list

- A workspace is any directory, and Studio stores nothing about it. Creating one means making the directory, and `create` does that if it does not exist. Managing one means listing its projects and warning about duplicates.
- `list` reads each direct child that holds `studio.toml`, sorts by directory name, and does not follow a symbolic link that leaves the workspace.
- `create` accepts an absent or empty directory. It builds the whole project in a staging directory and then moves it into place in one step, so a partial project never appears at the target. Section 4.3 gives the steps and the recovery path.
- The skeleton manifest has the format version, name and version. It leaves `requires.sdk` and `environment.python` as commented lines, because LIFECYCLE section 4 says that a new project is NEW and because Studio should not choose them for the developer.
- `open` computes the state from the manifest, `state.json`, the installed SDK and the journal. It writes nothing.

### 4.3 Writing files safely

| Topic | Proposal | Follow-up |
|---|---|---|
| Atomic write | Write a temporary file on the same file system, flush it to disk, then rename it over the target. A reader sees the old or the new content, never a partial file | — |
| Journal | `.studio/journal.json` is written before the first change and removed after the last one is verified. It holds the operation, the files, and the SHA-256 of each old and new content | FU-019 |
| Old and new content | Before anything is replaced, the new content is staged in `.studio/pending/` and the old content is copied to `.studio/previous/`. For a migration, the backup is the old copy. Both directories are emptied only after the result is verified | FU-019 |
| One writer | An operating-system file lock (`flock`) on `.studio/lock`. The system releases it if the process dies. Network file systems are not supported in the first release, and the documentation says so | FU-020 |
| Manifest writer | None. `create` writes fixed text. `edit` takes the full new manifest text from the developer and checks it before it replaces the file, so comments are kept exactly as written | FU-024 |

**Recovery** is a separate, explicit operation (FU-019). LIFECYCLE section 6 requires that the previous valid content stays recoverable until the operation is complete and verified. It does not require that the old content is still in place. Open only detects and reports; it changes nothing. After an interruption the project is in one of these conditions:

| Condition found | What recover does | Result |
|---|---|---|
| No file was replaced | Removes the journal and the staged copies | Complete old content |
| Every file has its verified new content | Finishes: removes the journal and the copies | Complete new content |
| Some files are old and some new, and every staged file is verified | Replaces the rest from the staged files | Complete new content |
| Some files are old and some new, and a staged file is missing or damaged | Refuses, and reports where the old copies are. It puts the old content back only if the developer confirms it, because that can discard an edit | Unchanged until the developer confirms |
| A file matches neither the old nor the new content | Refuses and reports it | Unchanged |

Until recovery is finished, every other write is refused with `STUDIO-LIFECYCLE-RECOVERY-NEEDED`.

**Interrupted create.** A project is recognised only by `studio.toml`, so a half-made project could not be found by open or list. Create therefore works beside the target:

1. It makes the directory `.studio-create-<target name>` next to the target, locks it, and writes a journal in it. If the directory already exists, create is refused: with `STUDIO-LIFECYCLE-LOCKED` if another process holds it, and otherwise with `STUDIO-LIFECYCLE-RECOVERY-NEEDED`.
2. It builds the project in a `project` subdirectory, so the staging directory has no `studio.toml` of its own and is never listed as a project.
3. It verifies every file, renames `project` to the target, and removes the staging directory.

An interrupted create is found in three places: opening the target, listing the workspace, and repeating the create. Each reports `STUDIO-LIFECYCLE-RECOVERY-NEEDED` with the path of the staging directory and changes nothing. The listing shows this as a diagnostic and not as a project, so VS-02 is unaffected. Recover then does one of three things:

| Condition found | What recover does |
|---|---|
| The staged project is complete and verified, and the target is absent or empty | Finishes the create |
| The target already holds the verified project, or the staging directory holds only files that Studio wrote and nobody changed, or it is empty or holds only an unfinished journal | Removes the staging directory; unless the target already holds the project, the create is abandoned |
| Anything else, for example a file that Studio did not write | Refuses, deletes nothing, and names the directory for the developer to look at |

`.studio/lock`, `.studio/pending/`, `.studio/previous/` and `.studio/backups/` are additions to the illustrative layout in PROJECT_CONTRACT section 3. The lock is disposable. The pending and previous copies are needed while an operation is in progress. A migration backup is kept until the developer removes it.

### 4.4 Manifest checks

- Read with the standard library's TOML parser, at most 1 MiB. In Python 3.12 and 3.13 the parser gives the line and column only inside its message, so Studio shows that message unchanged.
- The structure checks cover all 11 fields of PROJECT_CONTRACT section 6: presence, type, naming, paths, unknown keys, and the shape of `target_profile`.
- A JSON Schema file for format 1 is published in this repository (OD-05). The code does the checking. A test, with `jsonschema` as a test-only dependency, keeps the file and the code in agreement for the rules that a schema can express (PBD-06).
- Credentials are detected by fixed rules: a URL that contains a user name or password, a private-key header, and a key named like a secret that has a text value. The diagnostic names the place and never the value.

### 4.5 Using the SDK

Studio uses only public names of the SDK, listed with file and line in PART_B_READINESS section 3.

| Step | Proposal | Follow-up |
|---|---|---|
| Find the SDK | Import it when it is needed. If it is missing or fails to import, report `STUDIO-COMPAT-SDK-MISSING`, and never an empty list of contracts | FU-004 |
| Version and Python requirement | From the installed package's metadata, compared with `kritva_sdk.__version__`. If they disagree, the SDK is treated as unavailable | FU-004 |
| Supported contracts | `supported_contracts()` | FU-004 |
| Check a pinned contract | First look up the name in `supported_contracts()`, because the SDK raises a plain `ValueError` for an unknown name. Then call `require_supported()` with the manifest field path | FU-009 |
| Check a payload | `parse_sample`, `parse_stream` or `parse_frame_graph`, chosen by contract name. Every violation in the raised error becomes one diagnostic | FU-009 |
| Path in a diagnostic | `<file>#<SDK path>`, with the SDK path unchanged, for example `sample.json#timestamp.value` | FU-009 |
| Order | By path, then code, then message. Two violations with the same path and code are both kept | — |

**`expected` and `found` on an SDK violation.** Part B follows the accepted mapping rule in DIAGNOSTICS_AND_VALIDATION section 5: Studio "adds only `next_step`". Both fields are therefore null on every diagnostic with `source` `sdk`, for a pinned contract as well as a payload. Studio still helps the developer: `next_step` is Studio's own text, and for a pinned contract it names the pinned version and the versions that the SDK supports, both of which Studio holds itself.

The accepted documents do not fully agree here. Section 2 of the same document, and the accepted wording of STUDIO-FU-001, say that Studio fills the two fields when it has the values itself, and DS-10 of KOS-STUDIO-003 expects them for an unsupported pinned version. Filling them would change section 5, so it needs an explicit amendment by the Owner (PBD-14). Nothing in Part B depends on that amendment.

If a later SDK supports a contract that this Studio has no payload parser for, a pin still works, and payload validation is reported as unavailable.

### 4.6 Validation, state and compatibility

- The five stages run in the specified order. No stage can be skipped on request, because a partial run could be mistaken for a pass (FU-011).
- The compatibility report always lists the four axes. An axis that could not be checked is marked "not evaluated".
- Version ranges use the Python packaging specifier syntax. A pre-release SDK is accepted only when the project's range names a pre-release, and always with the pre-release warning (PBD-05). Checked against the PEP 440 rules: `>=0.1.0rc1,<0.2` admits `0.1.0rc1` and `0.1.0`, and does not admit `0.1.0.dev0` or `0.2.0rc1`; `>=0.1,<0.2` does not admit `0.1.0rc1`.
- The fingerprint is a SHA-256 over a canonical JSON form of the six inputs in LIFECYCLE section 3 (FU-018).
- Validation runs only when the developer asks. Open reports STALE and suggests validating (FU-021).

### 4.7 Migration

- The first release has only format 1, so no real migration step exists. Part B builds the mechanism: an ordered list of steps, dry run, backup, atomic replacement, the six refusals and the no-op.
- A backup goes to `.studio/backups/studio.toml.format-<N>.<first 12 characters of its SHA-256>` (FU-005). Studio never deletes it.
- The mechanism is tested with a format that exists only in the tests and is never shipped. Passing results are labelled as synthetic (PBD-11).

### 4.8 Environment

- Declaration is the `environment` table in the manifest. Inspection reads `.studio/env/` and reports PRESENT, MISSING, INCOMPLETE or MISMATCH, with the interpreter, the location, the declared and installed packages, and the limits of ENVIRONMENT section 5 (FU-014).
- The SDK that Studio validates with is in Studio's own environment. The project's environment is separate. Inspection warns when the two SDK versions differ (FU-015).
- An unpinned requirement is any line without an exact `==` version or a direct reference with a hash. It gives a warning (FU-016).
- A requirements file with a credential in a URL is reported, and create refuses it (FU-017).
- **Create and remove (PBD-09).** The proposal is the standard library's `venv`, filled by the `pip` of Studio's own environment, with a marker file so that Studio removes only what it created. ENVIRONMENT section 3 says that create installs "nothing that the declaration and the requirements file do not name". `pip` normally also installs the dependencies of the named packages, so the proposal switches that off (`--no-deps`). The developer then lists every package in the requirements file, and inspection reports one that is missing.

### 4.9 Diagnostics

- One immutable record with the nine fields of DIAGNOSTICS_AND_VALIDATION section 2, encoded as JSON with a `schema_version` (FU-007).
- The 22 codes in section 4 of that document are used as they stand. Building the specified behaviour needs ten more, because the catalogue has no code for these cases (PBD-07):

| Proposed code | Severity | Blocking | Raised when |
|---|---|---|---|
| `STUDIO-MANIFEST-INVALID-FIELD` | ERROR | Yes | A field has a wrong type or value, for example a version that is not SemVer |
| `STUDIO-SECRET-FOUND` | ERROR | Yes in the manifest; no in the requirements file, where it stops create | A credential is found |
| `STUDIO-TARGET-NOT-EMPTY` | ERROR | Yes | Create targets a directory that is not empty |
| `STUDIO-WRITE-FAILED` | ERROR | Yes | A write fails, for example on a full disk |
| `STUDIO-STATE-RESET` | WARNING | No | `state.json` is missing or damaged and the state was recomputed |
| `STUDIO-ENV-UNPINNED` | WARNING | No | A requirement has no exact version |
| `STUDIO-ENV-PYTHON-MISSING` | UNAVAILABLE | No | No interpreter satisfies `environment.python` |
| `STUDIO-ENV-SDK-DIFFERS` | WARNING | No | The project environment has another SDK version than Studio |
| `STUDIO-PAYLOAD-UNPARSEABLE` | ERROR | Yes | A payload file is not JSON |
| `STUDIO-PAYLOAD-NO-VALIDATOR` | UNAVAILABLE | Yes | The SDK supports the contract, and this Studio has no parser call for it |

`STUDIO-CAPABILITY-UNPINNED` needs to know which contracts belong to a capability, and the SDK does not say. PBD-12 covers this gap.

## 5. Implementation sequence

Each increment is its own pull request with its tests. Two gates are kept apart, because they block different work:

| Gate | Complete when | Blocks |
|---|---|---|
| G1 Approval | The Owner has approved Part B and kritva-program records it (PB-AC-01) | Every increment |
| G2 SDK artifact | The approved SDK wheel has been obtained and its hash verified (PB-AC-02) | B4 and everything after it, for technical reasons. B1 to B3 too, if the Owner keeps the OD-04 block on all of Part B, which is the recommendation (PBD-03) |

The "Depends on" column shows the technical dependencies.

| Increment | Builds | Depends on | Done when |
|---|---|---|---|
| B1 Foundation | Package, core and CLI skeleton, CI job, dependency review and lock file | G1 | PB-AC-03, 04, 21 |
| B2 Manifest and diagnostics | Record, codes, reading, structure checks, schema file, format and Studio axes | B1 | PB-AC-05, 06; VS-03, 05 |
| B3 Projects | Create, open, list, edit, archive, restore, recover, lock, journal, state | B2 | PB-AC-07, 09, 10, 26; VS-02, 04, 16, 20 |
| B4 SDK validation | SDK adapter, SDK and contract axes, payloads, fingerprint | B3, G2 | PB-AC-11 to 15; VS-01, 07 to 10, 15, 18 |
| B5 Migration | Migration mechanism, refusals, the archived and recovery cases that need it | B4 | PB-AC-08, 16, 17; VS-06, 11 to 13, 17 |
| B6 Environment inspection | Declaration checks, inspection, requirement warnings | B4 | PB-AC-18, 20; VS-14 |
| B7 Environment create and remove | Only if PBD-09 approves | B6 | PB-AC-19 |
| B8 Evidence | All 20 scenarios in one run on the evidence commit, documentation, follow-up updates, evidence file | B5, B6, and B7 if approved | PB-AC-22 to 24; VS-19 |

B5 and B6 can run in parallel. After B8 the Owner decides on acceptance (PB-AC-25).

## 6. How it is tested

- Unit tests per module, and one scenario test per VS identifier under `tests/scenarios/`, with the standard library's `unittest`, as this repository already uses.
- CI runs on Ubuntu with pinned Python 3.12 and 3.13 patch versions. From B4 on it installs the SDK from the approved wheel after checking its SHA-256. After that step the tests need no network.
- The scenario run writes a results file: scenario, result, Studio commit, Python version, SDK version and wheel SHA-256. A check fails if any of the 20 is missing or skipped.
- Results count only from a run on the exact commit. An unimplemented scenario is NOT_IMPLEMENTED and never PASS.

| ID | How it is tested | Real SDK wheel |
|---|---|---|
| VS-01 | Valid project that pins `sense` 0.1.0; validate; compare the manifest's hash before and after | Yes |
| VS-02 | Directory with other files; open and list; compare the directory tree | No |
| VS-03 | Broken TOML, wrong encoding, and a file over 1 MiB | No |
| VS-04 | Remove each required field in turn, and all of them together | No |
| VS-05 | `format_version` one above the current one | No |
| VS-06 | Older format that exists only in the tests | No (synthetic format) |
| VS-07 | Run in an environment without the SDK | No, by design |
| VS-08 | Range `>=0.2,<0.3` with the 0.1.0rc1 SDK | Yes |
| VS-09 | Pin `sense` 9.9.9, and a range in place of a version | Yes |
| VS-10 | Pin `motion` | Yes |
| VS-11 | Dry run, then a real migration, with the test-only format | No (synthetic format) |
| VS-12 | Newer, too old, malformed, archived, needing recovery, locked; compare the tree after each | No (synthetic format for "too old") |
| VS-13 | Kill the process at each write step of create, edit, archive, restore and migrate; open, and list for create; check that nothing changed; then recover and check for complete old or complete new content, or a refusal | No |
| VS-14 | Environments built by the test: none, one with an incomplete marker, one with a different package version | No |
| VS-15 | Change the manifest; then change the reported SDK version and contracts through a test double | Yes for the first pass; the change is simulated |
| VS-16 | Open and list with a hook that fails on any network socket; compare the tree | No in B3; repeated with the SDK in B8 |
| VS-17 | Archive; try validate, edit and migrate; restore from each earlier state | Yes |
| VS-18 | Invalid payloads for all three contracts; compare each diagnostic with the SDK's own violation | Yes |
| VS-19 | Check all diagnostics that the other scenarios produced, over two runs | Yes |
| VS-20 | A second process writes while the first holds the lock | No |

## 7. Risks

| Risk | Effect | Mitigation |
|---|---|---|
| No SDK artifact appears | G2 never completes and M2 (2027-02-15) slips | PBD-02 first; the remaining work is in kritva-sdk: a CI-built wheel attached to a pre-release |
| The SDK preview changes before 0.1.0 | Rework in the adapter | Exact pin; one adapter module; only public names; a new version needs a new review |
| Someone registers `kritva-sdk` on PyPI | A developer installs a stranger's package | Pin by URL and SHA-256; no plain dependency on the name (PBD-04) |
| The provisional CLI hardens into a promise | KOS-STUDIO-004 is constrained before it is designed | Label it provisional in help and documentation (PBD-08) |
| Synthetic tests are read as real migration evidence | An overclaim | Label the results; state that no real older format exists (PBD-11) |
| Installing requirements runs third-party code | A security exposure for the developer | Only on an explicit create; the limit is stated each time; create can be left out (PBD-09) |
| Changes to workflows, `Makefile` or `scripts/` touch shared material | KOS-STUDIO-001 credit is withheld until the status report is refreshed (D-165) | Group those changes in B1 and refresh the report after the merge |
| Review stays with one person | Approval is not independent (D-047) | State it in the evidence; no claim of independent review |

## 8. Follow-ups: proposed dispositions

FOLLOW_UPS.md rule 6 and D-188 ask for a disposition of each relevant open row: resolve, mitigate, retain or defer. These are proposals. **No row is closed, waived or changed in state by this document.** "Resolve" means that the row can be closed later, by a pull request with a reference, once the decision or the increment exists.

### 8.1 Rows that concern KOS-STUDIO-002

| Row (STUDIO-) | Subject | Proposed disposition | How |
|---|---|---|---|
| FU-001 | AC-008 limitation | **Retain** | The SDK still gives only path, code and message. Exact wording kept; PB-AC-14 |
| FU-003 | Version-range syntax | Resolve by Owner decision | PBD-05 |
| FU-004 | How the SDK version and contracts are read | Resolve in B4 | Section 4.5 |
| FU-005 | Backup location and naming | Resolve in B5 | Section 4.7 |
| FU-006 | Pre-release SDK once releases exist | Resolve by Owner decision | PBD-05 |
| FU-007 | Encoding of the diagnostic record | Resolve in B2 | JSON, section 4.9 |
| FU-008 | Code names (002 and 003) | Resolve the `STUDIO-` part by Owner decision; the row stays OPEN for `STUDIO-CAP-` | PBD-07 |
| FU-009 | SDK path combined with the file path | Resolve in B4 | Section 4.5 |
| FU-010 | Fixtures declared by a project | Defer by Owner decision | PBD-06: no field in format 1; a payload is named on request |
| FU-011 | Skipping a stage | Resolve in B4 | Not possible, section 4.6 |
| FU-012 | Scenario harness (VS and DS) | Resolve the VS part in B8; the row stays OPEN for DS | Section 6 |
| FU-013 | Environment manager | Resolve by Owner decision | PBD-09 |
| FU-014 | Environment location | Resolve in B6 | `.studio/env/`, section 4.8 |
| FU-015 | One SDK installation or two | Resolve in B6 | Two, section 4.8 |
| FU-016 | Detecting an unpinned requirement | Resolve in B6 | Section 4.8 |
| FU-017 | Detecting a credentialed source | Mitigate in B6 | Fixed rules find common forms, not every secret; sections 4.4 and 4.8 |
| FU-018 | Fingerprint algorithm | Resolve in B4 | Section 4.6 |
| FU-019 | Journal and recovery | Resolve in B3 | Section 4.3 |
| FU-020 | Single writer | Resolve in B3 | Section 4.3; network file systems excluded |
| FU-021 | Trigger for revalidation | Resolve in B4 | Explicit only, section 4.6; KOS-STUDIO-004 may add a documented trigger |
| FU-022 | Field names and schema | Resolve by Owner decision | PBD-06 |
| FU-023 | Workspace manifest | Resolve by Owner decision | PBD-06: none |
| FU-024 | Manifest writer and comments | Resolve in B3 | No writer needed, section 4.3 |
| FU-025 | Shape of `target_profile` | Resolve in B2 | Strings, numbers, booleans, or lists of those; anything else is an invalid field |
| FU-044 | TOML and `STUDIO-` codes as proposals | Resolve the 002 part by Owner decision; the row stays OPEN for 003 | PBD-06, PBD-07 |
| FU-046 | 003 uses the 002 contract | Mitigate | Any change to a 002 field or code in B2 to B5 is checked against docs/spec/studio-003 in the same pull request; the row stays OPEN for 003 Part B |
| FU-051 | No compatible released SDK | Resolve by Owner action | PBD-02; the row stays OPEN until the artifact exists |
| FU-054 | Release and distribution (OD-13) | Defer by Owner decision | Part B publishes nothing; revisit before the first Studio release |
| FU-057 | Register re-verification | Resolve in a separate pull request | Its SDK entries are already stale by the change trigger (PART_B_READINESS section 5); recommended before B4 |

### 8.2 Rows that belong to KOS-STUDIO-003 or to others

Not needed for this Part B. The proposal is to leave each row in its present state.

| Rows (STUDIO-) | Proposed disposition |
|---|---|
| FU-002 (accepted limitation of 003) | Retain, unchanged, for the 003 Part B proposal |
| FU-026 to FU-033, FU-035 to FU-043, FU-045 | Defer to the 003 Part B proposal |
| FU-034 (early-warning threshold) | Already DEFERRED; unchanged |
| FU-047 to FU-050 (upstream observations) | Unchanged; the Owner decides whether to raise them |
| FU-053, FU-056 (simulation) | Unchanged; Part B uses no simulation |
| FU-058 (repeated table in MATURITY_MODEL) | Unchanged; the table is only kept aligned here |
| FU-052, FU-055 | Already RESOLVED; unchanged |

## 9. Decisions required from the Owner

Each recommendation is advice, not a decision. The identifiers (PBD-nn) are local to this proposal.

| ID | Decision | Recommendation | If the answer is no |
|---|---|---|---|
| PBD-01 | Approve the scope in section 3 and the criteria PB-AC-01 to PB-AC-26. Also confirm the order of the gates: TASK.md calls passing tests a prerequisite for Part B approval, but tests cannot exist before the work is approved | Approve, and read passing tests as a condition for accepting Part B, not for starting it | Nothing starts |
| PBD-02 | Which SDK artifact satisfies "a compatible released SDK" (OD-04) | A GitHub pre-release on the existing tag `v0.1.0rc1` with the CI-built wheel, as D-204 already describes, and a wheel hash equal to the build record. The tag alone is not enough. This also confirms `0.1.0rc1` as the lower bound of the example range | Part B stays blocked by OD-04 |
| PBD-03 | When work may start | After both G1 and G2, which keeps OD-04 as decided. The alternative is a staged start: B1 to B3 begin after G1, and B4 onward waits for G2. That needs the Owner's explicit exception to the OD-04 block, recorded in kritva-program | The staged start |
| PBD-04 | How Studio names its SDK dependency | Pin the wheel by URL and SHA-256 in the lock file, and declare no plain dependency until the name `kritva-sdk` is secured on PyPI. Decide separately whether to reserve the name, and whether the pin belongs in the Community integration manifest (D-235) | A plain dependency exposes users to a look-alike package |
| PBD-05 | Version ranges and pre-releases (FU-003, FU-006) | Python packaging specifiers through the `packaging` library, after its STUDIO-NFR-06 review. A pre-release is accepted only when the range names one, always with a warning. When 0.1.0 exists, Studio's own pin moves to it by a reviewed change | A hand-written parser, which is more code and more risk |
| PBD-06 | Manifest format 1 (FU-010, FU-022, FU-023, FU-044) | Confirm the 11 field names and TOML as specified, publish a JSON Schema in this repository, no workspace manifest, no fixture field | B2 waits for the changed format |
| PBD-07 | Diagnostic codes (FU-008, FU-044) | Confirm the 22 specified codes and add the ten in section 4.9 | Those cases cannot be reported clearly |
| PBD-08 | A CLI in Part B although KOS-STUDIO-004 owns the CLI | Allow the provisional commands in section 4.1, with no compatibility promise | Part B delivers a Python library only, and TASK.md's "through the CLI" is not met |
| PBD-09 | Environment create and remove (FU-013) | Include them as the separate increment B7, with `venv` and `pip` and without automatic dependencies. STUDIO-FR-11 names create | Declaration and inspection only; STUDIO-FR-11 stays partly delivered and is recorded so |
| PBD-10 | Edit, archive, restore and recover | Include the smallest form, because VS-12, VS-13 and VS-17 cannot run without them | Those scenarios cannot pass as written |
| PBD-11 | Evidence that uses test-only parts | Accept a test-only format for VS-06, VS-11 and part of VS-12, and a simulated SDK change for part of VS-15, each labelled synthetic | These scenarios stay NOT_RUN until a second format and a second SDK version exist |
| PBD-12 | When a required capability counts as pinned | Until KOS-STUDIO-003 supplies the mapping, compare the capability name with the pinned contract names. A project that needs `sense` and pins only `stream` then gets a warning that does not block | Leave the check out until 003, and a specified diagnostic is missing until then |
| PBD-13 | Studio's intended users. The Owner deferred this to the Part B decision ([status/README.md](../../../status/README.md)) | First, a developer who writes robot applications in Python on Ubuntu and works in a terminal. Second, a maintainer or CI job that validates projects | Users stay undecided, and no scenario is tied to one |
| PBD-14 | Whether to amend the accepted specification so that Studio fills `expected` and `found` for a pinned contract (section 4.5). **This is an amendment to Part A, not a confirmation, and it is not applied here** | Not for Part B: keep the accepted rule. Decide it before KOS-STUDIO-003 Part B, because DS-10 expects the values. Text for that decision, for DIAGNOSTICS_AND_VALIDATION section 5: "For a pinned contract in the manifest, Studio also fills `expected` with the versions from `supported_contracts()` and `found` with the pinned version, both from values it holds. It never takes either from an SDK message, and both stay null for a payload violation." The Owner would approve it with a matching kritva-program record. The AC-008 limitation would stay for every violation where Studio holds no value | The amendment is made in its own pull request before B4, and PB-AC-14 follows the amended text |

## 10. What approval would and would not do

- **It would** authorise the increments in section 5, in dependency order, subject to the gates G1 and G2 and to PBD-03. It needs a reviewed kritva-program record. TASK.md, TASKS.md, AGENTS.md ("Planning only") and MILESTONE.md would then be updated in their own pull request.
- **It would not** accept Part B, close a follow-up, approve KOS-STUDIO-003 Part B or KOS-STUDIO-004, publish anything, or add weight or credit.
- A later change of scope or criteria goes back to the Owner with a matching kritva-program change.
