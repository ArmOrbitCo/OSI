# OSI Implementer Guide

**Status:** Informative guide for draft edition 0.10.0

This guide turns the specification into a practical implementation sequence.
It is not a substitute for the normative requirements, controlled interface
control document (ICD), mission security plan, or mission safety case. It does
not supply flight values or authorize operations.

## 1. Choose a Small, Explicit Target

Start by writing down what one endpoint will do and which interface it exposes.
Do not implement every OSI profile at once.

| Target | Start with |
|---|---|
| A complete cooperative grapple-servicing interface | `OSI-CORE-1` and its required profile dependencies |
| A networked software endpoint | `OSI-SW-1`, `OSI-ID-1`, `OSI-DATA-1`, `OSI-TIME-1`, `OSI-SEC-1`, and one declared transport binding |
| Command transaction handling | Add `OSI-SW-CMD-1` and implement its registry and state-machine rules |
| A single mechanical, electrical, or servicing function | The corresponding profile and every dependency in `registry/profiles.json` |

Declare exact OSI and profile revisions in the implementation manifest. Resolve
the complete dependency set and compare both parties' interface records before
integration. A profile name by itself does not establish compatibility.

Useful starting points:

- [Profile overview](README.md)
- [Integrated core profile](core-profile.md)
- [Profile registry](../registry/profiles.json)
- [Example core manifest](../examples/osi-core-manifest.json)

## 2. Baseline the Mission-Specific Interface

Create a controlled ICD and assign an owner and revision to each value. Complete
all applicable fields before operational use; do not copy illustrative values
from examples or infer values that the specification leaves mission-specific.

| Area | Define in the ICD or controlled plan |
|---|---|
| Identity and profiles | Authority, vehicle and endpoint IDs; supported profile revisions; selected binding |
| Mechanical | Interface family, geometry, alignment limits, load envelope and mate indications |
| Electrical | Connector and pinout, voltage/current limits, grounding, isolation and inhibit behavior |
| Network | Addresses, port, allowed peers, record maximum, heartbeat and timeout values |
| Time | Time source and quality limits, expiry interpretation, ordering and synchronization-loss behavior |
| Security | Trust anchors, credential lifecycle, roles, authorization matrix and incident response |
| Operations | Preconditions, abort authority, phase transitions, safe dispositions and recovery actions |
| Environment | Applicable operating envelopes, materials limits and evidence |

Use the [interface-control-record schema](../schemas/osi-interface-control-record.schema.json)
and [example record](../examples/osi-interface-control-record.json) as a
starting shape, not as approved mission content. Unresolved `TBD` values block
operational use where the applicable profile requires a baselined value.

Where numeric bounds are included directly in an ICD, record the quantity,
unit, applicable declared profiles, source, and available minimum/nominal/
maximum values in `quantitative_limits`. The ICD validator checks finite values,
ordering, and profile references; it cannot determine whether a unit is
physically appropriate or whether a bound is safe. Mission authorities must
approve those values independently.

## 3. Separate the Implementation Responsibilities

The internal design is implementation-specific, but keep these responsibilities
distinct so they can be reviewed and tested independently:

1. **Transport adapter:** connection lifecycle, TLS, framing, size limits and
   transport errors for the selected binding.
2. **Protocol/session layer:** strict message parsing, envelope validation,
   sequence handling, profile negotiation and session state.
3. **Policy layer:** endpoint identity, time quality, authorization, current
   interface state and mission-specific preconditions.
4. **Command transaction service:** request-ID retention, duplicate detection,
   expiry, cancellation and status reporting.
5. **Hardware and safety boundary:** independent interlocks, actuator controls,
   sensor evidence and safe dispositions.
6. **Telemetry and evidence:** state/fault reports, configuration identity,
   timestamps, audit records and verification traces.

The OSI software boundary does not replace independent safety interlocks,
mission authority, or vehicle-internal protection.

## 4. Implement a Software Session

For the `OSI-ETH-TCP-1` reference binding, use the following receive order:

1. Complete mutual TLS 1.3 authentication; disable TLS early data.
2. Read exactly four bytes for the unsigned network-byte-order record length.
3. Reject zero or over-limit lengths **before allocating the record body**.
   The binding default is 65,536 octets; the absolute maximum is 1,048,576.
4. Read exactly the declared number of bytes. TCP reads can split one record or
   contain bytes from multiple records.
5. Decode strict UTF-8 and parse exactly one JSON object. Reject duplicate
   member names, trailing data, unknown root fields, malformed envelopes and
   unsupported versions or profiles.
6. Establish a new OSI session with `HELLO` / `HELLO_ACK`. Do not accept
   state-changing commands until both endpoints agree on the same selected
   profile identifiers, exact revisions, and session identifier. Profile
   entries use `{ "id": "OSI-SW-1", "revision": "0.10.0" }`; a profile name
   without its revision is not sufficient for compatibility.

After session establishment, validate ordering, time quality, message type,
extensions and authorization before acting. Ignore unknown non-critical
extensions; reject an unknown critical extension. On reconnect, establish a
new session and reconcile outstanding commands rather than replaying them.

See [Software Interface](software/README.md),
[Identity and Discovery](identity/README.md), and the
[Ethernet/TCP/JSON binding](software/bindings/ethernet-tcp.md) for the
normative details.

