# Enterprise Procurement and Operations

**Part:** OSI-ENTERPRISE-1

**Edition:** 0.10.0 Draft

## Scope

This part defines how organizations may procure, deploy, migrate, operate,
document, and support OSI implementations.

## Mandatory Requirements

- `OSI-ENT-001`: An enterprise offer SHALL identify edition, profiles,
  configuration, certification status, support level, and known limitations.
- `OSI-ENT-002`: Procurement language SHALL distinguish conformance, safety,
  mission authorization, certification, and regulatory compliance.
- `OSI-ENT-003`: A deployment SHALL publish architecture, interfaces, trust
  boundaries, failover, observability, capacity, and recovery assumptions.
- `OSI-ENT-004`: A support contract SHALL define response severity, acknowledgement,
  workaround, fix, escalation, maintenance, and end-of-life commitments.
- `OSI-ENT-005`: Migration SHALL preserve interface records, evidence,
  configuration identity, profile revisions, and credential continuity.
- `OSI-ENT-006`: Training materials SHALL identify normative obligations,
  mission-specific values, prohibited assumptions, and maintenance responsibilities.
- `OSI-ENT-007`: Liability boundaries SHALL be documented contractually and SHALL
  not be represented as an OSI safety guarantee.
- `OSI-ENT-008`: Operational dashboards SHALL expose profile status, interface
  faults, trust state, lifecycle status, software revision, and evidence health.
- `OSI-ENT-009`: Backward compatibility SHALL be demonstrated for supported
  configurations or explicitly documented as a migration break.
- `OSI-ENT-010`: Operational incident handling SHALL preserve forensic evidence,
  notify affected parties, apply controlled remediation, and record disposition.

## Production Deployment and Continuity

The following requirements apply when an OSI implementation is placed into
mission or enterprise service. They establish operational controls, not
universal availability targets, mission approval, or flight qualification.

- `OSI-ENT-011`: An operational deployment SHALL maintain an approved baseline
  identifying each OSI-relevant hardware and software component, profile and
  ICD revision, configuration, trust material reference, and calibration state.
- `OSI-ENT-012`: Before enabling state-changing operations in a production
  deployment, the responsible authority SHALL approve a readiness record that
  identifies applicable verification results, open deviations, operational
  constraints, recovery procedures, and authorized configuration.
- `OSI-ENT-013`: A change to an approved operational baseline SHALL undergo
  documented impact analysis, authorization, applicable regression
  verification, and a tested rollback or safe-recovery procedure before
  deployment.
- `OSI-ENT-014`: An operational plan SHALL define measurable service and
  recovery objectives, monitoring intervals, alert thresholds, and response
  owners for each service whose loss can affect an OSI operation; values SHALL
  be mission- or deployment-specific.
- `OSI-ENT-015`: A deployment SHALL define observable degraded modes and
  controlled responses for loss of a required service, monitor, or dependency,
  including the conditions for inhibiting affected state-changing operations.
- `OSI-ENT-016`: After communication, service, or endpoint recovery, an
  implementation SHALL reconcile interface state and all unresolved command
  transactions before affected state-changing operations resume.
- `OSI-ENT-017`: A continuity plan SHALL define restoration sources, integrity
  checks, configuration compatibility checks, and authorized recovery steps
  for required operational records and configuration.
- `OSI-ENT-018`: A continuity plan SHALL define exercise intervals, and an
  organization SHALL perform applicable continuity and recovery exercises at
  those intervals and retain the tested configuration, observed results,
  discrepancies, and corrective-action disposition.
