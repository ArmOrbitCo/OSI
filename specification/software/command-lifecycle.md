# Command Lifecycle and Retry Semantics

**Part:** OSI-SW-CMD-1

**Edition:** 0.10.0
**Status:** Draft

## 1. Scope

This part defines interoperable command acceptance, execution, completion,
cancellation, timeout, retry, and status-query behavior. It supplements the
message envelope and command definitions in [Software Interface](README.md).

## 2. Transaction Model

Each state-changing command is a transaction identified by its `request_id`.
The transaction status is one of:

| Status | Meaning |
|---|---|
| `ACCEPTED` | Validated and recorded; execution may not have started |
| `REJECTED` | Not accepted; no operation was initiated |
| `EXECUTING` | Operation has begun and is not yet terminal |
| `COMPLETED` | Command-specific completion criteria were met |
| `FAILED` | Execution ended without meeting completion criteria |
| `CANCEL_PENDING` | Cancellation was requested; physical action may still be in progress |
| `CANCELLED` | Cancellation completed and the declared cancellation disposition was reached |
| `EXPIRED` | Request was not accepted because its validity deadline elapsed |
| `UNKNOWN` | Receiver has no retained record for the request identifier |

`UNKNOWN` is a query result, not a transaction state.

```text
SUBMITTED -> REJECTED
          -> EXPIRED
          -> ACCEPTED -> EXECUTING -> COMPLETED
                                  |-> FAILED
                                  |-> CANCEL_PENDING -> CANCELLED
                                                     |-> COMPLETED
                                                     |-> FAILED
          -> CANCELLED
```

An accepted command MAY complete synchronously without an `EXECUTING` report.
Terminal statuses are immutable.

## 3. Mandatory Requirements

- `OSI-CMD-001`: Each state-changing transaction SHALL have a `request_id`
  unique within the receiver's declared deduplication-retention window.
- `OSI-CMD-002`: A retry SHALL use the original `request_id` and identical
  canonical command content; a retry SHALL NOT be interpreted as a new actuation.
- `OSI-CMD-003`: A receiver SHALL return the retained transaction status when
  the same request identifier and canonical command content are received again.
- `OSI-CMD-004`: A receiver SHALL reject a request identifier reused with
  different canonical command content without modifying the original transaction.
- `OSI-CMD-005`: A receiver SHALL reject an expired command before execution
  and SHALL report `EXPIRED` distinctly from `REJECTED`.
- `OSI-CMD-006`: A command timeout at the sender SHALL NOT imply that the
  receiver stopped or rolled back execution.
- `OSI-CMD-007`: A sender SHALL query or reconcile an ambiguous command outcome
  before issuing a new request that could cause the same physical effect.
- `OSI-CMD-008`: A command definition SHALL declare whether it is cancellable,
  when cancellation is permitted, and the observable disposition required before
  returning `CANCELLED`.
- `OSI-CMD-009`: A cancellation request SHALL identify the original `request_id`
  and SHALL NOT itself imply that the operation was stopped.
- `OSI-CMD-010`: A receiver SHALL report `CANCEL_PENDING` when execution MAY
  still be active after cancellation is requested.
- `OSI-CMD-011`: A receiver SHALL preserve the final transaction outcome and
  command identity for at least the declared deduplication-retention window.
- `OSI-CMD-012`: A status query SHALL be read-only and SHALL return `UNKNOWN`
  rather than infer a successful or failed operation when no retained record exists.
- `OSI-CMD-013`: A command acknowledgement SHALL include the request identifier,
  status, receiver timestamp and time quality, and resulting or current interface
  state; terminal failures SHALL include a registered failure code.
- `OSI-CMD-014`: A receiver SHALL reject a status transition not allowed by the
  controlled command transaction state machine.
- `OSI-CMD-015`: A receiver SHALL NOT report `COMPLETED` or `CANCELLED` until
  the command-specific acceptance criteria or cancellation disposition are observed.

## 4. Canonical Request and Retention

Canonical command content consists of the operation identifier, request
identifier, expected state, expiry, authorization context identifier, and
operation parameters. Transport envelope fields such as message identifier,
sequence, and send timestamp are excluded from the canonical command content.
The selected binding SHALL define deterministic serialization before computing
an integrity-protected digest.

The command registry declares a minimum deduplication-retention interval.
Implementations MAY retain records longer. After retention expires, the sender
MUST query and reconcile state before issuing a replacement command. A binding
MUST NOT imply exactly-once physical execution across loss of receiver state.

## 5. Cancellation

Cancellation policy is command-specific:

- `NONE`: cancellation is unsupported;
- `BEFORE_EXECUTION`: cancellation is accepted only before execution begins;
- `COOPERATIVE_EXECUTION`: cancellation may be requested during execution and
  enters `CANCEL_PENDING` until the specified safe disposition is confirmed.

The cancellation disposition may be a safe stop, hold, retreat, deenergized
state, or another mission-approved result. It is declared in the command
definition and controlled mission ICD. Cancellation SHALL NOT bypass
authorization, safety interlocks, or independent abort authority.

## 6. Status Query and Reconciliation

`COMMAND_STATUS_REQUEST` references the original request identifier.
`COMMAND_STATUS_REPORT` returns the retained status, operation, current state,
last transition time, and final outcome where known. If the record is no longer
available, the receiver reports `UNKNOWN`; the client compares physical and
interface telemetry and follows the mission reconciliation procedure before
retrying with a new identifier.
