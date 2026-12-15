# Contributing to OSI

OSI is developed as an open technical standard.

## Contribution Types

Contributions are welcome for:

- Specification proposals and revisions
- Mechanical, electrical, and software reference designs
- Test procedures and simulation tools
- Documentation corrections
- Conformance examples

## Review Process

1. Open an issue describing the proposed change or identifying a defect.
2. Discuss the technical scope and affected specification parts.
3. Submit a pull request with a concise change description.
4. Update the relevant specification and reference material together.
5. Preserve backward compatibility or clearly document a breaking change.

## Pull Requests

- Keep changes focused and traceable to an issue or requirement.
- Include rationale, assumptions, and affected interfaces.
- Add or update tests for normative software or verification changes.
- Do not introduce proprietary dependencies or confidential information.

Use the repository pull request template and link each normative change to an
issue or proposal. The maintainers may request requirement, schema, registry,
test, compatibility, or migration updates before merging.

## Development Baseline

Run the local validation commands before opening a pull request:

```sh
python -m unittest discover -s test-harness/tests -v
python test-harness/build_requirement_registry.py --check
python test-harness/build_requirement_coverage.py --check
python test-harness/build_verification_procedures.py --check
python test-harness/check_markdown_links.py
mkdocs build --strict --clean --site-dir site
go test ./...
```

The final Go command is run from `test-harness/reference/go-server`.

## License

By contributing, you agree that your contribution is licensed under the repository's Creative Commons Attribution 4.0 International license.

That copyright license does not grant patent rights. Patent policy is intentionally deferred; review [PATENT_POLICY.md](PATENT_POLICY.md) and disclose known patent concerns in proposals where legally permitted. The proposed decision process is documented in [GOVERNANCE.md](GOVERNANCE.md).
