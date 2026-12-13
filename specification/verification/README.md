# Verification and Validation

**Part:** OSI-VV-1

**Edition:** 0.10.0
**Status:** Draft

## 1. Scope

This part defines verification planning, evidence, and conformance statements for OSI implementations. It does not certify a vehicle, approve a mission, or replace a project's safety, qualification, or regulatory process.

## 2. Verification Planning

The verification plan content specified in this section elaborates `OSI-VV-002` and `OSI-VV-003`.

Verification uses the most representative feasible environment for the claim being made. Simulation evidence identifies model assumptions and validation limits. Analysis identifies methods, inputs, margins, and uncertainty. Inspection identifies the controlled artifact and revision. Demonstration identifies the observed configuration and objective pass criteria. These evidence rules elaborate `OSI-VV-003` through `OSI-VV-006`.

## 3. Mandatory Requirements

- `OSI-VV-001`: Each conformance claim SHALL identify the exact OSI edition, declared profiles, implementation configuration, and applicable requirements.
- `OSI-VV-002`: Each applicable requirement SHALL be linked to one or more verification procedures and objective acceptance criteria before conformance is claimed.
- `OSI-VV-003`: Verification evidence SHALL identify its source, date, configuration, procedure revision, result, reviewer, and requirement identifiers.
- `OSI-VV-004`: Test evidence SHALL record initial conditions, stimuli, measured results, pass/fail criteria, anomalies, and test environment.
- `OSI-VV-005`: Analysis evidence SHALL identify assumptions, input sources, method, uncertainty, margins, and independent review status.
- `OSI-VV-006`: Inspection evidence SHALL identify the artifact, serial or configuration identity, revision, inspection method, and finding.
- `OSI-VV-007`: Verification SHALL exercise normal, boundary, invalid-input, and fault behavior applicable to each requirement.
- `OSI-VV-008`: Integrated verification SHALL include interface discovery, profile negotiation, state transitions, mate indication, power interlocks where applicable, command acknowledgement, fault reporting, communication loss, and safe-state response.
- `OSI-VV-009`: Verification SHALL demonstrate rejection of stale, duplicate, out-of-order, malformed, unauthenticated, and replayed state-changing commands.
- `OSI-VV-010`: Verification SHALL include mission-approved approach, capture, load transfer, servicing, separation, retreat, and abort cases where those operations are within the declared claim.
- `OSI-VV-011`: Any software, hardware, or configuration change affecting an interface requirement SHALL undergo documented impact analysis and regression verification.
- `OSI-VV-012`: An anomaly or failed test SHALL remain visible in the evidence package until disposition and any required re-verification are recorded.
- `OSI-VV-013`: A conformance statement SHALL list all unmet, excluded, not-applicable, and deviated requirements with rationale and authority.
- `OSI-VV-014`: A conformance statement SHALL NOT imply OSI certification, mission authorization, or approval by NASA or any other standards body.
- `OSI-VV-015`: Every controlled JSON Schema SHALL validate as Draft 2020-12 and every published example governed by that schema SHALL pass validation.
- `OSI-VV-016`: Profile, message, fault, and state-machine registries SHALL have unique identifiers and resolvable profile dependencies and state transitions.
- `OSI-VV-017`: The reference simulator SHALL demonstrate declared nominal and fault transitions and SHALL reject undeclared state transitions.
- `OSI-VV-018`: The repository validation workflow SHALL run schema, registry, traceability, and simulator tests on every proposed normative change.

## 4. Evidence Record

```yaml
osi_conformance:
  osi_edition: "0.10.0"
  implementation: "example-implementation"
  configuration_id: "controlled-configuration-reference"
  profile: "OSI-SW-1"
  procedure_id: "controlled-procedure-reference"
  requirement_ids:
    - "OSI-SW-021"
  method: "T"
  result: "PASS"
  date: "2026-12-12"
  reviewer: "reviewer-role-or-identifier"
  evidence:
    - "controlled-evidence-reference"
  anomalies: []
```

The record is illustrative. Under `OSI-VV-003`, evidence references resolve to retained, controlled artifacts; paths in an example are not evidence.

## 5. Conformance Statement

`OSI-VV-001`, `OSI-VV-013`, and `OSI-VV-014` define conformance statement content. A statement identifies:

- the responsible organization and implementation;
- the OSI edition, profile, and interface-record revisions;
- the requirement coverage and evidence package;
- all exclusions, deviations, waivers, and open anomalies;
- verification environment and configuration;
- the approver authorized by the implementing organization; and
- an explicit statement that the claim is not third-party certification unless such certification is separately identified.

## 6. Deviations and Retention

Deviation information follows `OSI-VV-013`. Evidence is retained for the duration required by the mission and applicable regulation; OSI does not set a universal retention period.

The [requirement-linked procedure catalog](procedure-catalog.md) contains
generated planning outlines only. They are not executed procedures or
verification evidence.
