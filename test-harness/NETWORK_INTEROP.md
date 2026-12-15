# Cross-Language Network Interoperability Demo

This informative demo pairs a Python 3 client with a separately implemented Go
server. It exercises the `OSI-ETH-TCP-1` record framing over a real loopback TCP
connection protected by mutually authenticated TLS 1.3. The application
exchange negotiates a profile set, binds the client endpoint identity to its
certificate URI, and requests a synthetic read-only state report.

The server binds to `127.0.0.1` on an ephemeral port by default and supports
only `HELLO` and `STATE_REQUEST`. It does not accept or execute commands. The
test generates short-lived local certificates; they are test artifacts, not
credentials. This reference pair has not undergone security review,
qualification, or operational validation.
Its configured reference/ICD record-body limit is 65,536 octets; the test
client advertises the same limit and verifies the value selected in
`HELLO_ACK`.

## Run the interoperability check

Requirements: Python 3.12 or newer, Go 1.23 or newer, OpenSSL 3, and the Python
test dependencies.

```sh
python -m pip install -r test-harness/requirements.txt
python -m unittest discover -s test-harness/tests -p test_osi.py -v
```

The [machine-readable case suite](network-interoperability-cases.json) names
each test, its expected outcome, and linked requirement identifiers. The
generated self-test report carries those same case IDs and links so a reviewer
can trace test output back to the contract.

The integration test creates temporary trusted and untrusted CAs, a server
certificate, and several client certificates with endpoint identity URI SANs.
It verifies successful profile negotiation and state reporting, then confirms
rejection of untrusted server and client certificates, a certificate/source
identity mismatch, an incompatible profile revision, an out-of-order sequence,
and a state-changing command sent before session negotiation. Profile
advertisements and selections carry both the identifier and exact revision.
Go unit tests cover duplicate JSON members,
trailing values, fragmented headers, the maximum record size, and zero or
oversized lengths. Private keys exist only in the temporary test directory.

CI saves the successful case results as a short-retention
`osi-interoperability-self-test` artifact. The report schema marks this as a
non-independent reference self-test and includes requirement IDs, so it cannot
be mistaken for an external conformance claim or confuse test results with
independent implementation evidence.

To run the client manually, first create a test CA and TLS identities, start the
Go server from `test-harness/reference/go-server`, and then run the client in a
second terminal:

```sh
cd test-harness/reference/go-server
go run . \
  --listen 127.0.0.1:12345 \
  --cert /path/to/server.pem \
  --key /path/to/server.key \
  --client-ca /path/to/test-ca.pem
```

```sh
python test-harness/demo_network_client.py \
  --host 127.0.0.1 \
  --port 12345 \
  --ca /path/to/test-ca.pem \
  --client-cert /path/to/client.pem \
  --client-key /path/to/client.key
```

The server expects the client certificate URI SAN
`urn:osi:endpoint:example/client-01/service`; the Python client checks the
server URI SAN `urn:osi:endpoint:example/target-01/service` and DNS identity
`server.demo.test`. These mappings are fixture values, not a universal OSI
certificate profile.

## Independent implementation trial

Use the reference pair as a test peer, not as code to copy, for a first
independent implementation trial:

1. Select the exact draft edition, `OSI-SW-1`, `OSI-ID-1`, `OSI-DATA-1`,
   `OSI-TIME-1`, `OSI-SEC-1`, and `OSI-ETH-TCP-1` profiles.
2. Implement one endpoint using only the normative binding, message schema,
   registries, and conformance fixtures. Record any assumptions that required
   guessing.
3. Exchange `HELLO`, `HELLO_ACK`, and `STATE_REQUEST` / `STATE_REPORT` with
   the reference endpoint using independently authored message and framing
   code.
4. Repeat with a state-changing message before session negotiation, an
   untrusted server certificate, an untrusted client
   certificate, a source identity that does not match the authenticated
   certificate, an out-of-order sequence, a duplicate JSON member, and a
   malformed or oversized frame. The endpoint must reject each case before
   processing an operation.
5. Record the implementation language and revision, exact profile set,
   certificate identity mapping, test environment, passed and failed cases,
   logs or packet traces with secrets removed, deviations, and unresolved
   questions. Do not claim conformance from this reference demo alone.

The repository automates these cases against the reference Go peer. An
independent implementation trial must repeat the applicable cases against the
new implementation; passing the repository's own tests is not independent
interoperability evidence. Testing state-changing behavior, reconnect
reconciliation, production credential management, and mission timing remains
outside this example.

## Trial record template

```yaml
trial:
  date: "YYYY-MM-DD"
  organization: "implementing organization"
  implementation: "name, language, revision"
  osi_edition: "0.10.0"
  profiles:
    - "OSI-SW-1"
    - "OSI-ID-1"
    - "OSI-DATA-1"
    - "OSI-TIME-1"
    - "OSI-SEC-1"
    - "OSI-ETH-TCP-1"
  peer_implementation: "independent peer and revision"
  environment: "OS, runtime, network configuration"
  cases:
    - id: "valid-session-and-state-query"
      result: "PASS"
      evidence: "controlled evidence reference"
  deviations: []
  unresolved_questions: []
  reviewer: "reviewer identity"
```

The template is a reporting aid, not a certification record. Publish only
material cleared by the contributing organization; never include private
keys, credentials, operational network details, or sensitive mission data.
