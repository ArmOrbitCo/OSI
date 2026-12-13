# OSI Core Servicing Profile

**Profile:** OSI-CORE-1 | **Edition:** 0.10.0 | **Status:** Draft integration profile

## 1. Purpose

OSI-CORE-1 is the first integrated implementation target for cooperative grappling service. It composes existing OSI profiles into one end-to-end declared capability; it does not define a universal vehicle design or authorize flight operations.

## 2. Required Profile Set

An OSI-CORE-1 implementation declares compatible revisions of:

- `OSI-MECH-1` and `OSI-GRP-1` for the mechanical target fixture and client effector;
- `OSI-ELEC-1` and `OSI-ELEC-CORE-1` for data and auxiliary power;
- `OSI-OPS-1` for mission-phase authority and abort coordination;
- `OSI-ID-1`, `OSI-DATA-1`, `OSI-TIME-1`, and `OSI-SEC-1` for session identity, shared semantics, ordering, and security;
- `OSI-SW-1` for transport-independent messages; the mission selects a compatible binding, with `OSI-ETH-TCP-1` available as the reference binding;
- `OSI-ENV-1` for the declared operating environment; and
- `OSI-VV-1` for verification evidence.

## 3. Integrated Servicing Sequence

```text
ICD / profile compatibility
        |
Authenticated transport and capability negotiation
        |
Mission-authorized rendezvous and approach
        |
Grapple CONTACT -> CAPTURED -> LOCKED
        |
Independent lock evidence + compatible load envelope
        |
Optional auxiliary power enable -> servicing activity
        |
Disable / isolate -> release authorization
        |
RELEASED -> separation confirmation -> retreat or safe disposition
```

The order expresses a required dependency, not an autonomous mission plan. Flight rules, numeric approach criteria, and abort actions remain mission-specific.

## 4. Core Requirements

- `OSI-CORE-001`: An OSI-CORE-1 declaration SHALL include all required profiles and compatible revisions listed in Section 2.
- `OSI-CORE-002`: Before operation, both parties SHALL validate matching endpoint identity, profile dependency closure, grapple family/revision, electrical ICD revision, and operational limits.
- `OSI-CORE-003`: No state-changing message SHALL be accepted before authenticated session establishment, profile negotiation, valid time quality, and authorization.
- `OSI-CORE-004`: The servicing sequence SHALL NOT transfer grapple load before the `LOCKED` state is independently confirmed under OSI-GRP-1.
- `OSI-CORE-005`: Auxiliary power SHALL remain disabled until grapple lock, electrical mate, isolation, mission authorization, and applicable load checks are confirmed.
- `OSI-CORE-006`: Before enabling an operation, the mission SHALL verify that all profile records identify consistent values, units, revisions, safe states, and fault responses.
- `OSI-CORE-007`: A fault in identity, security, time quality, grapple indication, electrical protection, or environmental validity SHALL inhibit dependent operations and invoke the mission-defined response.
- `OSI-CORE-008`: The core profile SHALL define an end-to-end safe disposition for loss of communication at every servicing phase.
- `OSI-CORE-009`: An implementation SHALL record the configuration and evidence associated with each state transition and power-state change.
- `OSI-CORE-010`: A conformance claim SHALL identify the exact core-profile revision and every component profile revision; conformance to individual parts alone is not core-profile conformance.
- `OSI-CORE-011`: A core-profile ICD SHALL contain the approved values for every required geometry, load, power, timing, security, and environmental limit; unresolved `TBD` values inhibit operational use.
- `OSI-CORE-012`: An implementation SHALL verify nominal, boundary, fault, abort, and recovery paths using the profile-specific verification methods before making a core-profile conformance claim.
- `OSI-CORE-013`: The core-profile manifest SHALL identify the selected software transport binding; when `OSI-ETH-TCP-1` is selected, it SHALL also be declared in the profile set.

## 5. Integrated Profile Manifest

The manifest identifies revisions and controlled documents; it contains no operational clearances or secret material.

```yaml
osi_core:
  profile: "OSI-CORE-1"
  osi_edition: "0.10.0"
  implementation_id: "controlled-configuration-reference"
  profile_registry_revision: "0.10.0"
  selected_transport_binding: "OSI-ETH-TCP-1"
  profiles:
    - "OSI-MECH-1"
    - "OSI-GRP-1"
    - "OSI-ELEC-1"
    - "OSI-ELEC-CORE-1"
    - "OSI-OPS-1"
    - "OSI-ID-1"
    - "OSI-DATA-1"
    - "OSI-TIME-1"
    - "OSI-SEC-1"
    - "OSI-ENV-1"
    - "OSI-SW-1"
    - "OSI-VV-1"
  icd: "controlled-mission-ICD-reference"
  security_plan: "controlled-security-plan-reference"
  verification_plan: "controlled-verification-plan-reference"
  mission_safety_case: "controlled-mission-safety-case-reference"
```

## 6. Release Gate

The initial OSI-CORE-1 profile is not operationally deployable until the grapple family, low-voltage boundary, transport timing values, environmental envelopes, and mission-specific safety analysis are reviewed and baselined. See [Engineering Limits](engineering-limits.md).
