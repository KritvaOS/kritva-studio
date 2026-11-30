# KOS-STUDIO-002 Part A: acceptance-criteria review

**Status:** SELF-ASSESSMENT, prepared for the owner's decision. It is not independent review and it is not the acceptance decision. The owner's verdict on Part A is recorded in kritva-program (a decision that cites this file), not here, so that this file does not claim an acceptance that has not been given.

## Roles

| Role | Part played |
|---|---|
| Claude (AI assistant) | Authored the specification and prepared this self-assessment |
| ChatGPT (external AI reviewer, advisory only) | Challenged the design plan of the specification before it was written, and the acceptance process before this review. It did not verify the written documents line by line, and its input is neither independent verification nor acceptance |
| Owner (Dinesh, interim reviewer role under D-047, not independent) | Decides whether Part A is accepted |

## What was reviewed

| Item | Value |
|---|---|
| Specification | `docs/spec/studio-002/` (six documents), kritva-studio main at `5e82db4` (merge of pull requests 10 and 11, with 12 and 13 for the neighbouring specification) |
| Amendments made after that commit, in the pull request that adds this file | Part B gating sentence in `docs/spec/studio-002/README.md` (found during this review, see AC-011); the status line of that README now states that acceptance is recorded in kritva-program |
| Criteria | [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md), AC-001 to AC-014 |
| Method | Each criterion was checked by reading the named sections for the required content and checking cross-references and section numbers. No code or test was run; none exists |
| Evidence commit | The commit that merges the pull request that adds this file. It contains the specification as amended, and this review. The program record cites it |

Verdicts: MET; MET WITH NOTE (the criterion is satisfied, a stated limitation remains, and the owner is asked to accept it explicitly); NOT MET (cannot be accepted until fixed); OWNER ACTION and PROGRAM ACTION (not verifiable by this review).

## Criteria

| ID | Verdict | Where it is met | Note |
|---|---|---|---|
| AC-001 | MET | PROJECT_CONTRACT sections 3 to 7 (layout, file ownership, naming, manifest, encoding); LIFECYCLE section 5 (create, open and list) | A project is recognised only by `studio.toml`; listing reads each child's manifest and changes nothing |
| AC-002 | MET | LIFECYCLE sections 2, 4, 6 and 7 (states, transitions, atomicity and recovery guarantees, failure table) | Recovery is a requirement; the journal format and recovery algorithm are left to Part B by design |
| AC-003 | MET | PROJECT_CONTRACT sections 6 to 8; COMPATIBILITY_AND_MIGRATION sections 5, 5.1 and 6; LIFECYCLE section 9 | The first release has only format 1, so no migration step exists yet; the rules are stated for when one does |
| AC-004 | MET | PROJECT_CONTRACT section 6 (exact `contract_requirements`); COMPATIBILITY_AND_MIGRATION section 3.4; DIAGNOSTICS_AND_VALIDATION sections 4 and 5 | The unsupported-version code is the SDK's, passed through unchanged; no upstream contract is redefined (README boundaries) |
| AC-005 | MET | COMPATIBILITY_AND_MIGRATION sections 3 and 4 (four axes, outcomes, deterministic report) | |
| AC-006 | MET | ENVIRONMENT sections 1 to 6 | No manager is mandated; Studio is stated not to be a package manager |
| AC-007 | MET | PROJECT_CONTRACT section 6 (`target_profile`, shape only) and section 10 | |
| AC-008 | MET WITH NOTE | DIAGNOSTICS_AND_VALIDATION sections 2, 5 and 6 | The criterion asks that each diagnostic state the expected and found values. The record has both fields, but allows null where they do not apply, and Studio does not parse an upstream SDK message to fill them. The criterion is still satisfied because the failing field, severity and next step are always present and Studio fills expected and found whenever it holds the values. The remaining limitation is that an SDK-originated violation may carry no expected or found value. **Owner is asked to accept this limitation** |
| AC-009 | MET | README decisions applied (OD-03, OD-04, OD-05, OD-14, OD-15, OD-16); consistent with ARCHITECTURE.md (Ubuntu Linux, the SDK as the only boundary, plain versioned files, project manager component) | The encoding is a proposal (TOML, PROJECT_CONTRACT section 7); a different one needs a new format version and an owner decision. Accepting Part A endorses TOML as the proposed encoding |
| AC-010 | MET | README traceability: STUDIO-FR-01, 02, 03, 04, 07, 11, 12 and STUDIO-NFR-08, 09, 10, 11, each mapped to a section | |
| AC-011 | MET (after a fix) | README status paragraph | **Gap found in this review and fixed in this pull request:** the README said Part B was not approved and not started, but not that it needs its own owner approval, a compatible released SDK and tests on its evidence commit. The sentence was added. Every document carries the PROPOSED status and no readiness claim |
| AC-012 | OWNER ACTION | Recorded by kritva-program D-176 (2026-11-29) | This review does not verify it. It is separate from acceptance and from any Part B approval |
| AC-013 | MET | DIAGNOSTICS_AND_VALIDATION section 8, VS-01 to VS-20 | The eight required scenarios map to: valid project VS-01; missing or malformed manifest VS-02 to VS-04; unsupported manifest version VS-05; SDK and contract incompatibility VS-07 to VS-10; migration success and refusal VS-11 and VS-12; interrupted operation and recovery VS-13; unavailable or invalid environment VS-14; diagnostic completeness VS-19. No harness is required |
| AC-014 | PROGRAM ACTION | A kritva-program record mirroring the acceptance | Pending until that record is merged |

Result of the self-assessment: no criterion is NOT MET. One criterion is MET WITH NOTE and awaits explicit owner acceptance of its limitation; two are owner or program actions.

## Limitations and Part B open items

These are deferred by design and do not block Part A. Each document ends with its own list of open items for Part B.

1. No implementation, schema file, harness or test exists, and none is claimed.
2. The journal format, the recovery algorithm, the environment manager and location, the diagnostic encoding and code names, and how the validating SDK relates to the project environment are Part B decisions.
3. The manifest encoding (TOML) and the `STUDIO-` diagnostic codes are proposals that acceptance would endorse as the specification's direction, not as an approved schema.
4. Part B needs its own owner approval, a compatible released SDK (none exists) and tests on its evidence commit.

## Open planning dependencies (not acceptance limitations)

OD-06 (status source), OD-09 (simulation timing), OD-13 (release and distribution), the KOS-STUDIO-004 allocation after the program's M4 re-plan, and the SDK release. None of them is required by an acceptance criterion of Part A.

## Owner verdict

Recorded in kritva-program, not in this file. Acceptance does not mark the task COMPLETE (Part B has not started), does not authorise Part B, and adds no baseline, weight or credit.
