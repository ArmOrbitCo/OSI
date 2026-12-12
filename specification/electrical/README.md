# Electrical Interface

**Part:** OSI-ELEC-1

**Edition:** 0.2.0
**Status:** Draft baseline

## 1. Scope

This part defines the minimum electrical signaling, power, grounding, and isolation characteristics needed to exchange power or data across an OSI interface.

## 2. Interface Classes

| Class | Requirement |
|---|---|
| `DATA_ONLY` | Data transport is permitted; power transfer is not permitted |
| `POWER_ONLY` | Power transfer is permitted; data transport is not required |
| `DATA_AND_POWER` | Data and power may be transferred under defined controls |
| `PASSIVE` | No electrical connection is established until engagement is detected |

## 3. Mandatory Requirements

- `OSI-ELEC-001`: The interface shall declare whether it is `DATA_ONLY`, `POWER_ONLY`, `DATA_AND_POWER`, or `PASSIVE`.
- `OSI-ELEC-002`: Every electrical contact shall have a documented function and current direction.
- `OSI-ELEC-003`: Pin, connector, and harness mappings shall be published before integration.
- `OSI-ELEC-004`: Nominal voltage, allowable voltage range, nominal current, and fault current shall be declared.
- `OSI-ELEC-005`: Ground topology shall identify chassis ground, signal ground, and isolated ground domains.
- `OSI-ELEC-006`: Power transfer shall remain inactive until a valid mate and isolation check is completed.
- `OSI-ELEC-007`: Overcurrent, overvoltage, undervoltage, reverse-polarity, and thermal faults shall be detectable or protected.
- `OSI-ELEC-008`: The interface shall prevent unintended high-energy transfer during engagement or disengagement.
- `OSI-ELEC-009`: Electrical hazards shall be identified in the interface safety analysis.
- `OSI-ELEC-010`: The interface shall define a loss of mate, loss of isolation, and loss of communication response.
- `OSI-ELEC-011`: Stored energy shall be isolated or discharged within a documented safe interval after fault detection.
- `OSI-ELEC-012`: Electrical state transitions shall require either an authorized command and verified feedback or an independently authorized safe action.
- `OSI-ELEC-013`: A protection device shall not be defeated solely to enable servicing operation.
- `OSI-ELEC-014`: The interface shall declare touch voltage, touch current, insulation, creepage, and environmental constraints as applicable.

## 4. Power State Model

```text
DEENERGIZED -> ISOLATION_CHECK -> STANDBY -> ENABLED -> FAULT
    ^                                      |
    +--------------- DISABLE <-------------+
```

- `DEENERGIZED` shall expose no controlled power above the published low-energy limit.
- `ISOLATION_CHECK` shall verify isolation, fault state, and mate state.
- `STANDBY` shall permit monitoring but shall not enable power transfer.
- `ENABLED` shall indicate that power transfer has been deliberately commanded.
- `FAULT` shall require a safe, non-automatic recovery sequence.

## 5. Required Interface Record

```yaml
osi_electrical:
  interface_id: "example-electrical-interface"
  osi_edition: "0.2.0"
  profile: "OSI-ELEC-1"
  class: "DATA_AND_POWER"
  nominal_voltage_v: null
  voltage_range_v: null
  nominal_current_a: null
  fault_current_a: null
  ground_topology: "TBD"
  isolation_required: true
  mating_detect: "TBD"
```
