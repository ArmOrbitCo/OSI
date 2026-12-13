# Test Harness

The test harness validates OSI JSON records, controlled registries, requirement traceability, and draft state-machine behavior. It is not flight software, a safety qualification facility, or OSI certification.

## Install and Run

```sh
python -m pip install -r test-harness/requirements.txt
python -m unittest discover -s test-harness/tests -v
python test-harness/validate_osi.py \
  --schema schemas/osi-capability-record.schema.json \
  examples/osi-capability-record.json
python test-harness/validate_icd.py examples/osi-interface-control-record.json
python test-harness/run_conformance_vectors.py
python test-harness/reference_exchange.py
python test-harness/demo_simulator.py list
python test-harness/demo_simulator.py nominal-grapple-service \
  --output /tmp/osi-demo.json
python test-harness/render_simulation.py /tmp/osi-demo.json \
  --output /tmp/osi-demo.html
python test-harness/build_requirement_registry.py --check
python test-harness/build_requirement_coverage.py --check
python test-harness/build_verification_procedures.py --check
python test-harness/reference_simulator.py grapple-service-release
```

## Components

- `validate_osi.py`: validates one JSON instance against an OSI JSON Schema.
- `reference_simulator.py`: deterministic state-machine scenarios loaded from `registry/state-machines.json`.
- `tests/`: schema, registry, and simulator regression tests.
- `conformance-vectors.json`: executable positive and negative interoperability cases.
- `validate_compatibility.py`: profile dependency and revision compatibility validator.
- `validate_icd.py`: validates ICD schema, profile-specific sections, edition,
  dependency closure, and consistency of any declared quantitative limits.
- `run_conformance_vectors.py`: executes the published deterministic vectors
  and reports expected versus actual state and disposition.
- `reference_exchange.py`: runs a framed, schema-validated client/server
  application-layer example in process.
- `demo_simulator.py`: deterministic event-driven demos with virtual endpoint
  states, command retries, response loss, cancellation, synthetic telemetry,
  and fault scenarios.
- `render_simulation.py`: renders simulation reports as standalone HTML.
- `demo_network_client.py` and `reference/go-server/`: independent Python and
  Go peers for a loopback TCP/TLS interoperability demonstration.
- `build_requirement_registry.py`: generates or checks the machine-readable
  requirement traceability index.
- `build_requirement_coverage.py`: reports which current test cases map to
  each requirement without treating a mapping as verification evidence.
- `build_verification_procedures.py`: generates a requirement-linked catalog
  of planning outlines, explicitly not executed procedures or evidence.
- `network-interoperability-cases.json`: reusable TCP/TLS test cases with
  expected outcomes mapped to binding requirements.
- `demo-scenarios.json`: editable, schema-validated scenario suite.
- `examples/reference-integration/`: indexed sample manifest, ICD, exchange
  trace, vector results, and verification recipe.
- `command_transactions.py`: deterministic request deduplication, expiry,
  cancellation, and lifecycle behavior for command conformance tests.
- Enterprise 0.9.0 validation includes conformance certificates and signed
  release manifests.

The simulator does not implement GNC, a network listener, real hardware interfaces, or operational safety interlocks. Its traces are test artifacts only.

The reference exchange does not open sockets, perform TLS, authenticate a real
peer, or control hardware. It demonstrates application-layer message contracts
and framing only. It is not flight software, a security implementation, or
qualification evidence.

The [Demo Simulation Guide](DEMO_SIMULATION.md) describes the included
scenarios, report format, and safe extension points.

The [Network Interoperability Guide](NETWORK_INTEROP.md) describes the
cross-language reference pair and the reproducible implementation-trial
procedure. Run `python test-harness/tests/test_osi.py NetworkInteropTests` to
exercise the mutual-TLS peer exchange when Go and OpenSSL are installed.
