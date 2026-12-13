# Identity and Capability Discovery

**Part:** OSI-ID-1
**Edition:** 0.10.0
**Status:** Draft

## 1. Purpose and Boundary

This profile defines how two endpoints identify themselves, advertise OSI capabilities, and establish a compatible application session. Discovery does not authorize proximity operations, physical capture, power transfer, or other state-changing actions.

Preconfigured systems MAY use an out-of-band, controlled interface record instead of runtime discovery. The identity and capability data exchanged at runtime SHALL be consistent with that record.

## 2. Identity Model

OSI distinguishes the organization or authority that assigns an identifier, a vehicle, an interface endpoint, and an active software session. These identities are not interchangeable.

```text
authority_id / vehicle_id / endpoint_id
                            \ session_id (temporary)
```

Identifiers use lowercase ASCII letters, digits, dot, underscore, and hyphen. Each component begins with a letter or digit and is limited to 64 characters. Identifiers are case-sensitive after validation; senders SHOULD emit lowercase. Authority assignment and uniqueness are managed by the issuing organization; OSI does not imply a global registry.

## 3. Discovery Exchange

The discovery exchange uses `HELLO` and `HELLO_ACK` from the Software Interface. It advertises identity, OSI edition, profile versions, implementation/configuration identifiers, supported message types, and optional capability extensions.

The receiver responds with the selected common profiles and session parameters, or a specific incompatibility reason. No state-changing command MAY be accepted until the selected profiles are acknowledged.

## 4. Requirements

- `OSI-ID-001`: Each endpoint SHALL have a stable authority, vehicle, and endpoint identifier, with each identifier's issuing authority recorded.
- `OSI-ID-002`: A session identifier SHALL be unique within the issuing endpoint's retention window and SHALL NOT be reused to resume an expired session.
- `OSI-ID-003`: Each `HELLO` SHALL advertise the sender identity, OSI edition, implementation configuration, and supported profile identifiers with their revisions.
- `OSI-ID-004`: The receiver SHALL validate identifier syntax, edition support, profile dependencies, and advertised capabilities before accepting a session.
- `OSI-ID-005`: `HELLO_ACK` SHALL identify the selected profile set, session identifier, rejection reason when applicable, and capability differences from the proposed session.
- `OSI-ID-006`: A session SHALL enter `ESTABLISHED` only after both endpoints acknowledge the same selected profile set and session identifier.
- `OSI-ID-007`: Discovery failure, timeout, identity mismatch, or unsupported mandatory capability SHALL leave the interface unable to execute state-changing commands.
- `OSI-ID-008`: An implementation SHALL distinguish configured identity from identity received over the link and report any mismatch as a fault.
- `OSI-ID-009`: Capability advertisements SHALL distinguish supported, enabled, unavailable, and not-applicable functions.
- `OSI-ID-010`: An implementation SHALL provide a controlled capability record even when it does not support runtime discovery.

## 5. Capability Record

```yaml
osi_identity:
  profile: "OSI-ID-1"
  osi_edition: "0.10.0"
  authority_id: "example-authority"
  vehicle_id: "example-vehicle"
  endpoint_id: "service-port-01"
  implementation_id: "controlled-configuration-reference"
  profiles:
    - id: "OSI-MECH-1"
      revision: "0.10.0"
      status: "SUPPORTED"
  discovery: "RUNTIME"
  extensions: []
```

## 6. Failure Semantics

`IDENTITY_MISMATCH`, `VERSION_UNSUPPORTED`, `PROFILE_CONFLICT`, `CAPABILITY_UNAVAILABLE`, and `DISCOVERY_TIMEOUT` are distinct discovery outcomes. An implementation MAY define additional namespaced outcomes without changing these meanings.
