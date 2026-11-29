# Project Environment

**Status:** PROPOSED, Part A specification of KOS-STUDIO-002 (see [README.md](README.md)). Documents only. It specifies an outcome and its limits. It does not choose an environment manager, and no environment is created by this specification.

## 1. Purpose and outcome

A developer can declare, create and inspect an isolated Python environment for a project, so that the Python packages the project needs are kept apart from those of other projects and of the system Python (STUDIO-FR-11, OD-15). Studio is not a general package manager.

The environment is project-scoped. It is not a guarantee of complete system isolation (section 5).

## 2. Declaration

The manifest declares the environment (PROJECT_CONTRACT section 6):

| Field | Meaning |
|---|---|
| `environment.python` | The minimum Python version. It MUST NOT be lower than the Python version the SDK requires (currently 3.12; STUDIO-NFR-11) |
| `environment.requirements` | An optional relative path to a developer-owned file that lists the project's Python requirements |

The environment SHOULD be located inside the project so that it moves and is removed with it, and SHOULD be inside `.studio/`, which is Studio-managed and not part of the project's reproducible configuration. The location is a Part B decision. An environment is derived data: it MUST be possible to delete it and recreate it from the manifest and the requirements file.

## 3. Operations

| Operation | Requirement |
|---|---|
| Declare | Done by editing the manifest through an explicit edit operation or by the developer; Studio does not create a declaration silently |
| Create | MUST create the environment from the declaration; MUST fail clearly if no interpreter that satisfies `environment.python` is available (reported UNAVAILABLE); MUST NOT modify the system Python, the user's site packages or any other project; MUST install nothing that the declaration and the requirements file do not name |
| Inspect | MUST be read-only. It reports the interpreter version, the location, the installed packages compared with the declared requirements, and a status of PRESENT, MISSING, INCOMPLETE or MISMATCH |
| Remove | MUST remove only an environment that Studio created and recorded, only on an explicit request, and MUST NOT touch the manifest, the requirements file or any developer-owned content |

Create, inspect and remove MUST NEVER silently modify the project's declared dependencies or upgrade, downgrade or remove a package outside the requirements file. Studio does not resolve version conflicts, choose versions or upgrade packages. It installs what the requirements file states, and it SHOULD tell the developer when a requirement is not pinned to a version, because an unpinned requirement weakens reproducibility.

A create that fails part way MUST leave the environment recognisable as INCOMPLETE and MUST NOT report success (LIFECYCLE section 6, rule 7). Because the environment is derived, recovery is removal and recreation, and Studio MUST NOT delete an environment it did not create.

## 4. The SDK and the project environment

Two SDK installations can be involved: the SDK that Studio itself uses to validate (the validating SDK), and the SDK in the project's environment where the project's own code runs. The manifest's `requires.sdk` constrains the validating SDK (COMPATIBILITY_AND_MIGRATION axis 3). The project environment SHOULD satisfy the same range, and inspect SHOULD report a difference as a warning. Whether the two are the same installation is a Part B decision and is recorded as an open item.

## 5. Stated limits

Studio MUST state these limits wherever it reports on an environment, and MUST NOT claim more:

| Limit | Meaning |
|---|---|
| Python packages only | The environment isolates Python packages. It does not isolate operating-system libraries, system services, kernel drivers or hardware |
| No cross-platform guarantee | A project is reproducible on another machine subject to its declared prerequisites (STUDIO-NFR-08); a different operating system or architecture can need different packages |
| No safety or physical claim | An environment says nothing about real-time behaviour, safety or physical validation (STUDIO-NFR-05) |
| Network | Installing packages can need access to a package index or a local package source; this is the only network use of this specification, it happens only on an explicit create, and the validation workflows of PROJECT_CONTRACT and LIFECYCLE do not need it (STUDIO-NFR-01) |
| Requirements only | Reproducibility is limited to what the requirements file declares |

## 6. What Studio does not do

Studio does not resolve dependency conflicts, choose or upgrade versions, publish or build packages, manage several interpreters, install system packages, manage credentials, or replace the developer's own tooling. It does not mandate a particular environment manager: the standard-library virtual environment, an external tool or another mechanism are all open, provided the chosen one meets sections 1 to 5, supports Python 3.12 or later, and passes the dependency review of STUDIO-NFR-06 if it adds a dependency.

## 7. Credentials

A requirements file or a package source setting MUST NOT contain a credential, token or private key, and Studio MUST NOT store one in the manifest, in `.studio/` or in a log (STUDIO-NFR-04). If a package source needs authentication, that is handled outside Studio.

## 8. Diagnostics

Environment findings use the diagnostic record of DIAGNOSTICS_AND_VALIDATION. A missing or invalid environment is a blocking diagnostic only for an operation that needs it; it does not by itself make configuration validation fail, because validation does not run the project.

## 9. Open items for Part B

The environment manager; the location; whether the validating SDK and the project environment are the same installation; how an unpinned requirement is detected; and how a requirements file that names a credentialed source is detected. None is decided here.
