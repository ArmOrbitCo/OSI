# OSI Core Electrical Profile

**Profile:** OSI-ELEC-CORE-1 | **Edition:** 0.10.0 | **Status:** Draft

## 1. Purpose

This profile defines OSI's initial electrical service class: data connectivity plus low-voltage auxiliary power, with the connector, pin assignment, voltage, current, and protection ratings controlled by a bilateral ICD.

The term **low-voltage** is not yet assigned a universal numeric ceiling in OSI. Until that boundary is approved through technical review, each implementation shall declare its operating and fault limits; the profile shall not be used to assume a safe voltage class.

## 2. Required Service Functions

The interface supports:

- data link connectivity as defined by a selected software transport binding;
- auxiliary power for declared servicing-interface loads;
- a de-energized default state and controlled power enable;
- mate detection, isolation/protection checks, and positive state reporting;
- electrical fault reporting and controlled disable.

This profile does not define propulsion power, battery charging, high-power payload service, fluid transfer, or a universal connector. Such services require separately reviewed profiles.

## 3. State and Pin Assignment

The `DEENERGIZED`, `MATE_CHECK`, `ISOLATION_CHECK`, `STANDBY`, `ENABLED`, and `FAULT` states follow OSI-ELEC-1. The ICD provides the exact pin map and contact sequencing. Data contacts and power contacts shall be distinguishable in the record; unused contacts shall be explicitly marked.

## 4. Requirements

- `OSI-ELEC-021`: A conforming implementation SHALL declare OSI-ELEC-CORE-1 and SHALL support both data service and auxiliary-power service.
- `OSI-ELEC-022`: The ICD SHALL identify the voltage class boundary selected for the mission; until OSI approves a common numeric boundary, the implementation SHALL NOT claim numeric low-voltage interoperability from this profile alone.
- `OSI-ELEC-023`: The ICD SHALL define connector family, keying, contact numbering, pin assignment, signal direction, contact sequencing, and mating-cycle limits.
- `OSI-ELEC-024`: Auxiliary-power records SHALL state nominal and allowable voltage, current limit, inrush, ripple/noise, transient, fault, grounding, isolation, and discharge limits.
- `OSI-ELEC-025`: Power SHALL remain de-energized during approach and initial contact and SHALL only be enabled after mate, isolation, and authorization checks pass.
- `OSI-ELEC-026`: Data connectivity SHALL be available without enabling auxiliary power where the electrical design supports independent data contacts.
- `OSI-ELEC-027`: The ICD SHALL identify the loads powered by the auxiliary service and their startup, steady-state, and fault demand.
- `OSI-ELEC-028`: The interface SHALL report power state, measured voltage/current where instrumented, protection status, and any reason that enablement is inhibited.
- `OSI-ELEC-029`: Loss of mate, isolation, or control validity SHALL disable auxiliary power according to the mission-approved safe response.
- `OSI-ELEC-030`: Compatibility verification SHALL cover pin-map agreement, polarity, contact sequencing, protection thresholds, isolation, and load behavior.

## 5. Electrical Core Record

```yaml
osi_electrical_core:
  profile: "OSI-ELEC-CORE-1"
  revision: "A"
  connector: "controlled-ICD-reference"
  pin_map: "controlled-ICD-reference"
  low_voltage_boundary: "mission-interface-document-reference"
  auxiliary_power_limits: "controlled-ICD-reference"
  loads: "controlled-load-list-reference"
  data_binding: "OSI-ETH-TCP-1"
  grounding_and_isolation: "controlled-ICD-reference"
  fault_response: "controlled-procedure-reference"
```

The example is not an electrical rating or a pinout.
