# Requirement Coverage and Test Mapping

The generated [requirement coverage report](../requirement-coverage.json)
cross-references each normative requirement with the conformance vectors and
network interoperability cases that name it. Regenerate or verify the report
from the repository root:

```sh
python test-harness/build_requirement_coverage.py
python test-harness/build_requirement_coverage.py --check
python test-harness/validate_osi.py \
  --schema schemas/osi-requirement-coverage.schema.json \
  specification/requirement-coverage.json
```

## What the status means

- **MAPPED** means at least one currently registered test case lists the
  requirement ID.
- **NO_CASE_MAPPED** means neither current test catalogue lists the
  requirement ID.

This is a traceability inventory, **not verification status**. A mapping does
not prove that a case covers every interpretation, boundary, or acceptance
criterion; that a procedure ran successfully; that the tested implementation
is representative; or that an independent implementation passed. Requirements
whose primary method is inspection or analysis will often have no executable
test mapping, which is not itself a failure.

Use the report to identify gaps and plan verification procedures. Each
conformance claim still needs controlled implementation configuration,
requirement-specific acceptance criteria, retained evidence, anomaly
disposition, and any required independent review as defined in
[Verification and Validation](README.md) and
[Specification Control](../control.md).

The separate [procedure-outline catalog](procedure-catalog.md) provides one
planning record per requirement. Its outlines are explicitly unexecuted and
must be completed with approved, requirement-specific procedures and criteria
before use.
