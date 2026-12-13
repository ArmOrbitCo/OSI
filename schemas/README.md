# OSI Machine-Readable Schemas

Schemas use JSON Schema Draft 2020-12. They validate record shape and basic data types; they do not prove safety, mission compatibility, or requirement conformance.

The schemas are versioned with the specification edition. A schema change that changes accepted data is a normative interface change and requires change review. Examples in `examples/` are validated in the repository test suite.

Run the validator from the repository root, for example:

```sh
python test-harness/validate_osi.py \
  --schema schemas/osi-core-manifest.schema.json \
  examples/osi-core-manifest.json
```

Edition 0.9.0 adds:

- `osi-interface-control-record.schema.json` — machine-readable mission ICD values;
- `osi-command.schema.json` — command payload and state-transition definitions;
- `osi-conformance-vector.schema.json` — positive and negative interoperability vectors.

Edition 0.9.0 additionally provides:

- `osi-certificate.schema.json` — conformance certificate and revocation records;
- `osi-release-manifest.schema.json` — signed release, SBOM, provenance, support,
  and known-issue records;
- `osi-ecosystem-implementation.schema.json` — independent implementation and
  ecosystem support registry records.
- `osi-command-ack.schema.json` — transaction status, time quality, and failure
  response for command acknowledgements.
- `osi-message.schema.json` — envelope and type-specific payload contracts for
  every registered software message.
- `osi-demo-scenario.schema.json` and `osi-simulation-report.schema.json` —
  deterministic demonstration inputs and replayable event reports.
- `osi-requirement-registry.schema.json` — the generated clause, source,
  verification-method, and requirement-ID index.
- `osi-interoperability-report.schema.json` — a self-test report that explicitly
  does not claim independent conformance.
- `osi-network-interoperability-cases.schema.json` — versioned network test
  cases with expected outcomes and normative requirement traceability.
- `osi-requirement-coverage.schema.json` — the generated test-to-requirement
  mapping inventory; it deliberately does not encode verification claims.
- `osi-verification-procedure-catalog.schema.json` — requirement-linked
  planning outlines, explicitly marked as unexecuted and not evidence.
- `osi-interface-control-record.schema.json` — controlled interface record
  shape, profile-specific section requirements, and structured quantitative
  limits. Run `validate_icd.py` to also check dependency closure, edition
  consistency, and limit ordering.
