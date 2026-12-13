# Interface Security

**Part:** OSI-SEC-1
**Edition:** 0.10.0
**Status:** Draft

## 1. Purpose and Boundary

This profile defines security properties for identity, sessions, command authority, and audit records at the OSI boundary. It does not mandate a cryptographic algorithm, key length, or key-distribution system. The implementation and mission security authorities select algorithms and assurance targets in a controlled security plan.

Security controls do not replace safety interlocks. A correctly authenticated command MAY still be unsafe or unauthorized for the current operational state.

## 2. Security Objectives

OSI endpoints protect:

- authenticity of endpoint and command origin;
- integrity and freshness of state-changing messages;
- authorization of operations by role and current state;
- confidentiality where mission classification requires it;
- availability through bounded resource use and recoverable failure;
- traceability without recording secret credentials.

## 3. Session and Authorization Model

An endpoint is `UNTRUSTED`, `IDENTIFIED`, `AUTHENTICATED`, `AUTHORIZED`, or `REVOKED`. Authentication establishes an endpoint identity; authorization determines whether that identity MAY request a specific operation in the current state. Authorization is checked at execution time, not only at session setup.

Roles are assigned by the mission security authority. At minimum, the mission SHALL define observer, operator, and safety/abort authority semantics. The profile does not make these roles interchangeable or grant authority by endpoint identity alone.

## 4. Requirements

- `OSI-SEC-001`: A security plan SHALL identify protected assets, trust boundaries, threat assumptions, mission roles, and required security properties for every declared profile.
- `OSI-SEC-002`: An endpoint SHALL authenticate peer identity before accepting state-changing commands.
- `OSI-SEC-003`: State-changing messages SHALL be protected against unauthorized modification and replay using a mission-approved mechanism.
- `OSI-SEC-004`: Authorization SHALL be checked for each state-changing operation against authenticated identity, assigned role, current state, and command parameters.
- `OSI-SEC-005`: A failure to authenticate, verify integrity, or establish freshness SHALL fail closed for state-changing operations.
- `OSI-SEC-006`: Emergency abort behavior SHALL have an explicitly analyzed security and availability design; it SHALL NOT silently bypass authentication or safety policy.
- `OSI-SEC-007`: Credential provisioning, ownership, rotation, revocation, recovery, and end-of-life destruction SHALL be defined by the mission security plan.
- `OSI-SEC-008`: An endpoint SHALL reject revoked, expired, unknown, or out-of-scope credentials and report the failure without revealing secret material.
- `OSI-SEC-009`: Security logs SHALL record identity, operation, authorization result, time quality, and outcome without storing credentials or reusable authenticators.
- `OSI-SEC-010`: An implementation SHALL define recovery behavior for loss of trust service, credential compromise, integrity failure, and security-monitor failure.
- `OSI-SEC-011`: Confidentiality SHALL be applied when required by mission data classification; the selected mechanism and protected data scope SHALL be documented.
- `OSI-SEC-012`: Security controls SHALL be verified against malformed, replayed, unauthorized, revoked, and integrity-failed messages.
- `OSI-SEC-013`: A software or configuration update affecting trust decisions SHALL be authenticated, integrity-checked, authorized, and auditable.
- `OSI-SEC-014`: Resource exhaustion controls SHALL bound message size, session count, retry rate, and unauthenticated work according to the transport binding.

## 5. Security Record

```yaml
osi_security:
  profile: "OSI-SEC-1"
  security_plan: "controlled-security-plan-reference"
  trust_anchors: "controlled-key-management-reference"
  command_authentication: "mission-approved-mechanism-reference"
  replay_protection: "OSI-TIME-1-session-ordering"
  roles: "mission-authority-matrix-reference"
  confidentiality_required: "mission-data-classification-reference"
  incident_recovery: "controlled-procedure-reference"
```

This record identifies controlled documents; it MUST NOT contain secret keys, private key material, passwords, or reusable authentication tokens.
