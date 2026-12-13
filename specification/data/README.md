# Data and Telemetry Model

**Part:** OSI-DATA-1
**Edition:** 0.10.0
**Status:** Draft

## 1. Purpose and Boundary

This profile defines common semantics for telemetry, status, event, fault, and measurement data carried by an OSI software transport binding. It does not prescribe a serialization format or transport.

## 2. Common Data Record

Each telemetry item is associated with:

| Attribute | Meaning |
|---|---|
| `parameter_id` | Stable, namespaced identifier |
| `value` | Value in the declared data type |
| `unit` | Unit symbol or `NONE` for dimensionless values |
| `quality` | Validity/quality state |
| `source` | Producing endpoint or subsystem |
| `sample_time` | Time of measurement, not merely transmission |
| `sequence` | Producer sequence for the item or report |
| `configuration_id` | Configuration under which the value was produced |

## 3. Quality and Event Semantics

Quality states are `VALID`, `INVALID`, `STALE`, `ESTIMATED`, `NOT_AVAILABLE`, and `NOT_APPLICABLE`. A value with any quality other than `VALID` SHALL NOT be treated as valid without an explicitly defined consumer rule.

Events are edge-triggered occurrences and SHALL include occurrence time, source, event identifier, and event sequence. Telemetry is a sampled or state-reported value and SHALL NOT be interpreted as proof that an event occurred.

Fault severity values are `INFO`, `WARNING`, `ERROR`, and `CRITICAL`. Severity describes operational significance; the endpoint SHALL separately report whether protective action was taken and whether action is required.

These quality, event, and fault semantics implement `OSI-DATA-003` through `OSI-DATA-006`.

## 4. Requirements

- `OSI-DATA-001`: Each published parameter SHALL have a stable identifier, data type, unit or `NONE`, valid range or enumerated domain, source, and update semantics.
- `OSI-DATA-002`: Every telemetry value SHALL include quality, sample time, producer identity, sequence, and configuration identity.
- `OSI-DATA-003`: A consumer SHALL NOT interpret `INVALID`, `STALE`, `NOT_AVAILABLE`, or `NOT_APPLICABLE` values as valid measurements.
- `OSI-DATA-004`: A producer SHALL distinguish a sampled value, a state report, and an event.
- `OSI-DATA-005`: Event records SHALL include event identity, source, occurrence time, sequence, and disposition where applicable.
- `OSI-DATA-006`: Fault records SHALL include stable fault code, severity, source, detection time, interface state, protective action, and clear criteria.
- `OSI-DATA-007`: Parameter identifiers and fault codes SHALL be namespaced to their issuing authority and SHALL NOT be reassigned to a different meaning.
- `OSI-DATA-008`: A parameter definition SHALL state update rate or event trigger, expected latency, and behavior when the producer cannot update it.
- `OSI-DATA-009`: A subscription or telemetry request SHALL state requested parameters, rate or event condition, expiry, and resource limits.
- `OSI-DATA-010`: Units and value domains SHALL be machine-readable or explicitly mapped in the controlled interface record; display text alone is insufficient.
- `OSI-DATA-011`: An implementation SHALL indicate when a value is produced by estimation, filtering, conversion, or aggregation.
- `OSI-DATA-012`: A receiver SHALL detect duplicate or out-of-order events and SHALL NOT represent a duplicate as a new event.

## 5. Example Parameter Definition

```yaml
parameter:
  parameter_id: "example-authority/vehicle-01/relative_range"
  data_type: "number"
  unit: "m"
  valid_domain: "mission-interface-document-reference"
  quality_values: [VALID, INVALID, STALE, ESTIMATED, NOT_AVAILABLE, NOT_APPLICABLE]
  source: "navigation-subsystem"
  update_semantics: "sampled"
  expected_rate: "mission-interface-document-reference"
  latency: "mission-interface-document-reference"
```

Example identifiers and values are illustrative only.
