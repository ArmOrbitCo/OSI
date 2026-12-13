# Time, Ordering, and Deadlines

**Part:** OSI-TIME-1
**Edition:** 0.10.0
**Status:** Draft

## 1. Purpose and Boundary

This profile defines time representation and ordering semantics shared by OSI messages and telemetry. Transport bindings remain responsible for encoding and delivery timing.

## 2. Time Model

An OSI endpoint distinguishes:

- **UTC timestamp:** an externally interpretable civil-time value.
- **Monotonic time:** a local clock value that does not move backward during a session.
- **Time quality:** the declared source, uncertainty, synchronization state, and age of a time value.
- **Expiry:** the latest receiver-local time at which a request MAY begin execution.

Machine-readable UTC values use RFC 3339 format with `Z` or an explicit offset. The binding defines leap-second handling and supported precision. Monotonic values are meaningful only with their clock/session identifier. These conventions are controlled by `OSI-TIME-001` and `OSI-TIME-007`.

## 3. Requirements

- `OSI-TIME-001`: Every externally exchanged timestamp SHALL identify its time basis and SHALL be interpretable under the selected binding.
- `OSI-TIME-002`: A timestamp used for ordering or expiration SHALL include or reference a time-quality record.
- `OSI-TIME-003`: Each endpoint SHALL provide a monotonic session counter or equivalent ordering value that does not decrease within a session.
- `OSI-TIME-004`: A sender SHALL NOT represent an unsynchronized or invalid clock value as a valid UTC time.
- `OSI-TIME-005`: A receiver SHALL evaluate command expiry using its local monotonic clock after converting the sender's expiry under the declared time-quality limits.
- `OSI-TIME-006`: If time uncertainty exceeds the applicable command or operation bound, the receiver SHALL reject or inhibit the affected time-dependent action.
- `OSI-TIME-007`: A binding SHALL define UTC precision, leap-second behavior, clock rollover, synchronization source, maximum stated uncertainty, and loss-of-synchronization behavior.
- `OSI-TIME-008`: Messages SHALL carry an ordering value that allows duplicate and out-of-order detection independent of timestamp resolution.
- `OSI-TIME-009`: A session restart SHALL establish a new session identifier or an unambiguous counter epoch before sequence values are reused.
- `OSI-TIME-010`: Logs and evidence SHALL retain the original timestamp, time quality, monotonic value when available, and correlation method.
- `OSI-TIME-011`: Timeout values SHALL specify whether they are measured from transmission, receipt, acceptance, or operation start.
- `OSI-TIME-012`: An endpoint SHALL NOT extend a command's expiry solely because communication was delayed or retransmitted.

## 4. Time-Quality Record

```yaml
time_quality:
  time_basis: "UTC"
  synchronization_state: "SYNCHRONIZED"
  source: "controlled-time-source-reference"
  uncertainty: "mission-interface-document-reference"
  sampled_at: "2026-12-12T18:50:41Z"
  monotonic_ticks: "session-local-value"
  session_id: "example-session"
```

The example's timestamp and values are illustrative; mission-dependent time limits MUST be set in the ICD.
