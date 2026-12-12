# Software Interface

**Part:** OSI-SW-1

**Edition:** 0.1.0
**Status:** Draft baseline

## 1. Scope

This part defines a transport-independent command and status interface for discovering, controlling, and monitoring an OSI servicing interface.

## 2. Message Envelope

Every OSI software message shall contain the following fields:

| Field | Type | Requirement |
|---|---|---|
| `osi_version` | string | OSI edition, for example `0.1.0` |
| `profile` | string | Interface profile identifier |
| `message_id` | string | Unique message identifier |
| `timestamp` | string | ISO 8601 timestamp |
| `source` | string | Sender identifier |
| `type` | string | Message type |
| `sequence` | integer | Monotonically increasing sender sequence |
| `payload` | object | Message-specific data |

## 3. Mandatory Message Types

| Type | Direction | Purpose |
|---|---|---|
| `HELLO` | Both | Capability and version exchange |
| `STATE_REQUEST` | Client to spacecraft | Request the current interface state |
| `STATE_REPORT` | Both | Report interface, health, and readiness state |
| `COMMAND` | Client to spacecraft | Request an authorized interface operation |
| `COMMAND_ACK` | Receiver | Accept or reject a command |
| `FAULT_REPORT` | Both | Report a detected fault |
| `HEARTBEAT` | Both | Confirm communication liveness |
| `GOODBYE` | Both | Notify an orderly interface shutdown |

## 4. Mandatory State Model

```text
UNKNOWN -> DISCOVERING -> INCOMPATIBLE
    |           |
    +------> IDENTIFIED -> READY -> ACTIVE
                              |
                              +-> FAULT
                              +-> SAFE
```

- `UNKNOWN` indicates that the interface has not been identified.
- `INCOMPATIBLE` indicates that no usable shared profile was found.
- `IDENTIFIED` indicates successful profile and capability discovery.
- `READY` indicates that the interface is safe and available.
- `ACTIVE` indicates that a servicing operation is in progress.
- `FAULT` indicates that one or more interface faults are active.
- `SAFE` indicates that the interface has reached a controlled safe state.

## 5. Command Rules

- `OSI-SW-001`: A receiver shall validate the OSI edition and profile before processing a command.
- `OSI-SW-002`: A command shall include a unique request identifier and the expected interface state.
- `OSI-SW-003`: A receiver shall return `ACCEPTED`, `REJECTED`, or `EXECUTING`.
- `OSI-SW-004`: State-changing commands shall be idempotent or provide a conflict response.
- `OSI-SW-005`: A heartbeat timeout shall place the interface into `SAFE` unless the mission profile requires a faster transition.
- `OSI-SW-006`: Fault information shall include a fault identifier, severity, source, and timestamp.
- `OSI-SW-007`: Repeated or stale commands shall not cause a second physical actuation.

## 6. Example Command

```json
{
  "osi_version": "0.1.0",
  "profile": "OSI-SW-1",
  "message_id": "01JEXAMPLE",
  "timestamp": "2026-12-12T18:38:01Z",
  "source": "servicing-client",
  "type": "COMMAND",
  "sequence": 42,
  "payload": {
    "request_id": "service-ready-42",
    "command": "SET_STATE",
    "expected_state": "READY",
    "parameters": {}
  }
}
```
