# OSI Conformance and Certification Program

**Part:** OSI-CONF-1

**Edition:** 0.10.0 Draft

## Scope

This part defines conformance levels, accredited testing, implementation
registration, badges, deviations, and certificate lifecycle.

OSI certification SHALL always be an exact profile and configuration claim.
It SHALL NOT claim vehicle safety, mission approval, or regulatory compliance.

## Conformance Levels

- **OSI-C0:** Schema and registry validation only.
- **OSI-C1:** Independent review of declarations and conformance evidence.
- **OSI-C2:** Accredited laboratory execution of approved positive and negative vectors.
- **OSI-C3:** C2 plus interoperability against two independent implementations.

## Mandatory Requirements

- `OSI-CONF-001`: A conformance claim SHALL identify edition, profiles,
  implementation, configuration, test lab, evidence package, deviations, and
  validity period.
- `OSI-CONF-002`: Test vectors SHALL be immutable, versioned, and traceable to
  normative requirement identifiers.
- `OSI-CONF-003`: A laboratory SHALL publish scope, independence, tooling,
  qualification, and conflict-of-interest procedures.
- `OSI-CONF-004`: The lab SHALL verify evidence authenticity, configuration
  identity, procedure revision, environment, and reviewer identity.
- `OSI-CONF-005`: A certificate SHALL bind software, hardware, firmware, ICD,
  and profile revisions that affect the conformance claim.
- `OSI-CONF-006`: Deviations SHALL identify requirement, rationale, hazard,
  compensating control, approver, and expiration or remediation.
- `OSI-CONF-007`: Any result affecting safety or security SHALL require
  independent technical review.
- `OSI-CONF-008`: A certification body SHALL revoke or suspend claims for
  evidence failure, configuration change, policy violation, or compromised trust.
- `OSI-CONF-009`: Public certificate records SHALL include status and revocation
  reason; private evidence MAY remain under access control.
- `OSI-CONF-010`: Conformance marks SHALL NOT be transferred to a different
  implementation or configuration.
- `OSI-CONF-011`: Interoperability claims SHALL identify each peer implementation,
  configuration, vector set, and observed outcome.
- `OSI-CONF-012`: Plugfest participation SHALL use isolated secrets and SHALL
  publish only authorized environmental and interface evidence.
