# Studio Open Decisions

**Status:** On 2026-11-29 the owner adopted the proposed defaults of OD-02, OD-03, OD-04, OD-05, OD-14, OD-15 and OD-16 (interim D-047, not independent); OD-07 is resolved by D-169 and D-170. OD-01 (visibility) was decided separately on 2026-11-29: PUBLIC (kritva-program D-172). On 2026-11-29 the owner also adopted the proposed defaults of OD-08, OD-10, OD-11 and OD-17 (kritva-program D-173). All other rows stay OPEN, and for them the proposed default is not a decision. IDs are local and not reusable.

| ID | Decision | Options | Proposed default | Decided by | Needed before | State |
|---|---|---|---|---|---|---|
| OD-01 | Repository visibility | PUBLIC; PRIVATE | None proposed; depends on the commercial and licensing plan | Owner | First non-planning content | DECIDED 2026-11-29: PUBLIC (owner decision; kritva-program D-172) |
| OD-02 | Front-end form beyond the first | CLI; desktop; web; editor extension | CLI first, others deferred | Owner | KOS-STUDIO-004 plan | DECIDED 2026-11-29 (proposed default adopted) |
| OD-03 | Implementation language and stack | Python; TypeScript; C++ | Python, to match the SDK | Owner | Any code | DECIDED 2026-11-29 (proposed default adopted) |
| OD-04 | SDK dependency | Consume the SDK with a supported version range, tested against an exact version; vendored schemas | Consume the SDK; no vendored schemas; blocked until an SDK release exists | Owner | KOS-STUDIO-002 plan | DECIDED 2026-11-29 (proposed default adopted) |
| OD-05 | Project file format and where its schema lives | Versioned plain files in this repository; shared contract repository | Versioned plain files, schema in this repository | Owner | KOS-STUDIO-002 | DECIDED 2026-11-29 (proposed default adopted) |
| OD-06 | Status-source onboarding | Onboard `status/status.json` now; after the first approved task | After the first approved task | Owner and program | First credit request | DECIDED (kritva-program D-201; timing amended by D-224): onboarded now, before the first implementation task; `status/status.json` reports KOS-STUDIO-001 |
| OD-07 | Community Studio planning rows (PROPOSED-NEW-COMMUNITY-011-01 and 011-02) | Re-home to Studio with a mapping; leave in Community | Re-home with a no-double-credit mapping to KOS-STUDIO-004 | Owner (kritva-program) | Register re-plan | DECIDED (D-169, D-170) |
| OD-08 | Control Plane integration path | Through the SDK only; direct client | Through the SDK only | Owner | Control Plane contract approved | DECIDED 2026-11-29 (proposed default adopted; kritva-program D-173) |
| OD-09 | Simulation integration timing | After a Sim placement decision and artifact interface; earlier with a stub | After placement and interface | Owner | Sim decision | OPEN |
| OD-10 | Plugin or extension mechanism | None; proposed later with a security review | None in the first release | Owner | Any extension work | DECIDED 2026-11-29 (proposed default adopted; kritva-program D-173) |
| OD-11 | Telemetry and privacy of Studio itself | None collected; opt-in | None collected | Owner | First release | DECIDED 2026-11-29 (proposed default adopted; kritva-program D-173) |
| OD-12 | Program milestones for KOS-STUDIO-002 to 004 | Allocate in V2-M2 to V2-M4; other | Program decides; see the implementation plan | Owner (kritva-program) | Task approval | DECIDED (kritva-program D-201, D-174): KOS-STUDIO-002 to V2-M2, 003 to V2-M3, 004 to V2-M4; planning allocations only |
| OD-13 | Release and distribution | Package index; installer; source only | Not decided | Owner | First release | OPEN |
| OD-14 | Initial developer platform | Ubuntu Linux; other | Ubuntu Linux is a candidate; the owner confirms | Owner | KOS-STUDIO-002 plan | DECIDED 2026-11-29 (proposed default adopted) |
| OD-15 | Project environment mechanism and limits | Standard venv-based; other; none | Declare, create and inspect only, with stated isolation limits | Owner | KOS-STUDIO-002 | DECIDED 2026-11-29 (proposed default adopted) |
| OD-16 | Robot assembly manifest | Optional target profile field only; full assembly model in the first release; later | Optional profile field only; full model deferred | Owner | KOS-STUDIO-002 | DECIDED 2026-11-29 (proposed default adopted) |
| OD-17 | Capability maturity vocabulary | Reuse the existing Kritva contract status terms; add Studio terms | Reuse existing terms, add only what is missing | Owner | KOS-STUDIO-003 | DECIDED 2026-11-29 (proposed default adopted; kritva-program D-173) |

OD-02 (CLI first) stands, and D-201 assigns the CLI to KOS-STUDIO-004 (Studio owns the CLI; the SDK owns the Python developer API). OD-06 and OD-12 were decided by D-201 on the date of that record, and D-224 later brought the OD-06 onboarding forward; they are planning decisions and authorise no implementation.

OD-09 stays OPEN. Its first condition is now met: Sim is placed in the separate repository `kritva-sim` (kritva-program D-206, D-208). The artifact interface (KOS-SIM-003) is approved to start but not accepted (D-216), so the decision still waits on it.

OD-14 to OD-16 came from the earlier ChatGPT Studio discussion as reported in review; the owner confirmed them on 2026-11-29 by adopting their defaults. OD-15 fixes the expected developer outcome and its stated limits, not a particular environment manager; the mechanism is chosen in KOS-STUDIO-002.
