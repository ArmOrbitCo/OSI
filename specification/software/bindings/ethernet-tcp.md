# Ethernet/TCP/JSON Reference Binding

**Binding:** OSI-ETH-TCP-1 | **Edition:** 0.5.0 | **Status:** Draft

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

Each record is a four-octet unsigned length in network byte order followed by exactly that many UTF-8 JSON octets. The length excludes the four-octet prefix. Records shall contain one JSON object and no trailing non-whitespace data. A receiver shall read the complete prefix and body; TCP segment boundaries are not record boundaries.

The default maximum record body is 65,536 octets and shall never exceed 1,048,576 octets. Each endpoint advertises its maximum in `HELLO`; `HELLO_ACK` selects the lower endpoint limit and the ICD limit. If negotiation data are absent, the connection uses the 65,536-octet default. A receiver shall reject a zero-length or oversized record before allocating its body buffer. Bulk files and imagery are out of scope and require a separately controlled transfer profile.

## 3. Connection and Security

- TLS 1.3 is required for each TCP connection.
- Both endpoints authenticate using mission-provisioned X.509 credentials chained to configured trust anchors; endpoint identity shall match the authenticated certificate identity under the mission security plan.
- TLS 1.3 early data (0-RTT) shall be disabled.
- Application commands shall not be sent before the TLS handshake and OSI session negotiation complete.
- Certificate validation failure, expired credentials, peer identity mismatch, or unsupported protocol version shall close or inhibit the session.
- Cryptographic algorithm and certificate-profile constraints are controlled by the mission security plan and must be mutually supported; this draft does not define a universal national or agency cryptographic policy.
- TLS protects a connection; OSI sequence and session rules still apply after reconnect.

## 4. Session and Resource Behavior

The endpoint accepts one active OSI session per TCP connection. A reconnect establishes a new session identifier and shall not resume pending state-changing commands. Heartbeat periods, connection timeout, retry interval, and simultaneous-session limit are declared in the ICD. TCP keepalive may supplement but does not replace the OSI heartbeat.

The listener port and permitted source/destination addresses are provisioned in the controlled ICD. An implementation shall not assume a public routable address or automatically expose a listener outside the approved servicing network.

## 5. Requirements

- `OSI-NET-001`: A binding endpoint shall implement IP/Ethernet, TCP, TLS 1.3, the record framing in this document, UTF-8, and JSON as an ordered stack.
- `OSI-NET-002`: A record shall use a four-octet unsigned network-byte-order body length and contain exactly one JSON object.
- `OSI-NET-003`: A receiver shall reject a zero-length or greater-than-1,048,576-octet body before allocating a body buffer.
- `OSI-NET-004`: The negotiated record maximum shall default to 65,536 octets and shall not exceed the hard maximum.
- `OSI-NET-005`: A receiver shall handle partial headers, partial bodies, and multiple consecutive records without relying on TCP segment boundaries.
- `OSI-NET-006`: A connection shall complete TLS 1.3 mutual authentication before OSI application messages are accepted.
- `OSI-NET-007`: TLS 1.3 early data shall be disabled.
- `OSI-NET-008`: Certificate identity shall be checked against the configured OSI endpoint identity and mission trust policy.
- `OSI-NET-009`: An endpoint shall close or inhibit the session on certificate, integrity, protocol, or peer-identity validation failure.
- `OSI-NET-010`: OSI session negotiation shall complete before state-changing commands are accepted.
- `OSI-NET-011`: A new TCP connection shall establish a new session identifier and shall not automatically replay pending state-changing commands.
- `OSI-NET-012`: Listener addresses, port, allowed peers, record maximum, heartbeat interval, and timeout values shall be controlled by the ICD.
- `OSI-NET-013`: TCP keepalive shall not substitute for application-level OSI heartbeat and fault behavior.
- `OSI-NET-014`: A binding implementation shall provide tests for fragmented records, coalesced records, invalid lengths, invalid UTF-8, malformed JSON, TLS failure, and reconnect behavior.
- `OSI-NET-015`: Endpoints shall advertise their maximum record body in `HELLO`, select the lower endpoint and ICD limit in `HELLO_ACK`, and use the defined default if negotiation data are absent.
- `OSI-NET-016`: A receiver shall reject JSON objects containing duplicate member names.

## 6. Interoperability Note

TLS and TCP provide connection security and delivery semantics, not mission authorization or end-to-end availability. `OSI-SEC-1`, `OSI-TIME-1`, and the relevant mission rules remain applicable.
