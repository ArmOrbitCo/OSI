<div align="center">

# OPEN SERVICING INTERFACE

## OSI

**An open standard for interoperable spacecraft servicing.**

Defining how spacecraft are designed to be serviced, inspected, maintained, and operated cooperatively in orbit.

<p>
<img src="https://img.shields.io/badge/Status-Under%20Development-orange?style=flat-square" alt="Status"/>
<img src="https://img.shields.io/badge/Domain-Space%20Servicing-34495e?style=flat-square" alt="Domain"/>
<img src="https://img.shields.io/badge/Standard-Open-2ea44f?style=flat-square" alt="Open Standard"/>
<img src="https://img.shields.io/badge/Version-0.4.0-blue?style=flat-square" alt="Version"/>
</p>

</div>

## Overview

The Open Servicing Interface (OSI) is an open, modular interface standard for cooperative spacecraft servicing. Its draft profiles cover mechanical and electrical interfaces, mission operations, identity, data, time, security, environmental compatibility, and verification.

OSI establishes common interface contracts between servicing clients and compatible spacecraft, reducing integration complexity and enabling interoperability across orbital servicing systems.

The standard defines the physical connections, electrical requirements, software protocols, and verification procedures necessary to build compatible servicing infrastructure.

**The objective is simple:** make spacecraft servicing interoperable by design.

## Specification

OSI defines interoperable technical profiles and controlled specification documents:

| Profile or document | Scope |
|---|---|
| Mechanical | Geometry, alignment, capture, loads, and separation |
| Electrical | Pin maps, power, signals, grounding, and protection |
| Operations | Mission phases, authority, abort, and cross-interface coordination |
| Software | Discovery, messages, commands, state, faults, and security |
| Identity and Discovery | Endpoint identity and capability negotiation |
| Data and Telemetry | Typed measurements, events, and fault records |
| Time and Ordering | Timestamps, sequencing, and command expiry |
| Security | Trust, authentication, authorization, and audit |
| Environment | Environmental envelopes and materials compatibility |
| Verification and Validation | Verification plans, evidence, and conformance statements |
| Normative Control | Requirement language, change control, and versioning |

- [Specification Overview](specification/README.md)
- [Specification Control](specification/control.md)
- [Requirement Verification Matrix](specification/requirements.md)
- [Mechanical Interface](specification/mechanical/README.md)
- [Electrical Interface](specification/electrical/README.md)
- [Servicing Operations](specification/operations/README.md)
- [Software Interface](specification/software/README.md)
- [Identity and Capability Discovery](specification/identity/README.md)
- [Data and Telemetry](specification/data/README.md)
- [Time, Ordering, and Deadlines](specification/time/README.md)
- [Interface Security](specification/security/README.md)
- [Environmental and Materials Compatibility](specification/environment/README.md)
- [Verification and Validation](specification/verification/README.md)
- [Research and Reference Register](specification/references.md)

## Architecture

```text
       ┌──────────────────────────┐
       │     SERVICING CLIENT     │
       │                          │
       │   Robotic System         │
       │   Servicing Vehicle      │
       └────────────┬─────────────┘
                    │
                    ▼
    +-----------------------------------------+
    |       OPEN SERVICING INTERFACE          |
    | Mechanical / Electrical / Environment  |
    | Identity / Operations / Security       |
    | Software / Data / Time                 |
    | Verification and Validation            |
    +-----------------------------------------+
                     │
                     ▼
       ┌──────────────────────────┐
       │    SERVICED SPACECRAFT   │
       │                          │
       │   OSI-Compatible Vehicle │
       └──────────────────────────┘
```

<sub><i>Conceptual architecture. Subject to specification development.</i></sub>

## Repository Structure

```text
osi/
├── specification/
│   ├── mechanical/
│   ├── electrical/
│   ├── operations/
│   ├── identity/
│   ├── data/
│   ├── time/
│   ├── security/
│   ├── environment/
│   ├── software/
│   ├── verification/
│   ├── control.md
│   ├── requirements.md
│   └── references.md
├── reference/
│   ├── cad/
│   ├── schematics/
│   └── implementations/
├── test-harness/
│   ├── tests/
│   ├── simulator/
│   └── compliance/
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

## Development Status

| Component | Status |
|---|---|
| Specification Edition | 0.4.0 Draft |
| Mechanical / Electrical / Operations Profiles | Draft |
| Software Profile | Draft |
| Verification and Validation | Draft |
| Reference Implementations | Planned |

OSI is under active development. Draft requirements and example records are not operational authorization or certification.

## Contributing

OSI is intended to be developed as an open technical standard. Contributions from spacecraft manufacturers, orbital servicing providers, robotics developers, aerospace engineers, and research institutions are welcome.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution process and review expectations.

## Licensing

| Component | License |
|---|---|
| Specifications and Documentation | CC-BY-4.0 |

See [LICENSE](LICENSE) for the full license text.

---

<div align="center">

**An ArmOrbitCo Initiative**

<i>Open interfaces. Interoperable spacecraft. Sustainable orbital infrastructure.</i>

</div>
