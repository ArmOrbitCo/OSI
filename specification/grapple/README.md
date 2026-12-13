# OSI Grapple Interface

**Part:** OSI-GRP-1 | **Edition:** 0.10.0 | **Status:** Draft

## 1. Purpose and Boundary

OSI-GRP-1 defines a scalable, cooperative grapple interface between a servicing-client end effector and a serviced-vehicle target fixture. It standardizes interface roles, state semantics, required geometry and load data, and verification evidence. It does not impose one universal fixture size, load rating, robotic manipulator, or capture trajectory.

Each compatible interface is a declared **family and revision**. The client and target mate only when their family/revision records, geometry, capture envelope, and loads are mutually compatible.

## 2. Roles and Coordinate Frames

- **Client end effector:** The active mechanism that approaches, acquires, retains, and releases the target fixture.
- **Target fixture:** The serviced-vehicle feature intended to be acquired. It is passive unless the ICD explicitly declares powered sensing or actuation.
- **Target frame:** The controlled coordinate frame and datum set of the target fixture.
- **Tool frame:** The controlled coordinate frame of the client end effector.
- **Capture envelope:** The relative position and orientation region in which the end effector can acquire the target and reach a verified retention state.
- **Load envelope:** The declared force and moment limits for each grapple state and loading direction.

Both frames shall be right-handed, unit-declared, and transformable to their respective vehicle frames. The ICD defines the transformations and numerical limits for the selected family/revision.

## 3. Grapple State Model

```text
APPROACH -> CONTACT -> CAPTURED -> LOCKED -> LOAD_TRANSFER
     |          |          |          |             |
     +--------> RETREAT    +--------> FAULT <-------+
                              |
                              +-> RELEASE_READY -> RELEASING -> RELEASED
```

| State | Meaning |
|---|---|
| `APPROACH` | Relative motion is permitted only under mission authorization |
| `CONTACT` | Target contact is detected; structural retention is not established |
| `CAPTURED` | Retention features have acquired the target; load transfer is inhibited |
| `LOCKED` | Retention is independently confirmed and the declared locked envelope applies |
| `LOAD_TRANSFER` | Declared loads are intentionally transferred through the interface |
| `RELEASE_READY` | Release preconditions are confirmed and release is authorized |
| `RELEASING` | Retention is being intentionally disengaged |
| `RELEASED` | The target is no longer retained and separation confirmation is required |
| `RETREAT` | The end effector withdraws along an approved path |
| `FAULT` | An anomaly inhibits normal transition; mission contingency rules apply |

No command alone establishes `CAPTURED`, `LOCKED`, or `RELEASED`; the state requires the verification evidence defined by the ICD.

## 4. Requirements

- `OSI-GRP-001`: Each target/end-effector pair SHALL declare a grapple family identifier, revision, client/target role, and controlling ICD.
- `OSI-GRP-002`: The ICD SHALL define target and tool coordinate frames, datum realization, units, and vehicle-frame transformations.
- `OSI-GRP-003`: The ICD SHALL define all interface geometry, tolerances, material/contact surfaces, and configuration revisions needed to assess mate compatibility.
- `OSI-GRP-004`: The ICD SHALL define capture and release envelopes in relative position and attitude, including the method and uncertainty used to assess the envelope.
- `OSI-GRP-005`: The ICD SHALL define approach direction, keep-out volumes, contact surfaces, permitted approach velocities, and abort boundaries.
- `OSI-GRP-006`: The ICD SHALL define force and moment limits, sign convention, load combinations, duration, safety factors or equivalent basis, and verification evidence for every grapple state.
- `OSI-GRP-007`: A system SHALL distinguish `CONTACT`, `CAPTURED`, and `LOCKED`; it SHALL NOT infer a later state from an earlier indication or a command acknowledgement.
- `OSI-GRP-008`: Transition to `LOCKED` SHALL require independent evidence from at least two separately identified indications or one indication plus an approved independent verification method.
- `OSI-GRP-009`: Load transfer SHALL be inhibited until `LOCKED` is confirmed and the applicable load envelope is active.
- `OSI-GRP-010`: A client SHALL monitor or otherwise limit loads to the applicable state-dependent envelope and SHALL define response to limit exceedance.
- `OSI-GRP-011`: The target fixture SHALL remain mechanically retained without target-side power unless the ICD declares an active target mechanism and its safe-loss behavior.
- `OSI-GRP-012`: The design SHALL define capture behavior for loss of client power, communication, or actuator command at `CONTACT`, `CAPTURED`, `LOCKED`, and `LOAD_TRANSFER`.
- `OSI-GRP-013`: Release SHALL require an authorized command, `RELEASE_READY` preconditions, acceptable load state, and positive release confirmation.
- `OSI-GRP-014`: A failed or partial capture SHALL inhibit load transfer and provide a mission-approved retreat or contingency response.
- `OSI-GRP-015`: A release failure, unexpected release, or conflicting retention indication SHALL enter `FAULT` and inhibit normal servicing transitions.
- `OSI-GRP-016`: The ICD SHALL define prohibited target protrusions, keep-out zones, thermal/environmental constraints, contamination controls, and inspection criteria.
- `OSI-GRP-017`: The ICD SHALL define target-fixture wear, damage, contamination, and reject criteria before flight and after servicing.
- `OSI-GRP-018`: Every state transition and load-state change SHALL be recorded with time quality, source, indication evidence, and configuration identity.
- `OSI-GRP-019`: Release and retreat SHALL NOT produce an uncontrolled object, fragment, or stored-energy release.
- `OSI-GRP-020`: Client/target compatibility SHALL be checked against the exact family, revision, geometry record, and load envelope before an operation is authorized.

## 5. Family Interface Record

```yaml
osi_grapple:
  profile: "OSI-GRP-1"
  osi_edition: "0.10.0"
  family_id: "authority/family-name"
  revision: "A"
  role: "TARGET_FIXTURE"
  target_frame: "controlled-drawing-reference"
  mating_geometry: "controlled-model-reference"
  capture_and_release_envelopes: "controlled-ICD-reference"
  load_envelopes: "controlled-analysis-reference"
  state_indications: "controlled-ICD-reference"
  environment_and_cleanliness: "controlled-document-reference"
  inspection_and_reject_criteria: "controlled-procedure-reference"
```

`TBD` or missing safety-relevant values do not demonstrate conformance. The record identifies the information to exchange; it does not define a universal geometry.
