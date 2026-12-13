# Software Interface

**Part:** OSI-SW-1

**Edition:** 0.10.0
**Status:** Draft

## 1. Scope

This part defines the application-layer message model for discovering, controlling, and monitoring OSI interfaces. It does not select a wire encoding, physical transport, link budget, or cryptographic algorithm. A separately controlled transport binding SHALL define framing, maximum message size, timing, error detection, and link-specific behavior.

## 2. Message Envelope

Every OSI software message SHALL contain the following fields. A transport binding SHALL define exact encoding, character representation, numeric range, and canonicalization rules.

The envelope obligations are assigned to `OSI-SW-001`, `OSI-SW-002`, `OSI-SW-009`, `OSI-SW-016`, `OSI-SW-022`, `OSI-SW-023`, and `OSI-SW-024`.

| Field | Type | Requirement |
|---|---|---|
| `osi_version` | string | Exact OSI edition identifier |
| `profile` | string | Applicable software profile identifier |
| `message_id` | string | Identifier unique within the sender's retention window |
| `timestamp` | string | UTC timestamp and declared time quality |
| `source` | string | Identifier of the sending endpoint |
| `destination` | string | Intended receiving endpoint or declared broadcast value |
| `type` | string | Registered OSI message type |
| `sequence` | integer | Per-source monotonic sequence within a declared session |
| `session_id` | string | Session identifier or declared `NONE` before session establishment |
| `payload` | object | Message-type-specific content |
| `extensions` | object | Optional authority-scoped extension values |

Message rejection and extension handling elaborate `OSI-SW-001`, `OSI-SW-013`, `OSI-SW-016`, and `OSI-SW-024`–`OSI-SW-026`. The receiver rejects messages that are malformed, exceed binding limits, contain an unknown root field, or fail version/profile validation.

## 3. Mandatory Message Types

| Type | Direction | Purpose |
|---|---|---|
| `HELLO` | Both | Exchange endpoint identity, edition, profiles, and capabilities |
| `HELLO_ACK` | Receiver | Accept or reject a proposed session and state the selected profile |
| `STATE_REQUEST` | Either endpoint | Request the current interface state |
| `STATE_REPORT` | Either endpoint | Report state, health, readiness, and active faults |
| `COMMAND` | Authorized controller | Request an operation under stated preconditions |
| `COMMAND_ACK` | Command receiver | Report command lifecycle status and resulting state |
| `COMMAND_CANCEL` | Authorized controller | Request cancellation of a specific command transaction |
| `COMMAND_STATUS_REQUEST` | Either endpoint | Query a command transaction by request identifier |
| `COMMAND_STATUS_REPORT` | Command receiver | Return retained command transaction status |
| `FAULT_REPORT` | Either endpoint | Report a detected fault and protective response |
| `HEARTBEAT` | Both | Report communication liveness and session sequence |
| `GOODBYE` | Either endpoint | End a session without implying physical separation or safe power state |

## 4. Interface State Model

```text
UNKNOWN -> DISCOVERING -> INCOMPATIBLE
                       -> IDENTIFIED -> READY -> ACTIVE
                                          |         |
                                          +-------> FAULT
                                          +-------> SAFE
                                      FAULT -> SAFE (after protective action)
```

`SAFE` is a mission-defined disposition, not a single universal hardware condition. The `SAFE` behavior is specified by `OSI-SW-005`, `OSI-SW-010`, and `OSI-SW-012`. Transitions are driven by validated events or commands and reported in `STATE_REPORT`.

## 5. Command Rules

