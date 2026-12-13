# Electrical Interface

**Part:** OSI-ELEC-1

**Edition:** 0.10.0
**Status:** Draft

## 1. Scope

This part defines electrical interface description, power-transfer sequencing, signal assignment, grounding, protection, and verification requirements. It does not prescribe a universal connector, pin assignment, voltage, current, data rate, or isolation threshold. Mission-specific numeric limits are controlled in the interface record and ICD as required by `OSI-ELEC-004`, `OSI-ELEC-014`, and `OSI-ELEC-016`.

## 2. Interface Classes

| Class | Requirement |
|---|---|
| `DATA_ONLY` | Defined data signals MAY be exchanged; intentional power transfer is prohibited |
| `POWER_ONLY` | Controlled power transfer MAY occur; OSI data exchange is not required |
| `DATA_AND_POWER` | Defined data and controlled power transfer are supported |
| `NO_ELECTRICAL_SERVICE` | The physical interface provides no electrical connection or power transfer |

The class describes supported capability, not a mating state. Mate detection and electrical enablement are defined separately under `OSI-ELEC-006`, `OSI-ELEC-010`, and `OSI-ELEC-017`.

## 3. Mandatory Requirements

- `OSI-ELEC-001`: The interface SHALL declare whether it is `DATA_ONLY`, `POWER_ONLY`, `DATA_AND_POWER`, or `NO_ELECTRICAL_SERVICE`.
- `OSI-ELEC-002`: Every electrical contact SHALL have a documented function and current direction.
- `OSI-ELEC-003`: Pin, connector, and harness mappings SHALL be published before integration.
- `OSI-ELEC-004`: Nominal voltage, allowable voltage range, nominal current, and fault current SHALL be declared.
- `OSI-ELEC-005`: Ground topology SHALL identify chassis ground, signal ground, and isolated ground domains.
- `OSI-ELEC-006`: Power transfer SHALL remain inactive until a valid mate and isolation check is completed.
- `OSI-ELEC-007`: Overcurrent, overvoltage, undervoltage, reverse-polarity, and thermal faults SHALL be detectable or protected.
- `OSI-ELEC-008`: The interface SHALL prevent unintended high-energy transfer during engagement or disengagement.
- `OSI-ELEC-009`: Electrical hazards SHALL be identified in the interface safety analysis.
- `OSI-ELEC-010`: The interface SHALL define a loss of mate, loss of isolation, and loss of communication response.
- `OSI-ELEC-011`: Stored energy SHALL be isolated or discharged within a documented safe interval after fault detection.
- `OSI-ELEC-012`: Electrical state transitions SHALL require either an authorized command and verified feedback or an independently authorized safe action.
- `OSI-ELEC-013`: A protection device SHALL NOT be defeated solely to enable servicing operation.
- `OSI-ELEC-014`: The interface SHALL declare touch voltage, touch current, insulation, creepage, and environmental constraints as applicable.
- `OSI-ELEC-015`: The interface definition SHALL identify every contact, shield, return, chassis bond, unused pin, and signal direction using a controlled pin map.
- `OSI-ELEC-016`: The interface definition SHALL specify operating, transient, fault, and de-energized limits, including source/sink direction, tolerance, duration, and measurement reference.
- `OSI-ELEC-017`: Where power is transferred, the interface SHALL define mate detection, pre-charge or inrush control where needed, enable interlocks, current limiting, disconnect conditions, and discharge behavior.
- `OSI-ELEC-018`: Where data signals are present, the interface definition SHALL specify the electrical layer, signaling mode, signal levels, timing, termination, isolation, and connector contact assignments.
- `OSI-ELEC-019`: The design SHALL evaluate conducted and radiated emissions, susceptibility, crosstalk, grounding, and bonding for all declared operating modes.
- `OSI-ELEC-020`: A loss of mate, protection trip, or invalid electrical state SHALL transition to a declared safe electrical state and SHALL NOT automatically re-energize without the defined authorization and checks.

## 4. Power State Model

The following state definitions elaborate `OSI-ELEC-006`, `OSI-ELEC-010`–`OSI-ELEC-012`, `OSI-ELEC-017`, and `OSI-ELEC-020`.

```text
DEENERGIZED -> MATE_CHECK -> ISOLATION_CHECK -> STANDBY -> ENABLED
      ^                |               |         |          |
      |                +---------------+---------+------> FAULT
      +<------------------ DISABLE / SAFE -------------------+
```

- `DEENERGIZED`: no intentional power transfer; residual energy SHALL remain within the declared safe limits.
- `MATE_CHECK`: validate mechanical mate indication and contact state without enabling service power.
- `ISOLATION_CHECK`: validate required isolation and protection status.
- `STANDBY`: permit only declared monitoring functions; service power is disabled.
- `ENABLED`: power transfer is active within the declared operating envelope.
- `FAULT`: the required protective action is active; recovery requires defined authorization and revalidation.

A `DATA_ONLY` interface SHALL NOT enter `ENABLED` for power transfer. An interface without power service SHALL declare the power-state machine `NOT_APPLICABLE`.

## 5. Required Interface Record

An interface record SHALL contain the following information or an explicit `NOT_APPLICABLE` value with rationale. A null, `TBD`, or omitted safety-relevant value is incomplete:

```yaml
osi_electrical:
  interface_id: "example-electrical-interface"
  osi_edition: "0.10.0"
  profile: "OSI-ELEC-1"
  revision: "A"
  class: "DATA_AND_POWER"
  connector: "controlled-drawing-reference"
  pin_map: "controlled-pin-map-reference"
  power:
    source_sink_direction: "controlled-ICD-reference"
    nominal_voltage_v: "controlled-ICD-reference"
    operating_range_v: "controlled-ICD-reference"
    max_current_a: "controlled-ICD-reference"
    fault_limits: "controlled-protection-document-reference"
    inrush_and_transient_limits: "controlled-ICD-reference"
    enable_and_disconnect_sequence: "controlled-procedure-reference"
    discharge_time_and_limit: "controlled-ICD-reference"
  data:
    physical_layer: "controlled-ICD-reference"
    signals_and_rates: "controlled-pin-map-reference"
  grounding_and_isolation: "controlled-grounding-document-reference"
  environmental_limits: "controlled-environment-document-reference"
  fault_response: "controlled-fault-response-reference"
```

The example is informative and supplies no design values.
