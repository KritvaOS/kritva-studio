# KOS-STUDIO-002 Part B: acceptance-criteria checklist

**Status:** PROPOSED with [PART_B_PROPOSAL.md](PART_B_PROPOSAL.md). It is not approved, and every result below is empty because nothing is implemented. The accepted Part A criteria in [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) are not changed or replaced; these are the separate criteria that Part B needs. They take effect only when the Owner approves them and a matching kritva-program record exists.

## How to use it

1. Fill in Result and Evidence only from a run on the exact evidence commit. Allowed results: PASS, FAIL, NOT_IMPLEMENTED, NOT_RUN. A skipped test is NOT_RUN and never PASS.
2. Evidence names the commit, the CI run or file, and the SDK wheel's SHA-256 where the SDK is involved.
3. A criterion is met only if all of it passes. A partial result is FAIL, with a note.
4. "Increment" refers to PART_B_PROPOSAL section 5.

## A. Gates

PB-AC-01 is gate G1 and comes before any implementation. PB-AC-02 is gate G2 and comes before B4, or before B1 if the Owner keeps the recommended start rule (PBD-03).

| ID | Criterion | Verification | Result | Evidence |
|---|---|---|---|---|
| PB-AC-01 | The Owner has approved Part B and decided PBD-01 to PBD-14, and kritva-program records it. | Program record cited by ID | | |
| PB-AC-02 | A compatible SDK artifact can be downloaded from the channel the Owner chose, and its SHA-256 equals the recorded one. | Download and hash comparison, recorded | | |

## B. Implementation

| ID | Criterion | Increment | Verification | Result | Evidence |
|---|---|---|---|---|---|
| PB-AC-03 | The Studio wheel installs into a clean virtual environment on Ubuntu Linux with each pinned Python version, `kritva-studio --version` prints the package version, and two builds of one commit are byte-identical. | B1 | Packaging test | | |
| PB-AC-04 | The core never imports the CLI, and every CLI command calls a core operation without its own logic (STUDIO-NFR-03). | B1 | Import test; code review | | |
| PB-AC-05 | Each of the 11 manifest fields in PROJECT_CONTRACT section 6 has at least one valid and one invalid test, and the published schema file and the code agree on every test manifest for the rules that a JSON Schema can express. | B2 | Unit tests | | |
| PB-AC-06 | Every diagnostic has all nine fields of DIAGNOSTICS_AND_VALIDATION section 2, every ERROR and UNAVAILABLE has a next step, and none contains a timestamp, a random value or an absolute machine path. | B2 | Check over every diagnostic that the scenarios produce | | |
| PB-AC-07 | Create, open and list behave as LIFECYCLE section 5 says. Open and list leave every file byte-identical and open no network socket. | B3 | File hashes before and after; socket audit hook | | |
| PB-AC-08 | Each of the 12 rows of the transition table in LIFECYCLE section 4 has a test that shows the resulting state. | B3 to B5 | Unit tests | | |
| PB-AC-09 | For every multi-file operation on a project, a process killed at each write step leaves the previous valid content **recoverable** (LIFECYCLE section 6), and no file is ever partly written. The next open reports the interruption and changes nothing. Recover then ends in complete old content or complete new content, or refuses and changes nothing, for each of the five conditions in PART_B_PROPOSAL section 4.3. Nothing the developer wrote is deleted without confirmation. | B3, B5 | Fault-injection tests; one test per condition | | |
| PB-AC-10 | A second write operation on a held project is refused, and the first completes. A crashed holder leaves no lasting lock. | B3 | Two-process test | | |
| PB-AC-11 | Contract support and payload validation come only from the installed SDK's public API. The Studio package contains no canonical schema and no list of supported versions. | B4 | Package content check; code review | | |
| PB-AC-12 | Each of the 17 conditions in COMPATIBILITY_AND_MIGRATION sections 3.1 to 3.4 has a test, and two runs give a byte-identical report. | B4 | Unit tests | | |
| PB-AC-13 | SDK codes, paths and messages reach the diagnostic unchanged, for each of the three contracts. | B4 | Comparison with the SDK's own violations | | |
| PB-AC-14 | **The accepted AC-008 limitation is intact.** `expected` and `found` are null on every diagnostic with `source` `sdk`, and Studio adds only `next_step` (DIAGNOSTICS_AND_VALIDATION section 5), unless the Owner has approved the amendment in PBD-14. A test with a message that names both values shows that Studio does not extract them. | B4 | Unit test; code review | | |
| PB-AC-15 | Each of the six fingerprint inputs in LIFECYCLE section 3, changed alone, turns VALIDATED into STALE. A change of comments or formatting alone does not. | B4 | Unit tests | | |
| PB-AC-16 | Migration runs only on request. The dry run writes nothing, the real run keeps a byte-identical backup, and a current manifest is a no-op. | B5 | Unit tests with a test-only format | | |
| PB-AC-17 | Each of the six refusals in COMPATIBILITY_AND_MIGRATION section 5.1 changes no file and gives a reason and a next step. | B5 | Unit tests | | |
| PB-AC-18 | Environment inspection is read-only, reports PRESENT, MISSING, INCOMPLETE and MISMATCH correctly, and states the limits of ENVIRONMENT section 5. | B6 | Unit tests | | |
| PB-AC-19 | Only if PBD-09 approves it: create installs exactly what the requirements file names, a failed create is INCOMPLETE, and remove refuses an environment that Studio did not create. | B7 | Tests against a local package folder | | |
| PB-AC-20 | A credential in the manifest or the requirements file is reported by location, and its value appears in no diagnostic, state file or log. | B2, B6 | Unit tests with obviously fake values | | |
| PB-AC-21 | Every dependency has a recorded STUDIO-NFR-06 review and is pinned to an exact version with a hash. | B1 | Review record; lock file | | |
| PB-AC-26 | A create that is killed at each step never leaves a partial project at the target. Opening the target, listing the workspace and repeating the create each report the interruption with the path of the staging directory. Recover finishes the create, or abandons it by removing only unchanged files that Studio wrote, or refuses and deletes nothing. | B3 | Fault-injection tests; one test per condition, including a foreign file in the staging directory | | |

