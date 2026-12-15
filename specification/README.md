# OSI Specification

**Specification:** Open Servicing Interface (OSI)

**Edition:** 0.10.0
**Status:** Draft

## 1. Scope

OSI defines interoperable mechanical, electrical, operational, and software interfaces for cooperative spacecraft servicing, together with verification and specification-control rules.

OSI does not prescribe a spacecraft design, mission profile, GNC algorithm, capture strategy, numerical interface dimensions, electrical ratings, or safety-critical control implementation. Mission-specific values and flight rules are established in controlled, mutually agreed interface and mission documents. Conformance to OSI alone does not establish that a mission is safe or authorized.

## 2. Controlled Documents

- [Specification Control and Normative Conventions](control.md)
- [Requirement Verification Matrix](requirements.md)
- [Research and Reference Register](references.md)
- [Command Lifecycle and Retry Semantics](software/command-lifecycle.md)
- [Implementer Guide](implementer-guide.md)

## 3. Normative References

- RFC 2119, *Key words for use in RFCs to Indicate Requirement Levels*
- RFC 8174, *Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words*
- RFC 3339, *Date and Time on the Internet: Timestamps*
- RFC 8446, *The Transport Layer Security (TLS) Protocol Version 1.3*
- RFC 9293, *Transmission Control Protocol (TCP)*
- RFC 8259, *The JavaScript Object Notation (JSON) Data Interchange Format*

OSI adopts RFC 2119/8174 requirement language as controlled in [Specification Control](control.md). Other sources listed in the reference register are informative unless invoked by a specific requirement and pinned to an exact edition.

## 4. Terms and Definitions

- **Compatible spacecraft:** A spacecraft that exposes one or more OSI interface profiles.
- **Conformance:** Demonstrated satisfaction of all applicable requirements of a declared OSI profile, including recorded deviations.
- **Interface control document (ICD):** A controlled, mutually agreed document defining mission-specific interface values and responsibilities.
- **Mission authority:** The organization or role authorized to approve operational rules and accept mission risk.
- **Serviced vehicle:** The spacecraft or vehicle that presents an interface for servicing.
- **Servicing client:** The cooperative vehicle or robotic system that performs or enables a servicing operation.
- **OSI interface:** The collection of mechanical, electrical, and software capabilities used for a servicing operation.
- **Interface profile:** A named, versioned subset of OSI requirements that implementations MAY declare.
- **Safety-critical function:** A function whose failure or erroneous actuation MAY result in unacceptable mission or personnel harm.
- **Test evidence:** Recorded measurements, observations, or reports demonstrating a requirement's verification result.

## 5. System Model

```text
SERVICING CLIENT                     COMPATIBLE SPACECRAFT
+------------------+                 +---------------------+
| Mission logic    |                 | Spacecraft logic    |
| Robot/control    |                 | Payload/health      |
+--------+---------+                 +----------+----------+
         |                                      |
         +----------- OSI boundary --------------+
         Mechanical | Electrical | Operations | Software
```

The OSI boundary defines interface behavior only. Vehicle-internal architecture and mission control remain outside OSI except where their behavior is observable at that boundary.

## 6. Interface Profiles

Requirement `OSI-GEN-001` requires an implementation to declare its OSI edition and the profile identifiers it supports.

| Profile | Minimum Requirement |
|---|---|
| `OSI-MECH-1` | Mechanical Interface v0.10.0 |
| `OSI-ELEC-1` | Electrical Interface v0.10.0 |
| `OSI-ELEC-CORE-1` | Core data and low-voltage auxiliary power service |
| `OSI-OPS-1` | Servicing Operations Interface v0.10.0 |
| `OSI-GRP-1` | Scalable grapple interface |
| `OSI-CORE-1` | Integrated cooperative grapple-servicing profile |
| `OSI-ID-1` | Identity and Capability Discovery v0.10.0 |
| `OSI-DATA-1` | Data and Telemetry Model v0.10.0 |
| `OSI-TIME-1` | Time, Ordering, and Deadlines v0.10.0 |
| `OSI-SEC-1` | Interface Security v0.10.0 |
| `OSI-ENV-1` | Environmental and Materials Compatibility v0.10.0 |
| `OSI-SW-1` | Software Interface v0.10.0 |
| `OSI-ETH-TCP-1` | Ethernet/TCP/JSON reference binding |
| `OSI-VV-1` | Verification and Validation v0.10.0 |
| `OSI-COMPAT-1` | Profile and ICD compatibility negotiation |
| `OSI-LIFE-1` | Interface lifecycle and sustained compatibility |
| `OSI-SEC-HARD-1` | Hardened security controls |
| `OSI-SRV-REFUEL-1` | Fluid or propellant transfer |
| `OSI-SRV-PAYLOAD-1` | Payload exchange and carrier handling |
| `OSI-SRV-INSPECT-1` | Cooperative inspection and sensing |
| `OSI-SRV-MANIP-1` | Robotic manipulation and tool exchange |
| `OSI-GOV-1` | Enterprise governance and ratification |
| `OSI-CONF-1` | Conformance laboratories and certificates |
| `OSI-REL-1` | Release, support, errata, and deprecation lifecycle |
| `OSI-ASSURE-1` | Safety, security, supply-chain, and audit assurance |
| `OSI-COMPLY-1` | Jurisdiction, export, privacy, retention, and accessibility |
| `OSI-ENTERPRISE-1` | Procurement, SLA, migration, and operations |
| `OSI-ECO-1` | Ecosystem, SDK, testbed, and implementer registry |
| `OSI-SW-CMD-1` | Command transaction lifecycle and retry semantics |