- `OSI-SW-001`: A receiver SHALL validate the OSI edition and profile before processing a command.
- `OSI-SW-002`: A command SHALL include a unique request identifier and the expected interface state.
- `OSI-SW-003`: A receiver SHALL return `ACCEPTED`, `REJECTED`, or `EXECUTING`.
- `OSI-SW-004`: State-changing commands SHALL be idempotent or provide a conflict response.
- `OSI-SW-005`: A heartbeat timeout SHALL place the interface into `SAFE` unless the mission profile requires a faster transition.
- `OSI-SW-006`: Fault information SHALL include a fault identifier, severity, source, and timestamp.
- `OSI-SW-007`: Repeated or stale commands SHALL NOT cause a second physical actuation.
- `OSI-SW-008`: Interface commands SHALL include authorization, expected state, and operational timeout information.
- `OSI-SW-009`: The receiver SHALL validate command provenance and sequence integrity before a state-changing action.
- `OSI-SW-010`: A heartbeat or watchdog SHALL cover only communication liveness and SHALL NOT replace independent safety interlocks.
- `OSI-SW-011`: Each state transition SHALL generate or publish auditable evidence containing source, time, sequence, and outcome.
- `OSI-SW-012`: Telemetry SHALL identify interface mate state, command authorization, fault state, and safe-state status.
- `OSI-SW-013`: The implementation SHALL define behavior for stale, duplicate, out-of-order, malformed, replayed, or unsupported messages.
- `OSI-SW-014`: Fault recovery SHALL require explicit confirmation except for actions specifically defined as fail-safe.
- `OSI-SW-015`: Software configuration and protocol versions SHALL be reportable for verification and anomaly correlation.
- `OSI-SW-016`: The transport binding SHALL define message framing, serialization, maximum sizes, error detection, timeout behavior, and session establishment.
- `OSI-SW-017`: `HELLO` and `HELLO_ACK` SHALL negotiate a mutually supported profile before any state-changing command is accepted.
- `OSI-SW-018`: `COMMAND` SHALL identify the requested operation, request identifier, expected current state, authorization context, expiry or timeout, and required parameters.
- `OSI-SW-019`: `COMMAND_ACK` SHALL distinguish `ACCEPTED`, `REJECTED`, `EXECUTING`, `COMPLETED`, `FAILED`, `CANCEL_PENDING`, `CANCELLED`, `EXPIRED`, and `UNKNOWN`, and SHALL correlate the disposition to the request identifier.
- `OSI-SW-020`: Each command type SHALL define whether it is idempotent, its allowed source states, target states, completion criteria, timeout, and failure response.
- `OSI-SW-021`: Each implementation SHALL enforce an agreed message-authentication and integrity mechanism for state-changing commands; the binding SHALL define credential provisioning, rotation, revocation, and failure behavior without exposing secret material in messages or logs.
- `OSI-SW-022`: Receivers SHALL detect and reject replayed commands using authenticated session context, sequence state, or an equivalent documented mechanism.
- `OSI-SW-023`: Timestamp interpretation, clock source, accuracy, validity interval, and behavior when time quality is insufficient SHALL be defined by the binding.
- `OSI-SW-024`: Endpoint identifiers, message types, fault codes, extensions, and profile negotiation values SHALL use controlled registries or be explicitly scoped to a bilateral ICD.
- `OSI-SW-025`: The envelope SHALL support an OPTIONAL `extensions` object whose keys are authority-scoped identifiers and whose values contain a `critical` flag and an extension `value`.
- `OSI-SW-026`: A receiver SHALL ignore an unknown non-critical extension and reject an unknown critical extension before processing the message's operation.
- `OSI-SW-027`: Command processing SHALL implement the transaction lifecycle and retry rules in [Command Lifecycle](command-lifecycle.md).
- `OSI-SW-028`: `COMMAND_CANCEL` SHALL refer to an existing `request_id` and SHALL be authorized against the current interface state.
- `OSI-SW-029`: Command status requests SHALL be read-only and reports SHALL correlate to the original `request_id`.
- `OSI-SW-030`: A sender SHALL NOT infer non-execution from a transport timeout or missing acknowledgement.

## 6. Fault Model

Fault-report content and lifecycle elaborate `OSI-SW-006`, `OSI-SW-011`, `OSI-SW-013`, and `OSI-SW-024`. A fault report includes a stable fault code, severity, source subsystem, detection time, current interface state, protective action taken, and whether operator or mission-authority action is required. Fault-code meanings remain stable within a major OSI edition. An implementation does not report a fault as cleared until the defined clear criteria are satisfied.

## 7. Example Message

The following is illustrative only; actual field encoding and authentication are defined by the selected transport binding:

```json
{
  "osi_version": "0.10.0",
  "profile": "OSI-SW-1",
  "message_id": "example-message-42",
  "timestamp": "2026-12-12T18:38:01Z",
  "source": "example-authority/servicing-client/service-endpoint",
  "destination": "example-authority/serviced-vehicle/service-endpoint",
  "type": "COMMAND",
  "sequence": 42,
  "session_id": "example-session",
  "payload": {
    "request_id": "example-request-42",
    "operation": "REQUEST_READY",
    "expected_state": "READY",
    "expires_at": "2026-12-12T18:39:01Z",
    "parameters": {}
  }
}
```

Every registered message type has a type-specific payload contract in the
[message schema](../../schemas/osi-message.schema.json), with one valid
illustrative record per type in
[`examples/osi-message-examples.json`](../../examples/osi-message-examples.json).
The deterministic application-layer exchange can be run with
`python test-harness/reference_exchange.py`; it does not implement TLS or
hardware actuation.
