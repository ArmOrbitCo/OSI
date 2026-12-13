# OSI Reference Integration Package

This package ties the draft manifest, ICD, message contracts, deterministic
conformance vectors, and application-layer exchange into one reproducible
example.

## Status and limitations

Every identifier, document reference, time, profile selection, and result here
is illustrative. Nothing in this package establishes mission compatibility,
authorizes an operation, or supplies approved mechanical, electrical, timing,
security, or safety values. The reference exchange is in-process only; it does
not implement sockets, TLS, real authentication, hardware, or flight software.

## Package assets

- [`package.json`](package.json) indexes all assets and reproduction commands.
- [Core profile manifest](../osi-core-manifest.json) declares the integrated
  profile set, including command lifecycle semantics.
- [Interface control record](../osi-interface-control-record.json) supplies
  example controlled-document references for the declared interface profiles.
- [Message examples](../osi-message-examples.json) has one schema-valid example
  for every registered message type.
- [Conformance results](conformance-results.json) records the current
  deterministic vector outcomes.
- [Exchange trace](exchange.json) records the framed `HELLO`, `HELLO_ACK`,
  `COMMAND`, and `COMMAND_ACK` application-layer demonstration.
- [Verification record](verification-record.json) states the procedures and
  evidence limitations.

## Reproduce

From the repository root, install the test dependencies and run:

```sh
python -m pip install -r test-harness/requirements.txt
python test-harness/validate_osi.py \
  --schema schemas/osi-core-manifest.schema.json \
  examples/osi-core-manifest.json
python test-harness/validate_compatibility.py examples/osi-core-manifest.json
python test-harness/validate_icd.py examples/osi-interface-control-record.json
python test-harness/validate_message_examples.py
python test-harness/run_conformance_vectors.py \
  --output examples/reference-integration/conformance-results.json
python test-harness/reference_exchange.py \
  --output examples/reference-integration/exchange.json
```

Passing these checks verifies only the stated repository artifacts and
deterministic reference behaviors. It is not implementation certification or
mission qualification.
