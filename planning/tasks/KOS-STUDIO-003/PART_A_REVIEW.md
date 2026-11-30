# KOS-STUDIO-003 Part A: acceptance-criteria review

**Status:** SELF-ASSESSMENT, prepared for the owner's decision. It is not independent review and it is not the acceptance decision. The owner's verdict on Part A is recorded in kritva-program (a decision that cites this file), not here, so that this file does not claim an acceptance that has not been given.

## Roles

| Role | Part played |
|---|---|
| Claude (AI assistant) | Authored the specification and the register refresh, and prepared this self-assessment |
| ChatGPT (external AI reviewer, advisory only) | Challenged the design plan of the specification before it was written, and the acceptance process before this review. It did not verify the written documents or the register line by line, and its input is neither independent verification nor acceptance |
| Owner (Dinesh, interim reviewer role under D-047, not independent) | Decides whether Part A is accepted |

## What was reviewed

| Item | Value |
|---|---|
| Specification | `docs/spec/studio-003/` (six documents) and the register snapshot `planning/dependencies/CONTRACT_DEPENDENCY_REGISTER.md` dated 2026-11-29, kritva-studio main at `5e82db4` (merge of pull requests 12 and 13) |
| Amendments made after that commit, in the pull request that adds this file | (1) The maximum age of 90 days for register evidence, approved by the owner on 2026-11-30, replaces the proposal; the "due for review" state is removed and the counting rule is stated (DEPENDENCY_REGISTER_RULE section 6, DISCOVERY_MODEL section 4.5, MATURITY_MODEL section 8). (2) The Core entry of the register is now verified: Core declares no contract status in the Kritva terms. (3) The Part B gating sentence in the README (see AC-012). (4) The README status line now says acceptance is recorded in kritva-program |
| Criteria | [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md), AC-001 to AC-015 |
| Method | Each criterion was checked by reading the named sections for the required content and checking cross-references. The register was built by reading each upstream repository at the exact revisions it names. No code or test was run; none exists |
| Evidence commit | The commit that merges the pull request that adds this file. It contains the specification as amended, the register and this review. The program record cites it |

Verdicts: MET; MET WITH NOTE (the criterion is satisfied, a stated limitation remains, and the owner is asked to accept it explicitly); NOT MET (cannot be accepted until fixed); OWNER ACTION and PROGRAM ACTION (not verifiable by this review).

## Criteria

| ID | Verdict | Where it is met | Note |
|---|---|---|---|
| AC-001 | MET | DISCOVERY_MODEL sections 4 and 5; the register | Capabilities are reached only through the SDK and traced to the contracts they consume; no schema is vendored |
| AC-002 | MET WITH NOTE | DEPENDENCY_REGISTER_RULE sections 3 and 4; the register sections 1 and 2 | Every entry names the owner repository, version, status term and its evidence (exact commit or tag, type, location, date, observer). Three entries cannot carry every field because the thing does not exist: Skill has no contract version or schema, Simulation has no owner repository or contract, and Core declares no status term in the Kritva terms. Each is recorded as such and none is guessed. The criterion is still satisfied because the register states what the owners record. **Owner is asked to accept this limitation** |
| AC-003 | MET | MATURITY_MODEL sections 2, 3 and 7 | Five layers; no aggregate and no derived usable flag |
| AC-004 | MET | DISCOVERY_MODEL sections 6 and 7 | The listing carries the owner repository, version, status and project compatibility |
| AC-005 | MET | CONTRACT_STATES_AND_BEHAVIOUR sections 3.3 to 3.5; DISCOVERY_MODEL section 6; the register | Draft, proposed and not-available contracts are listed unpinned with their status and are never offered as a choice |
| AC-006 | MET | MATURITY_MODEL sections 4 and 8 | The existing terms are reused and none is added, so no owner decision on vocabulary is needed |
| AC-007 | MET | CONTRACT_STATES_AND_BEHAVIOUR sections 3.2 (missing), 3.3 (draft), 3.5 (not available), 3.6 (incompatible) and the others | Each states what the developer sees and does next |
| AC-008 | MET | DISCOVERY_MODEL section 9; the register; DISCOVERY_DIAGNOSTICS_AND_SCENARIOS DS-05 and DS-06 | First scope is the approved Sense contracts and the SDK; Control Plane integration only through the SDK (OD-08) |
| AC-009 | MET | DISCOVERY_MODEL section 8 rule 5; DEPENDENCY_REGISTER_RULE section 8 | Gaps are recorded as observations to raise with the owner. The register lists five, including that Motion and Mind use different terms for a not-approved contract |
| AC-010 | MET | DEPENDENCY_REGISTER_RULE sections 6 and 7 | Event-driven re-verification and the owner-approved 90-day maximum age, counted from the observation date. The snapshot of 2026-11-29 is stale from 2027-02-27 unless re-verified |
| AC-011 | MET | README traceability and the AC table | STUDIO-FR-05, FR-06, FR-14 (and FR-07, shared with 002), STUDIO-NFR-07 and NFR-10, each mapped to a section |
| AC-012 | MET (after a fix) | README status paragraph | **Gap found in this review and fixed in this pull request:** the README said Part B was not approved and not started, but not that it needs its own owner approval, a compatible released SDK and tests on its evidence commit. The sentence was added. Every document carries the PROPOSED status and no readiness claim |
| AC-013 | OWNER ACTION | Recorded by kritva-program D-176 (2026-11-29) | This review does not verify it. It is separate from acceptance and from any Part B approval |
| AC-014 | MET | DISCOVERY_MODEL section 8; DISCOVERY_DIAGNOSTICS_AND_SCENARIOS DS-23 | Discovery is read-only and fail-safe |
| AC-015 | PROGRAM ACTION | A kritva-program record mirroring the acceptance | Pending until that record is merged |

Result of the self-assessment: no criterion is NOT MET. One criterion is MET WITH NOTE and awaits explicit owner acceptance of its limitation; two are owner or program actions.

## Limitations and Part B open items

These are deferred by design and do not block Part A. Each document ends with its own list of open items for Part B.

1. No implementation, schema file, harness or test exists, and none is claimed.
2. Layers 3 to 5 record no evidence for any contract; owner records exist that were not verified and are leads for a later re-verification.
3. The first-release reading table in MATURITY_MODEL section 9 repeats facts that the register holds and can drift from it. The text states that the register is right where they differ. Removing the table is an editorial follow-up that does not change normative meaning.
4. The register's shipped encoding, how Studio finds it, the mechanical evidence checks and the `STUDIO-CAP-` code names are Part B decisions.
5. The specification uses the proposed KOS-STUDIO-002 project contract as an input. Both are proposals; an incompatible change is reconciled before implementation.
6. The register is a snapshot. It is stale from 2027-02-27 unless re-verified, and a change in any upstream status triggers re-verification.
7. Part B needs its own owner approval, a compatible released SDK (none exists) and tests on its evidence commit.

## Open planning dependencies (not acceptance limitations)

OD-06 (status source), OD-09 (simulation timing), OD-13 (release and distribution), the KOS-STUDIO-004 allocation after the program's M4 re-plan, and the SDK release. None of them is required by an acceptance criterion of Part A. Observations for the upstream owners are in section 4 of the register.

## Owner verdict

Recorded in kritva-program, not in this file. Acceptance does not mark the task COMPLETE (Part B has not started), does not authorise Part B, does not approve a warning threshold or any automatic re-verification, and adds no baseline, weight or credit.
