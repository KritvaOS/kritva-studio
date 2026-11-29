# Project Lifecycle

**Status:** PROPOSED, Part A specification of KOS-STUDIO-002 (see [README.md](README.md)). Documents only. It states requirements on a future implementation; it does not choose a journal format or a recovery algorithm, which are Part B design decisions.

## 1. Purpose

Define the states a project can be in, the operations that change them, and the guarantees that keep a project recoverable when an operation fails or is interrupted (STUDIO-FR-03). Terms are defined in [PROJECT_CONTRACT.md](PROJECT_CONTRACT.md).

## 2. States

| State | Meaning |
|---|---|
| NEW | The project was created and its manifest does not yet contain every required field. |
| CONFIGURED | The manifest contains every required field and parses, and the project has no successful validation for its current configuration. It also covers a project whose latest validation failed; the diagnostics are retained. |
| VALIDATED | The latest validation passed, and it was made for the current configuration and validation context (section 3). |
| STALE | The project once passed validation, and the configuration or validation context has changed since. Its previous result no longer applies. |
| ARCHIVED | The developer intentionally archived the project. It is not deleted. |

The state is derived, not authored. Studio SHOULD compute it on open from the manifest, the recorded last successful validation and the archive flag, so that a lost or damaged state file cannot put a project in a false state. ARCHIVED is the only state that is recorded as such.

## 3. Validation fingerprint

A successful validation is recorded with a fingerprint of everything it depended on. VALIDATED holds only while the current fingerprint equals the recorded one. The fingerprint MUST cover at least:

| Input | Why |
|---|---|
| The manifest content, in a canonical form that ignores comments and formatting | A configuration change invalidates the result |
| The format version | A migration changes how the manifest is read |
| The Studio version | Validation behaviour is Studio's |
| The installed SDK version | The SDK's typed models do the validating |
| The contract versions the SDK reports as supported | A different SDK release can accept or reject a pinned contract |
| The content of the requirements file named in the manifest, if any | The declared environment changed |

If any input changes, the project is STALE the next time its state is computed. Studio MUST NOT report VALIDATED for a project whose fingerprint differs. The fingerprint algorithm is a Part B design decision; the specification requires only that it is deterministic and covers the inputs above.

## 4. Transitions

| Event | From | To | Condition |
|---|---|---|---|
| Create | none | NEW | The target directory is empty or absent; a skeleton manifest is written by the explicit create operation |
| Edit (explicit) | NEW | NEW or CONFIGURED | CONFIGURED when every required field is present and the manifest parses |
| Edit (explicit) | CONFIGURED | CONFIGURED or NEW | NEW only if a required field was removed |
| Edit (explicit) | VALIDATED | STALE | The configuration changed |
| Validate, passed | CONFIGURED, STALE | VALIDATED | Validation passed; the fingerprint is recorded |
| Validate, passed | VALIDATED | VALIDATED | The fingerprint is re-recorded |
| Validate, failed | CONFIGURED | CONFIGURED | Diagnostics are retained |
| Validate, failed | VALIDATED, STALE | STALE | The previous passing result no longer applies; diagnostics are retained |
| Context change | VALIDATED | STALE | The Studio version, SDK version, supported contracts or requirements file changed |
| Migrate | any except ARCHIVED | CONFIGURED or STALE | A format migration changes the manifest; it is never silent (COMPATIBILITY_AND_MIGRATION, PR2) |
| Archive | any | ARCHIVED | Explicit request; nothing is deleted |
| Restore | ARCHIVED | VALIDATED, STALE or CONFIGURED | Explicit request; the state is recomputed from the current inputs and the recorded validation |

A failed validation never moves a project back to NEW and never discards the manifest. Revalidation is explicit, or follows a trigger documented by the CLI task (KOS-STUDIO-004); Studio MUST NOT revalidate silently in a way that changes a recorded result without the developer asking.

An archived project is not guaranteed to be immutable: archiving is a declaration of intent that Studio records and honours, and it does not stop the developer or other tools from changing files. Studio MUST refuse to validate, migrate or edit an ARCHIVED project until it is restored.

## 5. Operations