A profile declaration is not a guarantee of mission compatibility beyond the requirements it contains. Requirement `OSI-GEN-004` requires the parties to compare their controlled interface records and applicable revisions before integration or operation.

The dependency rules in `OSI-GEN-018`–`OSI-GEN-022` define the required profile combinations. A profile revision MUST NOT be interpreted independently of its dependencies.

## 7. General Requirements

- `OSI-GEN-001`: Each implementation SHALL declare the OSI edition and every supported profile.
- `OSI-GEN-002`: An implementation SHALL reject unsupported or ambiguous profile versions without initiating a state-changing operation.
- `OSI-GEN-003`: Each implementation SHALL provide the interface records required by every declared profile.
- `OSI-GEN-004`: The parties SHALL resolve interface-record incompatibilities before integration or operational use.
- `OSI-GEN-005`: The mission SHALL identify and control hazards for rendezvous, approach, capture, mating, servicing, separation, and post-separation phases.
- `OSI-GEN-006`: The mission SHALL define the safe disposition of the interface for every operational phase.
- `OSI-GEN-007`: A loss of communication, ambiguous command, or invalid interface state SHALL inhibit affected state-changing operations.
- `OSI-GEN-008`: Hazard analysis SHALL account for stored mechanical, electrical, thermal, and propulsion energy relevant to servicing.
- `OSI-GEN-009`: The mission SHALL define collision-avoidance and abort criteria independently of the OSI command path.
- `OSI-GEN-010`: Safety-critical software functions SHALL have a documented safety classification and traceable assurance activity.
- `OSI-GEN-011`: An implementation SHALL report interface faults using the fault information defined by the software profile.
- `OSI-GEN-012`: An extension SHALL NOT alter the meaning or behavior of a mandatory OSI field, state, or operation.
- `OSI-GEN-013`: A conformance statement SHALL identify every unmet, excluded, or deviated requirement.
- `OSI-GEN-014`: OSI conformance SHALL NOT be represented as mission authorization, safety approval, or certification by NASA or another authority.
- `OSI-GEN-015`: Published physical quantities SHALL use SI units or include an explicit conversion and uncertainty.
- `OSI-GEN-016`: An implementation SHALL NOT infer unspecified interface values from examples or reference implementations.
- `OSI-GEN-017`: An interface identifier SHALL NOT be reassigned to a different interface meaning within a controlled profile.
- `OSI-GEN-018`: An implementation declaring `OSI-SW-1` SHALL also declare compatible revisions of `OSI-ID-1`, `OSI-DATA-1`, `OSI-TIME-1`, and `OSI-SEC-1`.
- `OSI-GEN-019`: An implementation declaring `OSI-OPS-1` SHALL also declare compatible revisions of `OSI-ID-1`, `OSI-TIME-1`, and `OSI-SEC-1`.
- `OSI-GEN-020`: Flight hardware declaring `OSI-MECH-1` or `OSI-ELEC-1` SHALL declare `OSI-ENV-1`, whose record SHALL identify each environmental domain as applicable or justified `NOT_APPLICABLE`.
- `OSI-GEN-021`: A value shared by multiple profile records SHALL have the same value, unit, validity, and document revision in every record that references it.
- `OSI-GEN-022`: An extension SHALL use an authority-scoped identifier and SHALL NOT redefine a mandatory OSI field, state, requirement, or operation.
- `OSI-GEN-023`: An implementation declaring `OSI-GRP-1` SHALL declare compatible `OSI-MECH-1`, `OSI-OPS-1`, `OSI-ID-1`, `OSI-DATA-1`, `OSI-TIME-1`, `OSI-SEC-1`, `OSI-ENV-1`, and `OSI-VV-1` profiles.
- `OSI-GEN-024`: An implementation declaring `OSI-ELEC-CORE-1` SHALL declare compatible `OSI-ELEC-1`, `OSI-ID-1`, `OSI-TIME-1`, `OSI-SEC-1`, `OSI-ENV-1`, and `OSI-VV-1` profiles.
- `OSI-GEN-025`: An implementation declaring `OSI-ETH-TCP-1` SHALL declare compatible `OSI-SW-1`, `OSI-ID-1`, `OSI-DATA-1`, `OSI-TIME-1`, `OSI-SEC-1`, and `OSI-VV-1` profiles.
- `OSI-GEN-026`: An implementation declaring a servicing profile SHALL declare compatible revisions of its required profile dependencies through `OSI-COMPAT-1`.
- `OSI-GEN-027`: An implementation declaring `OSI-LIFE-1` SHALL preserve configuration identity and lifecycle evidence across integration, maintenance, and retirement.
- `OSI-GEN-028`: An implementation declaring `OSI-SEC-HARD-1` SHALL satisfy `OSI-SEC-1` and its trust-rollover, incident-recovery, and degraded-trust requirements.
- `OSI-GEN-029`: An implementation declaring `OSI-SRV-REFUEL-1` SHALL satisfy applicable mechanical, electrical, operations, environment, lifecycle, security, data, time, and verification profiles.
- `OSI-GEN-030`: An implementation declaring `OSI-SRV-PAYLOAD-1` SHALL satisfy applicable mechanical, electrical, operations, environment, lifecycle, security, data, time, and verification profiles.
- `OSI-GEN-031`: An implementation declaring `OSI-SRV-INSPECT-1` SHALL satisfy applicable mechanical, operations, environment, security, data, time, and verification profiles.
- `OSI-GEN-032`: An implementation declaring `OSI-SRV-MANIP-1` SHALL satisfy applicable mechanical, electrical, operations, environment, lifecycle, security, data, time, and verification profiles.
- `OSI-GEN-033`: An implementation declaring `OSI-GOV-1` SHALL publish governance decisions, conflicts, appeals, and release authority.
- `OSI-GEN-034`: An implementation declaring `OSI-CONF-1` SHALL bind conformance claims to exact implementation, configuration, edition, profiles, evidence, laboratory, and validity.
- `OSI-GEN-035`: An implementation declaring `OSI-REL-1` SHALL publish immutable release artifacts, support status, errata, deprecation, and known issues.
- `OSI-GEN-036`: An implementation declaring `OSI-ASSURE-1` SHALL publish applicable assurance, SBOM, provenance, signature, threat-model, audit, and remediation evidence.
- `OSI-GEN-037`: An implementation declaring `OSI-COMPLY-1` SHALL identify applicable jurisdictional review and evidence retention controls.
- `OSI-GEN-038`: An implementation declaring `OSI-ENTERPRISE-1` SHALL publish procurement, support, migration, incident, observability, and liability boundaries.
- `OSI-GEN-039`: An implementation declaring `OSI-ECO-1` SHALL maintain machine-readable implementation, support, interoperability, and limitation records.
- `OSI-GEN-040`: An implementation declaring `OSI-SW-CMD-1` SHALL also declare compatible `OSI-SW-1`, `OSI-ID-1`, `OSI-TIME-1`, `OSI-SEC-1`, and `OSI-VV-1` profiles.

