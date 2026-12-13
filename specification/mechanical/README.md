# Mechanical Interface

**Part:** OSI-MECH-1

**Edition:** 0.10.0
**Status:** Draft

## 1. Scope

This part defines mechanical interface description and verification requirements for approach, alignment, capture, load transfer, and controlled separation. It does not specify a universal grapple fixture, docking ring, connector geometry, or numeric load limit.

## 2. Coordinate and Datum Model

The following coordinate and datum conventions specify the obligations in `OSI-MECH-002`, `OSI-MECH-003`, and `OSI-MECH-016`.

- `+X` SHALL identify the declared primary engagement direction.
- `+Y` and `+Z` SHALL complete the right-handed coordinate frame.
- The origin, axes, units, and physical datum realization SHALL be shown in a controlled drawing or model.
- The definition SHALL state whether values refer to nominal, measured, or as-built geometry.

Position and orientation tolerances include the reference datum, method of measurement, confidence or tolerance convention, and applicable thermal or load condition.

## 3. Interface Classes and States

| Class | Intended Use |
|---|---|
| `PASSIVE` | Receiver and alignment features mounted on the spacecraft |
| `ACTIVE` | Capture or engagement features provided by the servicing client |
| `COUPLED` | Mechanically joined client and spacecraft interface |
| `ISOLATED` | Interface that maintains separation until intentional engagement |

The state names below elaborate `OSI-MECH-020`. An implementation declares its class and observable criteria for every supported state. The state model includes `UNMATED`, `CONTACT`, `CAPTURED`, `MATED`, `LOAD_TRANSFER`, `RELEASE_READY`, `SEPARATING`, and `FAULT`. A state is not inferred solely from an unverified command.

## 4. Mandatory Requirements

- `OSI-MECH-001`: The interface SHALL provide a unique identifier, edition, and interface class.
- `OSI-MECH-002`: The coordinate frame SHALL be documented from a traceable physical datum.
- `OSI-MECH-003`: The positive engagement direction SHALL be identified.
- `OSI-MECH-004`: The alignment and capture envelope SHALL be defined independently from structural load limits.
- `OSI-MECH-005`: Keep-out volumes SHALL be specified for every moving interface element.
- `OSI-MECH-006`: Structural attachment interfaces SHALL declare load directions and allowable load conditions.
- `OSI-MECH-007`: A mechanical interface SHALL include a documented disengagement method.
- `OSI-MECH-008`: Mating features SHALL expose no uncontrolled sharp edges within the published engagement envelope.
- `OSI-MECH-009`: Interface materials SHALL declare outgassing or contamination constraints where flight hardware is affected.
- `OSI-MECH-010`: The capture and approach envelope SHALL define approach direction, entry volume, permitted motion, and abort boundary.
- `OSI-MECH-011`: Relative motion SHALL NOT cause collision within a published keep-out volume before structural capture is confirmed.
- `OSI-MECH-012`: Capture confirmation SHALL require independent evidence from position, state, or mechanism indications.
- `OSI-MECH-013`: Structural loads SHALL be constrained against maximum predicted relative mass, inertia, velocity, and control uncertainty.
- `OSI-MECH-014`: The interface SHALL provide a controlled separation sequence that does not release uncontrolled debris or stored energy.
- `OSI-MECH-015`: The interface SHALL define a passive state that does not require spacecraft power or command continuity.
- `OSI-MECH-016`: The interface definition SHALL specify all mating geometry, datum dimensions, tolerances, units, and coordinate transformations needed to assess compatibility.
- `OSI-MECH-017`: The interface definition SHALL state the approach, alignment, capture, and release envelopes, including allowable relative position and attitude errors where applicable.
- `OSI-MECH-018`: Structural limits SHALL identify load and moment components, sign convention, limit/ultimate or equivalent basis, load combinations, and the analysis or test evidence establishing each limit.
- `OSI-MECH-019`: The interface definition SHALL specify applicable thermal, vacuum, radiation, contamination, lubrication, and material compatibility constraints.
- `OSI-MECH-020`: Every mechanically detectable state SHALL have defined indication, validity, and fault criteria, including disagreement behavior between indicators.
- `OSI-MECH-021`: The interface definition SHALL identify inspection features, acceptance criteria, wear limits, and any required post-mating inspection.

## 5. Required Interface Record

An interface record SHALL contain the following information or an explicit `NOT_APPLICABLE` value with rationale. A null, `TBD`, or omitted safety-relevant value is incomplete:

```yaml
osi_mechanical:
  interface_id: "example-mechanical-interface"
  osi_edition: "0.10.0"
  profile: "OSI-MECH-1"
  class: "PASSIVE"
  revision: "A"
  coordinate_frame:
    origin_datum: "controlled-drawing-reference"
    axes: "right-handed"
    engagement_axis: "+X"
    units: "mm"
    vehicle_frame_transform: "controlled-document-reference"
  mating_geometry: "controlled-drawing-or-model-reference"
  tolerances: "controlled-tolerance-report-reference"
  envelopes:
    approach: "controlled-document-reference"
    alignment: "controlled-document-reference"
    capture: "controlled-document-reference"
    keep_out: "controlled-document-reference"
    release: "controlled-document-reference"
  structural_limits: "controlled-load-report-reference"
  environment: "controlled-environment-document-reference"
  state_indications: "controlled-interface-document-reference"
  separation_sequence: "controlled-procedure-reference"
  inspection_acceptance: "controlled-procedure-reference"
```

The example is informative and supplies no design values. `TBD` values are not usable for conformance or operation.
