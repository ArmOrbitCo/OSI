# OSI Specification

**Specification:** Open Servicing Interface (OSI)

**Edition:** 0.2.0
**Status:** Draft baseline

## 1. Scope

OSI defines an interoperable interface for cooperative spacecraft servicing. It describes the mechanical, electrical, software, and verification requirements between a servicing client and a compatible spacecraft.

OSI does not prescribe a spacecraft design, servicing mission profile, capture strategy, or safety-critical control implementation. A conforming system must satisfy the requirements of the selected OSI capability profile and the applicable mission's hazard controls.

## 2. Normative References

- RFC 2119, Key words for use in RFCs to Indicate Requirement Levels
- ISO 80000-1, Quantities and units
- ISO 8601, Date and time representations

Normative references shall be interpreted with their published revisions unless a specific date or revision is identified.

## 3. Terms and Definitions

- **Compatible spacecraft:** A spacecraft that exposes one or more OSI interface profiles.
- **Conformance:** The degree to which an implementation satisfies the requirements of a declared OSI profile.
- **Servicing client:** The cooperative vehicle or robotic system that performs or enables a servicing operation.
- **OSI interface:** The collection of mechanical, electrical, and software capabilities used for a servicing operation.
- **Interface profile:** A named, versioned subset of OSI requirements that implementations may declare.
- **Safety-critical function:** A function whose failure or erroneous actuation may result in unacceptable mission or personnel harm.
- **Test evidence:** Recorded measurements, observations, or reports demonstrating a requirement's verification result.

## 4. System Model

```text
SERVICING CLIENT                     COMPATIBLE SPACECRAFT
+------------------+                 +---------------------+
| Mission logic    |                 | Spacecraft logic    |
| Robot/control    |                 | Payload/health      |
+--------+---------+                 +----------+----------+
         |                                      |
         +----------- OSI interface ------------+
              Mechanical  Electrical  Software
```

The mechanical, electrical, and software layers must be independent of one another in this specification but remain coordinated by a declared profile.

## 5. Interface Profiles

An implementation shall declare its OSI edition and the profile identifiers it supports.

| Profile | Minimum Requirement |
|---|---|
| `OSI-MECH-1` | Mechanical Interface v0.2.0 |
| `OSI-ELEC-1` | Electrical Interface v0.2.0 |
| `OSI-SW-1` | Software Interface v0.2.0 |
| `OSI-VERIFY-1` | Verification and Test Harness v0.2.0 |

A profile is not a guarantee of operational compatibility beyond the requirements listed in that profile.

## 6. General Requirements

- An implementation **shall** declare its OSI edition and supported interface profiles.
- An implementation **shall** reject unsupported or ambiguous interface versions without performing an unsafe action.
- An implementation **should** expose the minimum identifying information needed to verify compatibility.
- A safety-critical function **shall** be protected by independent mission-level fault management.
- The manufacturer **shall** identify and control hazards arising from rendezvous, approach, capture, mating, servicing, separation, and post-separation states.
- The system **shall** define a single authoritative safe state for each operational phase.
- A loss of contact, command ambiguity, or inability to establish a valid interface state **shall** inhibit unsafe actuation.
- Energy stored in propulsion, mechanism, thermal, or electrical systems **shall** be considered in every interface hazard analysis.
- The servicing mission **shall** maintain collision-avoidance and abort criteria independent of the interface command path.
- Each safety-critical software function **shall** have a software-safety classification and traceable assurance activity.
- An implementation **shall** preserve its last known safe state if interface communication is lost.
- An implementation **shall** report faults using the Software Interface fault model.
- Physical, electrical, or software additions **shall not** alter a mandatory OSI behavior or state.
- An implementation **shall** document any deviation from a mandatory requirement.

## Parts

| Part | Status | Purpose |
|---|---|---|
| [Mechanical](mechanical/README.md) | Draft | Physical interface geometry and engagement |
| [Electrical](electrical/README.md) | Draft | Electrical connections and power characteristics |
| [Software](software/README.md) | Draft | Commands, protocols, and state reporting |
| [Verification](verification/README.md) | Draft | Compliance tests and conformance reporting |

## Document Conventions

- Requirement keywords use the normative meanings of RFC 2119.
- Units use the International System of Units unless otherwise stated.
- Unspecified values must not be inferred from examples or reference implementations.
- Interface identifiers must remain stable within a major specification version.
- Section requirements are identified by stable identifiers such as `OSI-GEN-001`.

## Versioning

The specification is currently in development. Published revisions will use semantic versioning:

- **Major:** incompatible interface changes
- **Minor:** backward-compatible additions
- **Patch:** clarifications and corrections
