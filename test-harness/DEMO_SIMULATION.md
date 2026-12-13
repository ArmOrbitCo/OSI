# OSI Demo and Simulation Guide

The demo simulator provides repeatable, event-driven software-interface
walk-throughs for development, reviews, training, and tabletop demonstrations.
It models registered interface state machines, command transaction behavior,
virtual message delivery/loss, and synthetic telemetry.

## Important limits

The simulator is **not** a flight dynamics simulator, hardware digital twin,
GNC implementation, safety analysis, qualification environment, or operational
authorization. It has no sockets, external services, physical actuators, or
real sensor inputs. Scenario values are synthetic examples only. Do not copy
them into mission procedures, limits, or flight software.

The engine intentionally separates reusable software behavior from mission
models:

- Registry-backed state machines define allowed named transitions.
- Command scenarios exercise the reference request ledger, including
  deduplication, expiry, cancellation, and ambiguous acknowledgements.
- Event delivery controls model request loss and response loss without
  pretending a timeout stops receiver-side execution.
- Telemetry is tagged with `SIMULATED` time quality and scenario configuration.
- Mission-specific numeric limits are not inferred or supplied by the engine.

## Run a demo

Install the harness dependencies from the repository root:

```sh
python -m pip install -r test-harness/requirements.txt
python test-harness/demo_simulator.py list
python test-harness/demo_simulator.py lost-ack-retry-cancel \
  --output /tmp/osi-demo.json
python test-harness/render_simulation.py /tmp/osi-demo.json \
  --output /tmp/osi-demo.html
```

Open the generated HTML file in a browser. Reports are deterministic JSON and
include ordered virtual timestamps, each action result, machine states,
command-ledger status, telemetry, and final expectation checks. A failed
expectation gives a non-zero process exit status.

## Included scenarios

| Scenario | Demonstrates |
|---|---|
| `nominal-grapple-service` | Discovery, command lifecycle, capture/lock, power sequencing, release, and retreat |
| `lost-ack-retry-cancel` | Dropped request, same-ID retry, response loss while executing, cancellation pending, status reconciliation |
| `insufficient-capture-evidence` | Guarded transition rejection and no advancement on insufficient indications |
| `power-protection-trip` | Electrical state progression, injected protection fault, and deenergized disposition |
| `profile-negotiation-rejected` | Discovery failure prevents transition to identified/ready states |

These are illustrative software scenarios, not a complete mission timeline.
The grapple, electrical, and software state machines are shown together for
demonstration; their composition does not establish physical interlocks or
mission-safe timing.

## Author a scenario

Edit [`demo-scenarios.json`](demo-scenarios.json). Each action can advance
virtual time and optionally assert an expected result. The scenario schema is
[`osi-demo-scenario.schema.json`](../schemas/osi-demo-scenario.schema.json);
reports are checked against
[`osi-simulation-report.schema.json`](../schemas/osi-simulation-report.schema.json).

Use `transition` to apply an event from the controlled registry, `command` to
send a ledger request with explicit delivery flags, `command_transition` or
`cancel` to advance a transaction, and `telemetry` to emit a synthetic sample.
`assert_state` and `assert_command` make assumptions executable. Unknown state
transitions are reported as rejected without mutating state.

Example action:

```json
{
  "action": "command",
  "current_state": "STANDBY",
  "deliver_request": true,
  "deliver_response": false,
  "expected_status": "TIMEOUT",
  "request": {
    "request_id": "demo-001",
    "operation": "ENABLE_POWER",
    "expected_state": "STANDBY",
    "expires_at_ms": 10000,
    "authorization_context": "demo/operator",
    "parameters": {"maximum_current_a": 0.1}
  }
}
```

The synthetic parameter above exists only to exercise schema validation; it is
not an OSI rating or permissible hardware value.

## Path toward higher-fidelity simulation

When mission teams have approved models and interface values, separate adapters
can feed this event/report interface from software-in-the-loop, hardware-in-
the-loop, or validated physical models. Each adapter should record its source
revision, units, uncertainty, assumptions, and validation evidence. Keep those
models outside this reference harness until their owners and assurance
boundaries are explicit.