## 5. Implement Command Transactions Before Actuation

The message envelope carries a `COMMAND`; its payload identifies the operation,
`request_id`, expected state, expiry, authorization context and operation
parameters. Validate operation-specific fields against the command definition
in [`registry/commands.json`](../registry/commands.json).

For example, the following is a **payload fragment**, not a complete wire
message. It requests readiness while the interface is `IDENTIFIED`:

```json
{
  "request_id": "client-42",
  "operation": "REQUEST_READY",
  "expected_state": "IDENTIFIED",
  "expires_at": "2026-12-13T10:45:00Z",
  "parameters": {}
}
```

For each command:

1. Authenticate and validate the sender, session, profile, message integrity,
   ordering, time quality and operation shape.
2. Look up the `request_id` in the retained transaction ledger. If the ID is
   present with identical canonical command content, return its retained status
   without invoking the operation again. If its content differs, reject with
   `REQUEST_ID_CONFLICT`.
3. For a new request, reject it as `EXPIRED` if its validity deadline elapsed.
   Convert sender expiry using the declared time-quality limits and the
   receiver's monotonic clock.
4. Check the expected current state, operation authority, mission authorization,
   operation parameters and independent safety preconditions.
5. Persist `ACCEPTED` before starting an operation. Report transitions and
   outcomes using the registered command transaction state machine.
6. Report `COMPLETED` only after the operation's declared completion evidence
   is observed. Report `CANCEL_PENDING` while physical activity may continue;
   report `CANCELLED` only after the declared safe disposition is confirmed.

A sender timeout is ambiguous: it does not prove execution stopped. Query or
reconcile the original request before issuing a new request that could repeat
the same physical effect. A status query is read-only. If the receiver reports
`UNKNOWN`, follow the mission reconciliation procedure rather than assuming
success or failure.

The command lifecycle rules are defined in
[Command Lifecycle](software/command-lifecycle.md). The reference ledger in
[`test-harness/command_transactions.py`](../test-harness/command_transactions.py)
is a deterministic conformance model, not flight software.

## 6. Build in Verifiable Slices

Implement and verify one layer at a time:

1. **Static configuration:** validate the manifest, dependency closure,
   interface records and operation registry.
2. **Message processing:** test valid and invalid envelopes, UTF-8/JSON parsing,
   duplicate JSON names, unknown fields, extensions and profile negotiation.
3. **Transport:** test partial headers, partial bodies, coalesced records,
   invalid lengths, TLS failures, reconnects and resource limits.
4. **State and commands:** test each allowed and denied state, duplicate and
   conflicting request IDs, expiry, authorization failure, cancellation and
   terminal-state immutability.
5. **Integrated behavior:** verify nominal, boundary, fault, abort and recovery
   paths with hardware-in-the-loop or other mission-approved evidence.

Run the repository checks from its root:

```sh
python -m pip install -r test-harness/requirements.txt
python -m unittest discover -s test-harness/tests -v
python test-harness/validate_osi.py \
  --schema schemas/osi-core-manifest.schema.json \
  examples/osi-core-manifest.json
python test-harness/validate_compatibility.py \
  examples/osi-core-manifest.json
python test-harness/validate_icd.py \
  examples/osi-interface-control-record.json
python test-harness/validate_message_examples.py
python test-harness/run_conformance_vectors.py
python test-harness/reference_exchange.py
python test-harness/build_requirement_registry.py --check
python -m unittest discover -s test-harness/tests -p test_osi.py -v
python test-harness/reference_simulator.py grapple-service-release
```

See the [test-harness guide](../test-harness/README.md) for additional
validators and conformance vectors. Passing these repository checks is not
flight qualification or certification. A conformance claim also needs the
applicable requirement traceability, controlled configuration, verification
evidence and recorded deviations.

The [cross-language network interoperability demo](../test-harness/NETWORK_INTEROP.md)
provides a runnable Go server and Python client using loopback TCP and mutual
TLS 1.3. It demonstrates profile negotiation and a read-only state query; it
does not process commands. Use it as a peer for an independently authored
implementation, and retain the external trial evidence separately from the
repository's self-tests.

## 7. Common Implementation Errors

- Treating a TCP read as one complete OSI message.
- Allocating a body buffer before checking the declared length.
- Accepting commands before mutual authentication and profile negotiation.
- Treating timestamps as ordering, or transport delivery as command completion.
- Re-executing a duplicate request ID or changing its content on retry.
- Treating a missing acknowledgement as proof that an actuator stopped.
- Reporting `COMPLETED` or `CANCELLED` without observable completion evidence.
- Using examples as mission values or treating a passing simulator as safety
  evidence.

## 8. Implementation Readiness

Before integration, be able to answer yes to each item:

- Are the exact edition, profiles, dependencies and binding declared?
- Are mission-specific values baselined in controlled records?
- Are identity, authorization, timing, ordering and replay behavior defined?
- Are command retries, expiry, cancellation and unknown outcomes tested?
- Are independent interlocks, abort authority and safe dispositions verified?
- Can every declared requirement be traced to evidence and any deviation?

If any answer is no, record the gap and resolve it before operational use.
