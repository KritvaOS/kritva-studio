# KOS-STUDIO-002 Part B: dependency and readiness assessment

**Status:** EVIDENCE RECORD for the Owner's review of [PART_B_PROPOSAL.md](PART_B_PROPOSAL.md). Prepared by Claude (AI assistant, advisory only); not independent review. Part B is not approved and not started, and this file does not change that. Facts were observed on 2026-12-31 at the revisions named. "Read" means the source was read at that revision; no SDK code was built, installed or run for this assessment.

## 1. Result

**Part B is not ready to start.** Two of its prerequisites are open: the Owner's approval, and a compatible released SDK (OD-04). The SDK's code at the preview tag has the interface that Part B needs. What is missing is a verified installable artifact.

| Prerequisite | Source | State on 2026-12-31 |
|---|---|---|
| KOS-STUDIO-001 approved | [TASK.md](TASK.md), dependencies | Met (D-171; accepted in D-219) |
| Part A accepted | kritva-program D-188 | Met, with the AC-008 limitation (STUDIO-FU-001) |
| Compatible released SDK | OD-04 ([OPEN_DECISIONS.md](../../OPEN_DECISIONS.md)); D-176 clause 2; D-188 clause 3 | **Not met.** A preview tag exists; no GitHub Release was found, and no installable package has been verified (section 2) |
| Open follow-ups each have a proposed disposition | [FOLLOW_UPS.md](../../FOLLOW_UPS.md) rule 6; D-188 clause 6 | Proposed in PART_B_PROPOSAL section 8; the Owner decides whether they are sufficient |
| Owner approval of Part B | TASK.md, approval boundary | **Not given** |
| Matching kritva-program record | [CONTRIBUTING.md](../../../CONTRIBUTING.md) item 5 | Not made; needed when the Owner approves |
| Tests that run on the evidence commit | D-176 clause 2 | Not possible before implementation; see PBD-01 in the proposal |

## 2. The SDK: three separate facts

A tag, a GitHub Release and a published package are different things, and one does not imply another. "Not found" below means that a channel was checked and held nothing. "Not checked" means that nothing is known from this assessment. Neither is a claim that no package exists anywhere.

