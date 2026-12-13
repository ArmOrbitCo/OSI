# Enterprise Release and Support Lifecycle

**Part:** OSI-REL-1

**Edition:** 0.10.0 Draft

## Scope

This part controls edition maturity, compatibility, support, deprecation,
errata, security advisories, and publication artifacts.

## Mandatory Requirements

- `OSI-REL-001`: A release SHALL declare maturity as DRAFT, RELEASE-CANDIDATE,
  RATIFIED, or RETIRED.
- `OSI-REL-002`: Semantic versioning SHALL apply as MAJOR for incompatible
  requirements, MINOR for compatible additions, and PATCH for interpretation-only
  corrections.
- `OSI-REL-003`: Major and minor versions SHALL publish migration and
  compatibility guides before release.
- `OSI-REL-004`: A pre-1.0 release SHALL state that incompatible change remains
  possible and SHALL NOT imply 1.0 ratification.
- `OSI-REL-005`: A deprecated identifier SHALL remain reserved and SHALL retain
  a migration target and retirement date.
- `OSI-REL-006`: Errata SHALL be immutable, numbered, dated, and traceable to
  affected requirements and releases.
- `OSI-REL-007`: A supported release SHALL publish support start, end, LTS status,
  maintenance owner, and escalation channel.
- `OSI-REL-008`: Security advisories SHALL identify affected profile, configuration,
  severity, exploit preconditions, mitigations, fixed release, and disclosure date.
- `OSI-REL-009`: Published releases SHALL include source tag, changelog, SBOM,
  provenance, signatures, verification instructions, and artifact hashes.
- `OSI-REL-010`: A release artifact SHALL be immutable; correction requires a new
  patch, tag, and superseded-artifact notice.
- `OSI-REL-011`: LTS policies SHALL define defect support, security support,
  schema support, test-harness support, and end-of-life transitions.
- `OSI-REL-012`: Withdrawal SHALL preserve history and prevent reuse of withdrawn
  requirement identifiers or conformance marks.
