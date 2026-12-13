# Ethernet/TCP/JSON Reference Binding

**Binding:** OSI-ETH-TCP-1 | **Edition:** 0.10.0 | **Status:** Draft

## 1. Scope and Layering

This is the initial interoperable reference binding for the transport-independent OSI software interface:

```text
OSI application messages
UTF-8 JSON (RFC 8259)
4-octet length-prefixed records
TLS 1.3 (RFC 8446)
TCP (RFC 9293)
IP over Ethernet
```

The network address, TCP port, Ethernet medium, routing, and link capacity are mission-controlled. This binding does not authorize an external network connection or define an operational spacecraft network architecture.

## 2. Record Framing

Each record is a four-octet unsigned length in network byte order followed by exactly that many UTF-8 JSON octets. The length excludes the four-octet prefix. Records SHALL contain one JSON object and no trailing non-whitespace data. A receiver SHALL read the complete prefix and body; TCP segment boundaries are not record boundaries.

The default maximum record body is 65,536 octets; a negotiated value SHALL NOT exceed 1,048,576 octets. A sender MAY advertise `payload.maximum_record_body` in `HELLO`; omission means 65,536 octets. `HELLO_ACK.payload.maximum_record_body` SHALL contain the minimum of both endpoint limits and the ICD limit. A receiver SHALL apply the selected value to subsequent records and reject a zero-length or oversized record before allocating its body buffer. Bulk files and imagery are out of scope and require a separately controlled transfer profile.

After reading the four-octet prefix, a receiver SHALL validate the declared length against the currently applicable limit before allocating memory for the body. The configured and negotiated limit applies per record, not to the total connection lifetime.

## 3. Connection and Security

- TLS 1.3 is REQUIRED for each TCP connection.
- Both endpoints authenticate using mission-provisioned X.509 credentials chained to configured trust anchors; endpoint identity SHALL match the authenticated certificate identity under the mission security plan.
- TLS 1.3 early data (0-RTT) SHALL be disabled.
- Application commands SHALL NOT be sent before the TLS handshake and OSI session negotiation complete.
- Certificate validation failure, expired credentials, peer identity mismatch, or unsupported protocol version SHALL close or inhibit the session.
- Cryptographic algorithm and certificate-profile constraints are controlled by the mission security plan and MUST be mutually supported; this draft does not define a universal national or agency cryptographic policy.
- TLS protects a connection; OSI sequence and session rules still apply after reconnect.

## 4. Session and Resource Behavior

The endpoint accepts one active OSI session per TCP connection. A reconnect establishes a new session identifier and SHALL NOT resume pending state-changing commands. Heartbeat periods, connection timeout, retry interval, and simultaneous-session limit are declared in the ICD. TCP keepalive MAY supplement but does not replace the OSI heartbeat.

The listener port and permitted source/destination addresses are provisioned in the controlled ICD. An implementation SHALL NOT assume a public routable address or automatically expose a listener outside the approved servicing network.

The first application record sent by either endpoint in a new TCP connection SHALL be `HELLO` with sequence `1`. Each later record sent by that endpoint in the same session SHALL use the preceding sequence plus one. Sequence values SHALL NOT wrap within a session. After the receiver validates a record, it SHALL advance that direction's expected sequence; a duplicate, skipped, or regressing value SHALL terminate the session without processing the message.

If framing, UTF-8, JSON, envelope, sequence, profile, or session validation fails, the receiver SHALL close the TCP connection. It SHALL NOT attempt to recover framing or continue processing later records on that connection.

## 5. Requirements

- `OSI-NET-001`: A binding endpoint SHALL implement IP/Ethernet, TCP, TLS 1.3, the record framing in this document, UTF-8, and JSON as an ordered stack.
- `OSI-NET-002`: A record SHALL use a four-octet unsigned network-byte-order body length and contain exactly one JSON object.
- `OSI-NET-003`: A receiver SHALL reject a zero-length or greater-than-1,048,576-octet body before allocating a body buffer.
- `OSI-NET-004`: The negotiated record maximum SHALL default to 65,536 octets and SHALL NOT exceed the hard maximum.
- `OSI-NET-005`: A receiver SHALL handle partial headers, partial bodies, and multiple consecutive records without relying on TCP segment boundaries.
- `OSI-NET-006`: A connection SHALL complete TLS 1.3 mutual authentication before OSI application messages are accepted.
- `OSI-NET-007`: TLS 1.3 early data SHALL be disabled.
- `OSI-NET-008`: Certificate identity SHALL be checked against the configured OSI endpoint identity and mission trust policy.
- `OSI-NET-009`: An endpoint SHALL close or inhibit the session on certificate, integrity, protocol, or peer-identity validation failure.
- `OSI-NET-010`: OSI session negotiation SHALL complete before state-changing commands are accepted.
- `OSI-NET-011`: A new TCP connection SHALL establish a new session identifier and SHALL NOT automatically replay pending state-changing commands.
- `OSI-NET-012`: Listener addresses, port, allowed peers, record maximum, heartbeat interval, and timeout values SHALL be controlled by the ICD.
- `OSI-NET-013`: TCP keepalive SHALL NOT substitute for application-level OSI heartbeat and fault behavior.
- `OSI-NET-014`: A binding implementation SHALL provide tests for fragmented records, coalesced records, invalid lengths, invalid UTF-8, malformed JSON, TLS failure, and reconnect behavior.
- `OSI-NET-015`: Endpoints SHALL advertise `payload.maximum_record_body` in `HELLO` when configured; `HELLO_ACK.payload.maximum_record_body` SHALL be the minimum endpoint and ICD limit, with 65,536 octets used when a value is absent.
- `OSI-NET-016`: A receiver SHALL reject JSON objects containing duplicate member names.
- `OSI-NET-017`: The mission security plan SHALL define a deterministic mapping from each authenticated certificate identity to one configured OSI endpoint identifier, and a receiver SHALL reject messages whose `source` does not match the authenticated peer.
- `OSI-NET-018`: An endpoint SHALL send `HELLO` with sequence `1`, increment each subsequent per-direction session sequence by exactly one without wrap, and close the connection on a repeated, skipped, or regressing sequence before processing that message.

## 6. Interoperability Note

TLS and TCP provide connection security and delivery semantics, not mission authorization or end-to-end availability. `OSI-SEC-1`, `OSI-TIME-1`, and the relevant mission rules remain applicable.

The [network interoperability reference](../../../test-harness/NETWORK_INTEROP.md)
provides a non-operational Go server and Python client that exercise a real
loopback TCP connection, mutual TLS 1.3, endpoint-certificate mapping, profile
negotiation, framed JSON messages, and a read-only state query. It is an
informative interoperability fixture, not a production implementation or
security assessment.