| Fact | State | Evidence |
|---|---|---|
| Preview tag | **Exists** | `v0.1.0rc1`, annotated and unsigned, tag object `f31383d568e56f82be6ed52a9819c17885ce501d`, created 2026-12-24, pointing to commit `347dd5fd9705593fe6896b36f8ad0cf483fddc10` (tree `c851f55cd35532f10a100115a6807b59d60beff2`, the merge of kritva-sdk #49). The commit is an ancestor of kritva-sdk `main`. Its message says "a preview, not a stable release" and "this tag closes no task". Authorised as a one-off exception by kritva-program D-241 |
| GitHub Release | **Not found** | The GitHub releases endpoint of `KritvaOS/kritva-sdk` returned an empty list, and the lookup of a release for the tag `v0.1.0rc1` returned 404 |
| Published installable package | **None verified** | Each channel is listed below |

| Package channel | Checked on 2026-12-31 | Result |
|---|---|---|
| PyPI | Yes | Not found: `https://pypi.org/pypi/kritva-sdk/json` and `https://pypi.org/simple/kritva-sdk/` returned 404 |
| GitHub Release assets | Yes | Not found: there is no release that could hold one |
| GitHub Actions artifacts of kritva-sdk | Yes | Not found: the count is 0, and no workflow at the tagged commit uploads one |
| TestPyPI | **No**: the host could not be reached | Unknown |
| GitHub Packages | **No**: the endpoint was not available to the session | Unknown |
| Any other index or file location | **No** | Unknown |

The SDK's own build record of 2026-12-24 says "Nothing is published to PyPI or any other index". That is the SDK repository's statement on that date, and it was not verified for the unchecked channels. The Owner can settle it under PBD-02.

Supporting facts:

| Item | Finding | Evidence |
|---|---|---|
| Recorded build hashes | They exist, but they are a record and not an artifact | kritva-sdk `main` at `4163393008bfa62fab04697e4bdee37ab24f487b`, `release/BUILD_RECORD_0.1.0rc1.md`: wheel SHA-256 `b78e50d52c4752ee1b34b34514f81eeafeb8d8d65c89bf16bf9d4fb8a87287db`, source distribution `bbdf3fd010edee49adfe862d7d278dfd1674d0831ca0af8dc58e3eb30eca6e67`. It says "Nothing is published to PyPI or any other index, and no artifact is attached to a release". The hashes were not reproduced for this assessment |
| Checks on the tagged commit | 11 check runs, all `success`, including `package-build` on Python 3.12.16 and 3.13.18 | GitHub check runs of `347dd5f`, completed 2026-12-23 |
| Approved channel for the preview | Already decided: "a tagged kritva-sdk release carrying CI-built wheel artifacts"; an upload to a public index "needs its own record" | kritva-program D-204 (2) |
| Precondition in D-204 for the tag | KOS-SDK-005 formally accepted | kritva-program approval A907 (PASS) in `v2/tracking/approvals.json` |
| SDK `main` after the tag | Three files differ (`CHANGELOG.md`, the build record, `status/status.json`). The package source is unchanged | `git diff v0.1.0rc1 4163393` in kritva-sdk |

So the tag alone does not complete the channel that D-204 describes. The remaining step is a GitHub pre-release on the existing tag, carrying a CI-built wheel. No kritva-sdk workflow builds and attaches that wheel today, so a small kritva-sdk change is needed first. This is kritva-sdk work and an Owner action; Studio cannot do it.

### Security note on the package name

`kritva-sdk` is not registered on PyPI, so anyone could register it. If Studio declared a plain dependency such as `kritva-sdk>=0.1.0rc1,<0.2` today, an installer would look on PyPI and could one day fetch a stranger's package. The proposal therefore pins the wheel by URL and SHA-256 (PBD-04). kritva-sdk ADR-001 also records that the name is not reserved.

## 3. The SDK interface that Part B needs

Read at tag `v0.1.0rc1` (commit `347dd5fd9705593fe6896b36f8ad0cf483fddc10`), paths in `KritvaOS/kritva-sdk`.

| Part B need | What the SDK provides | Evidence | Effect on Studio |
|---|---|---|---|
| SDK version | `kritva_sdk.__version__` is `0.1.0rc1` | `src/kritva_sdk/_version.py:8` | Available |
| Python requirement | `requires-python = ">=3.12"`, no runtime dependency | `pyproject.toml:13`, `pyproject.toml:16` | At run time it is read from the installed package's metadata, so Studio needs an installed wheel and not a source path |
| Supported contracts | `supported_contracts()` returns `sense`, `stream` and `frame_graph`, each `("0.1.0",)` | `src/kritva_sdk/compat.py:12-17` | The only authority for axis 4 |
| Check of a pinned version | `require_supported(contract, version, path)` returns the caller's path in the violation; codes `UNSUPPORTED_CONTRACT_VERSION` and `MALFORMED_FIELD` | `src/kritva_sdk/compat.py:20-34` | Studio passes the manifest field path, so no path rewriting is needed |
| Unknown contract name | Raises `ValueError`, not a contract violation | `src/kritva_sdk/compat.py:27-28` | Studio must check the name first and report `STUDIO-COMPAT-CONTRACT-UNKNOWN` |
| Violation content | `path`, `code`, `message` only | `src/kritva_sdk/errors.py:41-54` | Confirms the accepted AC-008 limitation: there is no expected or found value to read |
| Payload validation | `parse_sample`, `parse_stream`, `parse_frame_graph` raise `ContractError` subclasses that carry `.violations` | `src/kritva_sdk/sense.py:295`, `src/kritva_sdk/stream.py:520`, `src/kritva_sdk/frame_graph.py:428`, `src/kritva_sdk/errors.py:57-68` | One uniform public mapping for all three contracts |
| Path of a bad sample inside a stream | `parse_stream` reports it as `records[i].sample...`; `check_stream` gives a position and a path that is relative to the sample | `src/kritva_sdk/stream.py:503-508` | Studio uses `parse_stream`, so the record number is not lost |
| Unsupported version inside a payload | Three codes: `UNSUPPORTED_CONTRACT_VERSION`, `STREAM_UNSUPPORTED_VERSION`, `FG_UNSUPPORTED_VERSION`; reported alone, before other violations | `src/kritva_sdk/sense.py:302-305`, `src/kritva_sdk/stream.py:511-517`, `src/kritva_sdk/frame_graph.py:434-437` | Passed through unchanged; VS-18 covers all three |
| Two violations with the same code and path | Possible, for example two frame cycles, or an unknown `error_code` on a `VALID` sample | `src/kritva_sdk/frame_graph.py:228`, `src/kritva_sdk/sense.py:196-200` | Studio must never merge or drop diagnostics by (source, code, path) |

The SDK describes these APIs as "in a preview, pre-1.0 form" and "not stable" (`API.md:3` at the same commit). Studio uses only the public names above.

## 4. Other dependencies

| Dependency | Needed for | State |
|---|---|---|
| `packaging` (PyPI) | Evaluating version ranges; the standard library has no PEP 440 range parser | Not adopted. PyPI showed 26.4, `Apache-2.0 OR BSD-2-Clause`, no dependency of its own, on 2026-12-31. Needs the STUDIO-NFR-06 review and PBD-05 |
| `jsonschema` (PyPI) | Tests only: keeping the published schema file and the code in agreement | Not adopted. Needs the STUDIO-NFR-06 review; never a run-time dependency |
| TOML reading | The manifest | Python 3.12 standard library (`tomllib`), read only |
| TOML writing | Nothing in this proposal (PART_B_PROPOSAL section 4.3) | No library needed |
| `venv` and `pip` | Environment create, if approved | Standard library, and the `pip` of Studio's own environment (PBD-09) |
| Pinned CI Python and runner | Tests | kritva-program D-235 decision 6 asks for exact versions. kritva-sdk uses `ubuntu-26.04` with Python 3.12.16 and 3.13.18; Part B proposes the same |

## 5. Documentation inconsistencies

### Corrected in this pull request

| Location | Was | Now |
|---|---|---|
| `docs/spec/studio-002/COMPATIBILITY_AND_MIGRATION.md` section 3.3 | The SDK has no release or tag | A preview tag exists; no GitHub Release was found and no installable package has been verified. The OD-04 block is unchanged, and the change is labelled as an amendment |
| `docs/spec/studio-003/MATURITY_MODEL.md` section 9 (illustrative table) | No tag or release | A preview tag but no release |
| `ARCHITECTURE.md`, options table and "Dependencies and constraints" | No release or tag | A preview tag but no release, and no verified package |
| `planning/FOLLOW_UPS.md`, STUDIO-FU-051 | No tag or release | A preview tag but no release, and no verified package. The row stays OPEN |

`ARCHITECTURE.md` is inside the credited scope of KOS-STUDIO-001 (kritva-program `v2/planning/task_scopes.json`). Under D-165 its credit is withheld after the merge until `status/status.json` is refreshed at the new `main` head. That edit is kept in commits of its own, so the Owner can leave it out.

### Found and left unchanged

| Location | Why it is left |
|---|---|
| [CONTRACT_DEPENDENCY_REGISTER.md](../../dependencies/CONTRACT_DEPENDENCY_REGISTER.md) section 1 (SDK `0.1.0.dev0`, no tag) | A dated snapshot of 2026-11-29 and part of the accepted KOS-STUDIO-003 evidence. The SDK's version change is a re-verification trigger (DEPENDENCY_REGISTER_RULE section 6, trigger 2), so its SDK entries are stale now, before the 2027-02-27 age limit. The re-verification is a separate pull request (STUDIO-FU-057) |
| [PART_A_REVIEW.md](PART_A_REVIEW.md) limitation 4 and [the KOS-STUDIO-003 review](../KOS-STUDIO-003/PART_A_REVIEW.md) limitation 7 ("none exists") | Acceptance evidence, and still true of a release |
| kritva-program D-174 and D-188 (no tag or release) | Dated Owner decisions in another repository |
| PROJECT_CONTRACT section 10, amendment of 2026-12-23 ("final only once the owner confirms the SDK pre-release tag name") | A dated amendment to an accepted document. The tag now exists with the proposed name; PBD-02 asks the Owner to confirm the lower bound |
| "No SDK release" in TASK.md, MILESTONE.md, IMPLEMENTATION_PLAN.md, OPEN_DECISIONS.md OD-04, DISCOVERY_MODEL section 9 and register section 4 item 4 | Still true: a tag is not a release |

## 6. Schedule

`V2-M2-STUDIO-001` has the planning date 2027-02-15 and is recorded as at risk ([MILESTONE.md](../../MILESTONE.md)). Nothing here improves that forecast. Until the SDK artifact exists there is no date on which SDK-dependent work can start.