## 8. Parts

| Part | Status | Purpose |
|---|---|---|
| [Mechanical](mechanical/README.md) | Draft | Physical interface geometry and engagement |
| [Electrical](electrical/README.md) | Draft | Electrical connections and power characteristics |
| [Core Electrical Profile](electrical/core-profile.md) | Draft | Data and auxiliary-power service contract |
| [Integrated Core Profile](core-profile.md) | Draft | End-to-end cooperative servicing baseline |
| [Engineering Limits](engineering-limits.md) | Draft | Required definition and evidence for mission values |
| [Operations](operations/README.md) | Draft | Cross-interface mission phases and operational coordination |
| [Grapple](grapple/README.md) | Draft | Scalable client-effector and target-fixture contract |
| [Software](software/README.md) | Draft | Commands, protocols, and state reporting |
| [Ethernet/TCP Binding](software/bindings/ethernet-tcp.md) | Draft | Reference network transport |
| [Identity and Discovery](identity/README.md) | Draft | Endpoint identity and capability negotiation |
| [Data and Telemetry](data/README.md) | Draft | Typed measurements, events, and fault records |
| [Time and Ordering](time/README.md) | Draft | Timestamps, sequencing, and command expiry |
| [Security](security/README.md) | Draft | Trust, authentication, authorization, and audit |
| [Environment](environment/README.md) | Draft | Environmental envelopes and materials compatibility |
| [Verification and Validation](verification/README.md) | Draft | Verification evidence and conformance statements |
| [Enterprise Operations](enterprise/operations.md) | Draft | Production deployment, change control, continuity, and recovery |
| [Implementer Guide](implementer-guide.md) | Informative | Practical profile selection, implementation sequence, and test guidance |

## 9. Document Conventions

- Requirement terms are governed by [Specification Control](control.md).
- Physical quantities follow `OSI-GEN-015`.
- Unspecified values follow `OSI-GEN-016`.
- Interface identifiers follow `OSI-GEN-017`.
- Requirement identifiers and verification methods are indexed in the [Requirement Verification Matrix](requirements.md).

## 10. Versioning

Versioning and release controls are defined in [Specification Control](control.md). Edition 0.x remains a pre-release series and MAY change incompatibly.
