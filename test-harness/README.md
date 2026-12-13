# Test Harness

The test harness validates OSI JSON records, controlled registries, requirement traceability, and draft state-machine behavior. It is not flight software, a safety qualification facility, or OSI certification.

## Install and Run

```sh
python -m pip install -r test-harness/requirements.txt
python -m unittest discover -s test-harness/tests -v
python test-harness/validate_osi.py \
  --schema schemas/osi-capability-record.schema.json \
  examples/osi-capability-record.json
python test-harness/reference_simulator.py grapple-service-release
```

## Components

- `validate_osi.py`: validates one JSON instance against an OSI JSON Schema.
- `reference_simulator.py`: deterministic state-machine scenarios loaded from `registry/state-machines.json`.
- `tests/`: schema, registry, and simulator regression tests.
- `conformance-vectors.json`: executable positive and negative interoperability cases.
- `validate_compatibility.py`: profile dependency and revision compatibility validator.
- `command_transactions.py`: deterministic request deduplication, expiry,
  cancellation, and lifecycle behavior for command conformance tests.
- Enterprise 0.8.0 validation includes conformance certificates and signed
  release manifests.

The simulator does not implement GNC, a network listener, real hardware interfaces, or operational safety interlocks. Its traces are test artifacts only.
