# Studio Open Decisions

**Status:** PROPOSED. This register lists decisions the owner has not made. Each has a proposed default that is not a decision. IDs are local and not reusable.

| ID | Decision | Options | Proposed default | Decided by | Needed before |
|---|---|---|---|---|---|
| OD-01 | Repository visibility | PUBLIC; PRIVATE | None proposed; depends on the commercial and licensing plan | Owner | First non-planning content |
| OD-02 | Front-end form beyond the first | CLI; desktop; web; editor extension | CLI first, others deferred | Owner | KOS-STUDIO-004 plan |
| OD-03 | Implementation language and stack | Python; TypeScript; C++ | Python, to match the SDK | Owner | Any code |
| OD-04 | SDK dependency | Consume the SDK with a supported version range, tested against an exact version; vendored schemas | Consume the SDK; no vendored schemas; blocked until an SDK release exists | Owner | KOS-STUDIO-002 plan |
| OD-05 | Project file format and where its schema lives | Versioned plain files in this repository; shared contract repository | Versioned plain files, schema in this repository | Owner | KOS-STUDIO-002 |
| OD-06 | Status-source onboarding | Onboard `status/status.json` now; after the first approved task | After the first approved task | Owner and program | First credit request |
| OD-07 | Community Studio planning rows (PROPOSED-NEW-COMMUNITY-011-01 and 011-02) | Re-home to Studio with a mapping; leave in Community | Re-home with a no-double-credit mapping to KOS-STUDIO-004 | Owner (kritva-program) | Register re-plan |
| OD-08 | Control Plane integration path | Through the SDK only; direct client | Through the SDK only | Owner | Control Plane contract approved |
| OD-09 | Simulation integration timing | After a Sim placement decision and artifact interface; earlier with a stub | After placement and interface | Owner | Sim decision |
| OD-10 | Plugin or extension mechanism | None; proposed later with a security review | None in the first release | Owner | Any extension work |
| OD-11 | Telemetry and privacy of Studio itself | None collected; opt-in | None collected | Owner | First release |
| OD-12 | Program milestones for KOS-STUDIO-002 to 004 | Allocate in V2-M2 to V2-M4; other | Program decides; see the implementation plan | Owner (kritva-program) | Task approval |
| OD-13 | Release and distribution | Package index; installer; source only | Not decided | Owner | First release |
| OD-14 | Initial developer platform | Ubuntu Linux; other | Ubuntu Linux is a candidate; the owner confirms | Owner | KOS-STUDIO-002 plan |
| OD-15 | Project environment mechanism and limits | Standard venv-based; other; none | Declare, create and inspect only, with stated isolation limits | Owner | KOS-STUDIO-002 |
| OD-16 | Robot assembly manifest | Optional target profile field only; full assembly model in the first release; later | Optional profile field only; full model deferred | Owner | KOS-STUDIO-002 |
| OD-17 | Capability maturity vocabulary | Reuse the existing Kritva contract status terms; add Studio terms | Reuse existing terms, add only what is missing | Owner | KOS-STUDIO-003 |

OD-14 to OD-16 come from the earlier ChatGPT Studio discussion as reported in review; the owner has not confirmed them.
