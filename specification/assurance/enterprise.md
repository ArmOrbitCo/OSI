# Enterprise Assurance and Supply-Chain Requirements

**Part:** OSI-ASSURE-1

**Edition:** 0.10.0 Draft

## Scope

This part defines software, safety, security, evidence, and supply-chain assurance
for implementations and repository releases.

## Mandatory Requirements

- `OSI-ASSURE-001`: A safety-critical implementation SHALL publish a documented
  software/hardware safety classification and assurance argument.
- `OSI-ASSURE-002`: The assurance case SHALL identify hazards, failure modes,
  controls, evidence, residual risk, assumptions, and independent review.
- `OSI-ASSURE-003`: Software SHALL have reproducible build instructions and
  configuration identity, including compiler/toolchain provenance where relevant.
- `OSI-ASSURE-004`: Releases SHALL publish an SBOM in CycloneDX or SPDX format.
- `OSI-ASSURE-005`: Supply-chain provenance SHALL identify source commit,
  build system, builder identity, materials, attestation, and artifact digest.
- `OSI-ASSURE-006`: Release artifacts SHALL be cryptographically signed and
  verifiable against a published trust policy.
- `OSI-ASSURE-007`: Dependencies SHALL be inventoried, vulnerability-scanned,
  pinned or cryptographically resolved, and reviewed for policy exceptions.
- `OSI-ASSURE-008`: Threat modeling SHALL cover spoofing, tampering, repudiation,
  information disclosure, denial of service, and elevation of privilege.
- `OSI-ASSURE-009`: Security findings SHALL be triaged, assigned, tested,
  remediated or accepted with authority and due date, and publicly disclosed
  according to an advisory policy.
- `OSI-ASSURE-010`: Independent audit evidence SHALL identify scope, team,
  methodology, findings, exceptions, retest, and approver.
- `OSI-ASSURE-011`: A critical security or safety change SHALL trigger impact
  analysis and full applicable regression verification.
- `OSI-ASSURE-012`: Audit records SHALL resist unauthorized modification and
  retain source, time, author, reviewer, outcome, and evidence references.
