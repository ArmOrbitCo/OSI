# Changelog

All notable changes to the OSI specification and repository structure will be documented in this file.

## [Unreleased]

- Added GitHub issue and pull request templates, code ownership, private
  vulnerability reporting, Dependabot configuration, dependency review, and
  hardened validation workflow concurrency and permissions.
- Documented the local development validation baseline in the contributing guide.
- Expanded enterprise operations requirements for production deployment
  baselines, readiness approval, controlled change, observability, degraded
  modes, command reconciliation, and exercised recovery.
- Made discovery profile negotiation revision-explicit in the wire schema,
  normative identity rules, examples, and reference peers.
- This draft change is wire-incompatible with string-only profile lists; peers
  must adopt the `{id, revision}` profile-entry form together.

## [0.10.0] - 2026-12-13

- Added 600 additional normative requirements, bringing the controlled
  requirement registry above 1,000 clauses.
- Added one machine-readable, explicitly unexecuted verification-planning
  outline for each registered requirement.
- Added generated-count, uniqueness, traceability, schema, and currency checks
  for the expanded requirement and procedure catalogs.

## [0.10.0] - 2026-12-13

- Clarified uppercase normative requirement language and added a generated,
  machine-readable requirement and verification registry.
- Added a Go TLS 1.3 server and independent Python client for networked,
  mutual-TLS profile negotiation and read-only state exchange.
- Added reproducible cross-language interoperability checks and an external
  implementation-trial procedure with explicit evidence and rejection cases.
- Added authenticated endpoint identity mapping and session sequence rules to
  the Ethernet/TCP binding; extended `HELLO_ACK` to report the negotiated
  record-body limit.
- Kept the reference pair loopback-only by default and explicitly
  non-operational; it does not accept or execute commands.

## [0.8.0] - 2026-12-13

- Clarified command transaction acceptance, execution, timeout, retry,
  cancellation, deduplication, and status reconciliation.
- Added command lifecycle message types, acknowledgement schema, transaction
  state machine, registry policies, vectors, and harness checks.
- Added payload schemas and valid examples for every registered software
  message, including cancellation and status-query messages.
- Made the conformance vectors executable, added profile-aware ICD completeness
  checks, and provided a deterministic application-layer exchange example.
- Added a reproducible reference integration package with manifest, ICD,
  message trace, conformance results, and verification limitations.

## [0.7.0] - 2026-12-13

- Added enterprise governance, conformance, release, assurance, compliance,
  operations, and ecosystem profiles.
- Added conformance certificates and laboratory independence controls.
- Added signed release manifests, SBOM/provenance records, and support lifecycle requirements.
- Added ecosystem implementation, independent interoperability, and 1.0 readiness gates.
- Added enterprise procurement, SLA, export, privacy, retention, accessibility,
  threat-model, and audit requirements.

## [0.6.0] - 2026-12-13

- Added deterministic profile compatibility and interface-control negotiation rules.
- Added JSON Schemas for unified ICD records, commands, and conformance vectors.
- Added executable positive and negative interoperability conformance vectors.
- Added modular refueling, payload exchange, inspection, and manipulation servicing profiles.
- Added lifecycle requirements for inspection, wear, calibration, contamination, maintenance, and retirement.
- Added an optional hardened-security profile covering algorithm agility and trust rollover.
- Added command registry definitions and compatibility validation tooling.
- Added governance ratification criteria and interim patent disclosure controls.

## [0.5.0] - 2026-12-12

- Added the scalable OSI grapple interface and initial data/low-voltage auxiliary-power service profile.
- Added the Ethernet/TCP/JSON reference transport binding.
- Added JSON Schemas, versioned registries, sample records, state-machine data, and an executable reference validator/simulator.
- Added governance and patent-policy notices; patent licensing remains intentionally undecided.
- Added a parameterized engineering-limits process instead of inventing universal numeric limits.

## [0.4.0] - 2026-12-12

- Added independent identity and capability-discovery, data/telemetry, time/ordering, security, and environmental compatibility profiles.
- Added profile-dependency rules and expanded the controlled requirement verification matrix.
- Defined session negotiation, data quality, command authorization, time validity, and environmental record concepts.
- Clarified that mission-specific limits remain controlled by mission interface documents.

## [0.3.0] - 2026-12-12

- Added normative language, requirement identification, verification, revision, and change-control rules.
- Added a controlled requirement verification matrix.
- Added a servicing operations profile covering rendezvous through separation and abort coordination.
- Expanded mechanical, electrical, software, and verification profile requirements and records.
- Removed unsupported conformance-level labels and clarified that OSI does not certify or authorize missions.
- Reframed external NASA and IDSS references as candidate research sources pending exact revision review.

## [0.2.0] - 2026-12-12

- Added a NASA-alignment research crosswalk and source register.
- Expanded general safety, rendezvous, fault, and verification requirements.
- Tightened mechanical datum, capture-envelope, and separation requirements.
- Added electrical hazard control and safe-power state requirements.
- Added software identification, telemetry, command, watchdog, and fault-injection requirements.
- Versioned the draft baseline as 0.2.0.

## [0.1.0] - 2026-12-12

- Established the initial specification-first repository structure.
- Added a base OSI specification with scope, profiles, general requirements, and definitions.
- Added draft baseline content for mechanical, electrical, software, and verification parts.
- Added interface records, state models, requirement identifiers, and conformance levels.
- Added contributor and reference-material guidance.
- Changed the repository license to Creative Commons Attribution 4.0 International.
