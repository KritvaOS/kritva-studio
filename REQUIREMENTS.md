# Kritva Studio Requirements

**Status:** APPROVED DIRECTION for KOS-STUDIO-001 (owner, 2026-11-29, interim D-047, not independent). These are the approved requirements direction. Nothing here is implemented or tested, the task is not complete or accepted, and the program has not baselined any of it.

IDs are local and not reusable. "Task" shows which proposed task would deliver the requirement.

## Functional

| ID | Requirement | Task |
|---|---|---|
| STUDIO-FR-01 | A developer can create, open and list projects in a workspace using plain, versioned files. | KOS-STUDIO-002 |
| STUDIO-FR-02 | A project records its target contract versions and Studio rejects an unsupported or missing version with a clear error. | KOS-STUDIO-002 |
| STUDIO-FR-03 | A project moves through defined lifecycle states, and failed transitions leave the project recoverable. | KOS-STUDIO-002 |
| STUDIO-FR-04 | Studio migrates a project file from an older supported format version, or refuses with a clear message. | KOS-STUDIO-002 |
| STUDIO-FR-05 | Studio lists available capabilities with their owning repository, contract version, approval status and compatibility with the project. | KOS-STUDIO-003 |
| STUDIO-FR-06 | A draft, proposed or not-available contract is shown with that status and is never presented as usable or pinned. | KOS-STUDIO-003 |
| STUDIO-FR-07 | Studio validates project configuration, payloads and fixtures through the SDK's typed models and reports the upstream error codes unchanged. | KOS-STUDIO-002, 003 |
| STUDIO-FR-08 | Studio provides starter templates and a sample-project workflow that uses only approved capabilities. | KOS-STUDIO-004 |
| STUDIO-FR-09 | Studio provides developer documentation covering install, first project and troubleshooting, and links to the repository that owns each contract. | KOS-STUDIO-004 |
| STUDIO-FR-10 | The CLI exposes every first-release function with machine-readable output and meaningful exit codes. | KOS-STUDIO-004 |
| STUDIO-FR-11 | A project can declare, create and inspect an isolated Python environment. Studio is not a general package manager. | KOS-STUDIO-002 |
| STUDIO-FR-12 | The project manifest can declare an optional robot or target profile, which the first release stores and validates only for shape. | KOS-STUDIO-002 |
| STUDIO-FR-13 | The first release includes at least one starter project that has been verified to run offline. | KOS-STUDIO-004 |
| STUDIO-FR-14 | Capability discovery reports maturity in layers (contract, SDK interface, runtime, integration test, operational support) and never a single available flag. | KOS-STUDIO-003 |

## Non-functional and constraints

| ID | Requirement |
|---|---|
| STUDIO-NFR-01 | Workspace, project-management and contract-validation workflows work locally without a live robot, simulator or Control Plane connection. This does not mean every capability can run offline. |
| STUDIO-NFR-08 | A project is portable: configuration is plain, version-controlled files that declare dependencies and capability requirements, and the project is reproducible on another machine subject to its declared prerequisites. |
| STUDIO-NFR-09 | Studio does not modify project configuration silently. |
| STUDIO-NFR-10 | Studio integrates with capabilities only through the SDK, vendors no canonical capability schema and implements no competing capability model. |
| STUDIO-NFR-11 | Studio respects the SDK's Python version and dependency constraints. |
| STUDIO-NFR-02 | Behaviour is deterministic for the same project and the same pinned contracts. |
| STUDIO-NFR-03 | Studio Core is independent of any front-end, so a front-end can be replaced without changing core behaviour. |
| STUDIO-NFR-04 | No credential, token or private key is stored in the repository, project files or logs. |
| STUDIO-NFR-05 | Studio makes no real-time, safety or physical-validation claim. Any simulation output is labelled simulation. |
| STUDIO-NFR-06 | Every dependency is reviewed for need, licence, security, portability and maintenance before it is added. |
| STUDIO-NFR-07 | Studio does not redefine an upstream contract; a missing or unclear contract is raised with the owning repository. |

## Traceability

Requirements trace to the V2-M1 outcome in kritva-program ("Studio scope and the capability interfaces it consumes are defined"). The program's requirements document (`v2/PRS.md`) is a skeleton that expects Studio-specific requirements to be expanded in P1, so this list is a proposal for that expansion and is not yet in the program's traceability.
