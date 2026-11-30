# Contract States and Behaviour

**Status:** PROPOSED, Part A specification of KOS-STUDIO-003 (see [README.md](README.md)). Documents only. It states what Studio must show and what the developer can do next in each state. How it is shown, and the commands involved, belong to KOS-STUDIO-004. Diagnostic names are in DISCOVERY_DIAGNOSTICS_AND_SCENARIOS.

## 1. Purpose

Specify the behaviour for a contract that is approved, missing, draft, proposed, not available, incompatible, in conflict, unverified or stale, and for an SDK that is absent or cannot be queried (STUDIO-FR-06; AC-005, AC-007, AC-014).

## 2. Rules for every state

1. Studio lists the contract with its facts (DISCOVERY_MODEL section 6) and shows the state. It never hides a contract because it is not pinnable.
2. A contract that is not pinnable is marked so, is not offered as a pin choice, and is never described as usable.
3. Studio reports what it found and what the developer can do next. It does not repair, promote, substitute or fetch anything.
4. Discovery writes nothing to a project, the register, the SDK or any upstream contract.
5. An upstream code from the SDK is passed through unchanged. Studio adds the next step.
6. The state of one contract never changes the state of another.

## 3. States and behaviour

"Pin" means the project records the exact contract version in `contract_requirements` (KOS-STUDIO-002).

### 3.1 Approved and SDK-supported, evidence current (the only pinnable state)

| Aspect | Behaviour |
|---|---|
| Listed as | Contract status APPROVED with its evidence; SDK support evidenced; maturity layers as recorded |
| Pinnable | Yes, if the version is compatible by the 002 rules |
| Developer sees | The contract and version, the owner, the status, the layers (layers without evidence shown as "no evidence recorded") |
| Next | Pin it, then validate. Nothing says Studio runs a workflow for it |

An APPROVED contract is a 0.x contract that may still change; Studio says so where the owner does.

### 3.2 Missing: the contract is not known

A project requires a capability or pins a contract that has no register entry and that the SDK does not implement.

| Aspect | Behaviour |
|---|---|
| Listed as | Not listed as a contract; the project's reference is reported as unknown |
| Pinnable | No |
| Developer sees | That neither the SDK nor the register knows the contract, and which one the project names |
| Next | Check the spelling and the capability identifier; if the contract should exist, raise it with the owning repository (it is not Studio's to define); remove the pin or the requirement until a contract exists |

A required capability with no pinned contract is the unpinned-capability observation of 002 and is reported there; it is not by itself a failure.

### 3.3 Draft

| Aspect | Behaviour |
|---|---|
| Listed as | Contract status DRAFT with the owner's wording and evidence |
| Pinnable | No. Not offered, and a pin already in a project is reported blocking |
| Developer sees | That the owner records the contract as a draft that others may not rely on, and the revision observed |
| Next | Do not pin it; design to the approved contracts; follow the owner's repository for approval. Studio never promotes it |

### 3.4 Proposed

As draft, with contract status PROPOSED. If the owner records no version or no schema, Studio says so and shows no version.

### 3.5 Not available

| Aspect | Behaviour |
|---|---|
| Listed as | Contract status NOT_AVAILABLE, with the reason the register records (for example no placement or interface exists) |
| Pinnable | No |
| Developer sees | That there is nothing to pin or use |
| Next | Nothing to do in Studio; the extension point waits for an upstream decision and an approved contract |

### 3.6 Incompatible version

The contract is APPROVED and SDK-supported, but the project pins a version the SDK does not support, or writes a range.

| Aspect | Behaviour |
|---|---|
| Listed as | The contract with the versions the SDK supports |
| Pinnable | Only at a supported version |
| Developer sees | The SDK's own code for an unsupported version, unchanged, with the expected and found versions |
| Next | Pin a supported version, or use an SDK that supports the version. Studio MUST NOT substitute a version silently; it MAY show a supported version as an alternative |

### 3.7 SDK absent or not queryable

| Aspect | Behaviour |
|---|---|
| Listed as | The register facts are shown; the SDK facts are UNAVAILABLE, with the reason (not found, outside the declared range, query failed) |
| Pinnable | No new pin; the SDK facts are unknown |
| Developer sees | That SDK support could not be established, not that nothing is supported |
| Next | Install or repair a compatible SDK. Studio MUST NOT treat the failure as an empty list of supported contracts |

### 3.8 Conflict between sources

The SDK and the register disagree (DISCOVERY_MODEL section 4.6).

| Aspect | Behaviour |
|---|---|
| Listed as | The contract with both facts and the conflict stated |
| Pinnable | No, until reconciled. The less permissive reading wins |
| Developer sees | What each source says and the revisions |
| Next | Do nothing in Studio; the conflict is reconciled upstream by the SDK owner, the contract owner or a corrected register entry. Studio never resolves it silently |

### 3.9 Unverified: missing evidence or no register entry for a supported contract

| Aspect | Behaviour |
|---|---|
| Listed as | SDK-supported, with status "no current verified evidence" |
| Pinnable | Not as a new pin; an existing pin is reported with a non-blocking warning, because the SDK still supports the version |
| Developer sees | That the status is not currently verified |
| Next | Re-verify the register entry (DEPENDENCY_REGISTER_RULE section 7), then pin |

### 3.10 Stale evidence

| Aspect | Behaviour |
|---|---|
| Listed as | The recorded status with the freshness condition stale; not presented as currently verified |
| Pinnable | As 3.9 |
| Developer sees | The date and revision of the evidence and the age limit |
| Next | Re-verify the entry. Staleness is a condition of the evidence and never changes the contract's status |

### 3.11 Inconsistent maturity

A higher maturity layer has evidence and a lower one has none (MATURITY_MODEL section 6).

| Aspect | Behaviour |
|---|---|
| Listed as | Every layer as recorded, with the inconsistency stated |
| Pinnable | Unchanged by the inconsistency; the contract status and SDK support decide |
| Next | Reconcile the register entry or raise it with the owner. Studio corrects neither layer |

### 3.12 Unrecognised owner term

| Aspect | Behaviour |
|---|---|
| Listed as | The owner's term as written, marked not recognised |
| Pinnable | No, because it is not APPROVED as the existing terms define it |
| Next | Raise it with the owning repository; a new Studio term needs an owner decision (OD-17) |

## 4. Summary

| State | Listed | Pinnable | Blocks a pin already in a project |
|---|---|---|---|
| Approved, supported, current | Yes | Yes | No |
| Missing | Reference only | No | Yes |
| Draft, proposed, not available | Yes | No | Yes |
| Incompatible version | Yes | At a supported version | Yes |
| SDK absent or not queryable | Register facts only | No new pin | The SDK facts are unavailable (002 outcome UNAVAILABLE) |
| Conflict | Yes, with both facts | No | Yes |
| Unverified or stale | Yes | Not as a new pin | No; non-blocking warning |
| Inconsistent maturity | Yes | By status and support | No |
| Unrecognised owner term | Yes | No | Yes |

"Blocks" means a blocking diagnostic in the 002 record (KOS-STUDIO-002 DIAGNOSTICS_AND_VALIDATION). The rule behind the last two columns is the one in DISCOVERY_MODEL section 7: contrary evidence blocks, and absence of current evidence warns.

## 5. Open items for Part B

How the alternatives of 3.6 are chosen and shown; how a reconciled conflict is re-evaluated; and whether a pin already in a project against a stale entry should ever escalate after a longer age. None is decided here.
