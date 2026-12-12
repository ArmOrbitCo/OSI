# Verification and Test Harness

**Part:** OSI-VERIFY-1

**Edition:** 0.2.0
**Status:** Draft baseline

## 1. Scope

This part defines the baseline evidence required to verify an OSI implementation.

## 2. Conformance Levels

| Level | Evidence |
|---|---|
| `OSI-CL0` | Documented implementation and interface records |
| `OSI-CL1` | Inspection and static validation evidence |
| `OSI-CL2` | Benchtop or simulation test evidence |
| `OSI-CL3` | Integrated interface test evidence |
| `OSI-CL4` | Flight-representative qualification evidence |

An implementation shall not claim a conformance level unless every requirement of that level is satisfied.

## 3. Mandatory Verification Activities

- Verify supported profile declarations and OSI edition strings.
- Inspect mechanical datum, envelope, and keep-out documentation.
- Validate electrical limits, grounding, isolation, and fault protection.
- Exercise software discovery, state transition, command acknowledgement, heartbeat, and safe-state behavior.
- Confirm that stale or duplicate commands do not repeat physical actuation.
- Test communication loss and validate the resulting safe-state behavior.
- Verify approach, capture, mate, load transfer, separation, and abort transitions in the applicable test environment.
- Demonstrate independent protection against stale, duplicate, malformed, replayed, and unauthorized commands.
- Demonstrate software rollback or reconfiguration behavior where updates occur in flight.
- Verify stored-energy isolation and passivation behavior.
- Demonstrate collision-avoidance and abort interlocks with simulated fault conditions.
- Preserve bidirectional requirement-to-test traceability for every mandatory requirement.
- Record software and configuration versions used for every test.

## 4. Test Result Format

```yaml
osi_conformance:
  osi_edition: "0.2.0"
  implementation: "example-implementation"
  profile: "OSI-SW-1"
  level: "OSI-CL2"
  test_id: "SW-HEARTBEAT-TIMEOUT"
  requirement_ids:
    - "OSI-SW-005"
  result: "PASS"
  evidence:
    - "heartbeat-loss.log"
    - "state-transition.csv"
  configuration:
    software: "0.2.0"
    environment: "simulation"
```

## 5. Conformance Statement

A conformance statement shall identify the implementation, OSI edition, declared profiles, achieved level, exclusions, deviations, test environment, and evidence locations.

## 6. Deviations

Each deviation shall include:

- The affected requirement identifier
- The reason for the deviation
- The operational impact
- The compensating control
- Approval and review status
