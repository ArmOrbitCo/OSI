# OSI Machine-Readable Schemas

Schemas use JSON Schema Draft 2020-12. They validate record shape and basic data types; they do not prove safety, mission compatibility, or requirement conformance.

The schemas are versioned with the specification edition. A schema change that changes accepted data is a normative interface change and requires change review. Examples in `examples/` are validated in the repository test suite.

Run the validator from the repository root, for example:

```sh
python test-harness/validate_osi.py \
  --schema schemas/osi-core-manifest.schema.json \
  examples/osi-core-manifest.json
```

Edition 0.6.0 adds:

- `osi-interface-control-record.schema.json` — machine-readable mission ICD values;
- `osi-command.schema.json` — command payload and state-transition definitions;
- `osi-conformance-vector.schema.json` — positive and negative interoperability vectors.
