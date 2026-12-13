# Servicing Operations Interface

**Part:** OSI-OPS-1

**Edition:** 0.10.0
**Status:** Draft

## 1. Scope

This part defines cross-interface operational phases and coordination states for rendezvous, proximity operations, capture, servicing, and separation. It does not prescribe a guidance, navigation, and control (GNC) algorithm, trajectory, sensor suite, or numerical approach limit.

Mission-specific flight rules, keep-out zones, approach corridors, collision avoidance, and abort criteria are subject to `OSI-OPS-004` and `OSI-OPS-007` and require mission safety authority approval. This profile does not authorize proximity operations.

## 2. Roles and Authority

The role and authority definitions in this section elaborate `OSI-OPS-001`, `OSI-OPS-002`, `OSI-OPS-006`, and `OSI-OPS-007`. The mission interface control document identifies the servicing client, target, mission authority, command authority, abort authority, and communication paths. For each phase, it identifies which actor has authority to initiate, inhibit, continue, and abort the operation.

## 3. Operational Phases

| State | Entry condition | Required exit decision |
|---|---|---|
| `PREPARE` | Mission authorization is active | Proceed to rendezvous or remain inhibited |
| `RENDEZVOUS` | Approach authorization and navigation solution are valid | Hold, continue, or retreat |
| `PROXIMITY` | Approved proximity-operation criteria are met | Hold point, approach, retreat, or abort |
| `HOLD_POINT` | Vehicle is within an approved hold region | Explicit authorization before approach |
| `APPROACH` | Target-relative state is within approved approach criteria | Capture attempt, retreat, or abort |
| `CAPTURE` | Capture sequence has been authorized | Verify capture or execute contingency |
| `MATED` | Mechanical mate is confirmed | Begin servicing, remain mated, or separate |
| `SERVICING` | Service activity has been authorized | Complete, safe, or abort activity |
| `SEPARATION` | Separation sequence and release authority are valid | Confirm clear separation or contingency |
| `RETREAT` | Retreat maneuver is authorized or required | Reach approved safe separation |
| `ABORT` | Abort criterion has been met or authority invoked | Reach mission-defined safe disposition |
| `SAFE` | A safe disposition has been confirmed | Remain safe until explicit reauthorization |

The transition prohibition is part of `OSI-OPS-001`.

## 4. Operational Requirements

- `OSI-OPS-001`: Each mission SHALL define an approved operational state machine using this part's phases or document equivalent states and their mapping.
- `OSI-OPS-002`: Each transition SHALL specify its entry conditions, authorizing role, required evidence, timeout, and failure response.
- `OSI-OPS-003`: The mission SHALL define navigation validity criteria and uncertainty limits for every phase in which relative motion is permitted.
- `OSI-OPS-004`: The mission SHALL define hold points and retreat/abort boundaries before proximity operations begin.
- `OSI-OPS-005`: Approach SHALL be inhibited when required navigation, communication, target-state, or authorization inputs are invalid or stale.
- `OSI-OPS-006`: Command authority and abort authority SHALL be separately identified; an abort command SHALL NOT depend solely on the servicing data interface.
- `OSI-OPS-007`: The mission SHALL define collision-avoidance maneuver authority, decision latency, required resources, and communication-loss behavior.
- `OSI-OPS-008`: Capture SHALL NOT be declared until the mechanical mate criteria and independent confirmation evidence defined by the mechanical profile are satisfied.
- `OSI-OPS-009`: Load transfer or power transfer SHALL NOT begin until the applicable mechanical and electrical interlocks report valid states.
- `OSI-OPS-010`: Servicing actions SHALL be inhibited unless the required target state, interface state, and mission authorization are confirmed.
- `OSI-OPS-011`: Separation SHALL require a declared release authority, a completed pre-release checklist, and confirmation that no prohibited energy or data path remains.
- `OSI-OPS-012`: The mission SHALL define a safe response for loss of navigation, loss of command, loss of telemetry, target anomaly, and unexpected relative motion for each phase.
- `OSI-OPS-013`: Abort logic SHALL NOT depend on the same single sensor, command path, or software function whose failure initiates the abort.
- `OSI-OPS-014`: Operational state, authorization, relative-motion status, mate state, and active fault state SHALL be recorded with a common time basis or a declared time-correlation error.
- `OSI-OPS-015`: A transition to `SAFE` SHALL identify which mechanisms, electrical circuits, propulsion functions, and communication links remain enabled.
- `OSI-OPS-016`: The mission SHALL define a contingency plan for incomplete capture, partial mate, unexpected release, and failure to achieve separation.
- `OSI-OPS-017`: An autonomous transition SHALL be bounded by an approved mission rule and SHALL be reported to the other vehicle when communications permit.
- `OSI-OPS-018`: Before operations, the mission SHALL verify that interface-specific operational limits are consistent across both vehicles' controlled interface documents.

## 5. Operational Interface Record

```yaml
osi_operations:
  profile: "OSI-OPS-1"
  osi_edition: "0.10.0"
  mission_id: "TBD"
  command_authority: "TBD"
  abort_authority: "TBD"
  state_machine_document: "TBD"
  navigation_validity_document: "TBD"
  hold_points_document: "TBD"
  collision_avoidance_plan: "TBD"
  communication_loss_rules: "TBD"
  separation_authority: "TBD"
```

`TBD` entries MUST be replaced with controlled document identifiers and approved values before operational use. The record is a template, not an authorization to operate.