## C. Before the Owner is asked to accept Part B

| ID | Criterion | Verification | Result | Evidence |
|---|---|---|---|---|
| PB-AC-22 | All 20 scenarios below PASS in one run on the evidence commit, with none skipped, and a second run gives the same diagnostics. | Scenario results file from CI | | |
| PB-AC-23 | Every follow-up in PART_B_PROPOSAL section 8 has its approved disposition applied in FOLLOW_UPS.md with a reference, and STUDIO-FU-001 keeps its exact wording. | Review of the follow-up change | | |
| PB-AC-24 | README, `status/README.md` and the specification state what exists. Only the scenarios that ran are counted as executed, and no release, runtime, safety or physical claim is made. | Documentation review | | |
| PB-AC-25 | The Owner accepts Part B, and kritva-program records it. Merging code is not acceptance. | Program record | | |

## D. Scenarios

Expected outcomes are in [DIAGNOSTICS_AND_VALIDATION.md](../../../docs/spec/studio-002/DIAGNOSTICS_AND_VALIDATION.md) section 8 and are not repeated or changed here. The method for each is in PART_B_PROPOSAL section 6.

| ID | Scenario | Increment | Result | Evidence |
|---|---|---|---|---|
| VS-01 | Valid project | B4 | | |
| VS-02 | Directory without a manifest | B3 | | |
| VS-03 | Malformed manifest | B2 | | |
| VS-04 | Missing required field | B3 | | |
| VS-05 | Newer manifest format | B2 | | |
| VS-06 | Older supported format | B5 | | |
| VS-07 | SDK not installed | B4 | | |
| VS-08 | SDK outside the range | B4 | | |
| VS-09 | Unsupported pinned contract version | B4 | | |
| VS-10 | Contract the SDK does not implement | B4 | | |
| VS-11 | Migration succeeds | B5 | | |
| VS-12 | Migration refused | B5 | | |
| VS-13 | Interrupted operation | B3, completed in B5 | | |
| VS-14 | Environment missing, incomplete or mismatched | B6 | | |
| VS-15 | Manifest or SDK changes after a pass | B4 | | |
| VS-16 | Open and list change nothing | B3 | | |
| VS-17 | Archived project | B3, completed in B5 | | |
| VS-18 | Payload fails SDK validation | B4 | | |
| VS-19 | Completeness and order | B8 | | |
| VS-20 | Two write operations at once | B3 | | |
