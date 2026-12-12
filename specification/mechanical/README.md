# Mechanical Interface

**Part:** OSI-MECH-1

**Edition:** 0.2.0
**Status:** Draft baseline

## 1. Scope

This part defines the minimum mechanical attributes used to identify, align, attach, and safely isolate a servicing client from a compatible spacecraft.

## 2. Coordinate and Datum Model

The servicing interface shall define a right-handed coordinate system centered at a declared interface origin.

- `X` shall describe the primary engagement axis.
- `Y` shall describe the first lateral axis.
- `Z` shall complete the right-handed axis set.
- The interface origin and primary datum shall be traceable to a physical feature.
- The positive engagement direction shall be documented for each physical interface type.

Implementations shall publish a tolerance report for every interface datum.

## 3. Interface Classes

| Class | Intended Use |
|---|---|
| `PASSIVE` | Receiver and alignment features mounted on the spacecraft |
| `ACTIVE` | Capture or engagement features provided by the servicing client |
| `COUPLED` | Mechanically joined client and spacecraft interface |
| `ISOLATED` | Interface that maintains separation until intentional engagement |

This edition does not mandate a single connector geometry. A conforming interface shall declare its class and all dimensions necessary for engagement.

## 4. Mandatory Requirements

- `OSI-MECH-001`: The interface shall provide a unique identifier and edition.
- `OSI-MECH-002`: The coordinate frame shall be documented from a traceable physical datum.
- `OSI-MECH-003`: The positive engagement direction shall be identified.
- `OSI-MECH-004`: The alignment and capture envelope shall be defined independently from structural load limits.
- `OSI-MECH-005`: Keep-out volumes shall be specified for every moving interface element.
- `OSI-MECH-006`: Structural attachment interfaces shall declare load directions and allowable load conditions.
- `OSI-MECH-007`: A mechanical interface shall include a documented disengagement method.
- `OSI-MECH-008`: Mating features shall expose no uncontrolled sharp edges within the published engagement envelope.
- `OSI-MECH-009`: Interface materials shall declare outgassing or contamination constraints where flight hardware is affected.
- `OSI-MECH-010`: The capture and approach envelope shall define approach direction, entry volume, permitted motion, and abort boundary.
- `OSI-MECH-011`: Relative motion shall not cause collision within a published keep-out volume before structural capture is confirmed.
- `OSI-MECH-012`: Capture confirmation shall require independent evidence from position, state, or mechanism indications.
- `OSI-MECH-013`: Structural loads shall be constrained against maximum predicted relative mass, inertia, velocity, and control uncertainty.
- `OSI-MECH-014`: The interface shall provide a controlled separation sequence that does not release uncontrolled debris or stored energy.
- `OSI-MECH-015`: The interface shall define a passive state that does not require spacecraft power or command continuity.

## 5. Required Interface Record

An interface definition shall include:

```yaml
osi_mechanical:
  interface_id: "example-mechanical-interface"
  osi_edition: "0.2.0"
  profile: "OSI-MECH-1"
  class: "PASSIVE"
  datum: "example-primary-datum"
  engagement_axis: "+X"
  dimensions:
    unit: "mm"
  loads:
    unit: "N"
  keep_out_volumes: []
  disengagement: "TBD"
```

The `TBD` values are not usable for conformance.