| Operation | Effect on the project files | Reads | Writes the manifest |
|---|---|---|---|
| Create | Creates a directory, a skeleton `studio.toml` and `.studio/` | The target path | Yes, once, at creation |
| Open | None | Manifest, `.studio/` | No |
| List | None | Each workspace child's manifest | No |
| Validate | Replaces the validation record and diagnostics under `.studio/` | Manifest, requirements file, the SDK | No |
| Edit | Updates the manifest on an explicit request | Manifest | Yes |
| Migrate | Replaces the manifest after a backup | Manifest | Yes |
| Archive, Restore | Sets or clears the archive flag under `.studio/` | `.studio/` | No |

Opening or listing a project MUST NOT migrate it, validate it or change any file (STUDIO-NFR-09). The CLI that exposes these operations is specified by KOS-STUDIO-004.

## 6. Atomicity and recovery guarantees

These are requirements on the behaviour of any implementation. They do not prescribe a journal, a lock file format or a recovery algorithm.

1. **Atomic replacement.** A file that Studio replaces MUST be replaced atomically where the filesystem supports it, so that a reader sees either the old or the new content and never a partial file. Where it cannot, Studio MUST say so before the operation and MAY refuse.
2. **Previous state preserved.** Until an operation has completed and its result has been verified, the previous valid content MUST remain recoverable.
3. **Interrupted multi-file operations are detected.** If an operation changes more than one file, an interrupted run (a crash, a kill, a full disk) MUST be detectable the next time the project is opened, and the project MUST be reported as needing recovery, not as healthy.
4. **Safe refusal.** If automatic recovery cannot complete, Studio MUST refuse to proceed with a write operation and MUST report what was found and what the developer can do next. It MUST NOT guess.
5. **No automatic destructive rollback.** Recovery MUST NOT delete developer-owned content. A rollback that would discard anything the developer wrote requires explicit confirmation.
6. **Single writer.** Studio MUST NOT allow two write operations on the same project at once; the second MUST be refused with a clear diagnostic. How exclusion is achieved is a Part B decision.
7. **No partial success report.** An operation reports success only when every file it was meant to change has its final content.

## 7. Failure handling

| Failure | Required outcome |
|---|---|
| The manifest cannot be parsed | The project is reported as invalid with a diagnostic naming the location; no file is changed |
| The manifest has a newer format version than Studio knows | Refused with a diagnostic; no file is changed |
| A required field is missing | NEW, with a diagnostic per missing field |
| Validation raises an SDK error | The diagnostics keep the upstream codes unchanged; the state follows section 4; no file other than the validation record is changed |
| The SDK is missing or not compatible | The compatibility outcome is UNAVAILABLE or INCOMPATIBLE (COMPATIBILITY_AND_MIGRATION, PR2); validation does not run; the manifest is unchanged |
| An operation is interrupted | Detected on next open (section 6, rule 3); the previous valid content remains; recovery follows rules 4 and 5 |
| A write fails (permission, full disk) | The previous content remains; the operation reports failure |
| A state file is missing or damaged | The state is recomputed (section 2); a disposable file is regenerated; a file needed for recovery that is damaged triggers the safe refusal of rule 4 |

## 8. Studio state files

| File | Class | Purpose | If lost |
|---|---|---|---|
| `state.json` | Needed | The archive flag and the last successful validation record with its fingerprint | The project is treated as not archived and not validated; it becomes CONFIGURED or STALE and the developer is told |
| `validation.json` | Disposable | The latest diagnostics | Regenerated by the next validation |
| `journal.json` | Needed while an operation is in progress, if Part B uses a journal | Records an in-progress multi-file operation so interruption can be detected | Interruption can no longer be detected; the project is reported as needing a check |

The class of a file is part of this specification; the formats are not. A "needed" file MUST NOT be deleted by Studio while it is needed. No file under `.studio/` may hold a credential (STUDIO-NFR-04).

## 9. What opening a project does not do

Opening a project does not migrate it, validate it, install anything, create an environment, contact a network service, or write any file. It reads, computes the state and reports it, together with any pending-recovery finding (STUDIO-NFR-09, STUDIO-NFR-01).

## 10. Open items for Part B

The fingerprint algorithm; the journal format and recovery algorithm; how single-writer exclusion is achieved; and the exact trigger for revalidation. None is decided here.
