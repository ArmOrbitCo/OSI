<div align="center">

# OPEN SERVICING INTERFACE

## OSI

**An open standard for interoperable spacecraft servicing.**

Defining how spacecraft are designed to be serviced, inspected, maintained, and operated cooperatively in orbit.

<p>
<img src="https://img.shields.io/badge/Status-Under%20Development-orange?style=flat-square" alt="Status"/>
<img src="https://img.shields.io/badge/Domain-Space%20Servicing-34495e?style=flat-square" alt="Domain"/>
<img src="https://img.shields.io/badge/Standard-Open-2ea44f?style=flat-square" alt="Open Standard"/>
<img src="https://img.shields.io/badge/Version-0.2.0-blue?style=flat-square" alt="Version"/>
</p>

</div>

## Overview

The Open Servicing Interface (OSI) is an open mechanical, electrical, and software interface standard developed to enable cooperative spacecraft servicing.

OSI establishes a common interface between servicing clients and compatible spacecraft, reducing integration complexity and enabling interoperability across orbital servicing systems.

The standard defines the physical connections, electrical requirements, software protocols, and verification procedures necessary to build compatible servicing infrastructure.

**The objective is simple:** make spacecraft servicing interoperable by design.

## Specification

OSI is organized into four interoperable layers:

| Interface Layer | Scope |
|---|---|
| Mechanical | Connectors, geometry, alignment, and keep-out zones |
| Electrical | Pin assignments, power, and electrical characteristics |
| Software | Commands, protocols, telemetry, and state reporting |
| Verification | Test harnesses, simulations, and compliance testing |

- [Specification Overview](specification/README.md)
- [Mechanical Interface](specification/mechanical/README.md)
- [Electrical Interface](specification/electrical/README.md)
- [Software Interface](specification/software/README.md)
- [Verification and Test Harness](specification/verification/README.md)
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
    ╔════════════════════════════════╗
    ║                                ║
    ║   OPEN SERVICING INTERFACE     ║
    ║                                ║
    ║   ┌────────────────────────┐   ║
    ║   │   Mechanical Layer     │   ║
    ║   ├────────────────────────┤   ║
    ║   │   Electrical Layer     │   ║
    ║   ├────────────────────────┤   ║
    ║   │   Software Layer       │   ║
    ║   ├────────────────────────┤   ║
    ║   │   Verification Layer   │   ║
    ║   └────────────────────────┘   ║
    ║                                ║
    ╚════════════════╤═══════════════╝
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
│   ├── software/
│   └── verification/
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
| Mechanical Specification | Draft |
| Electrical Specification | Draft |
| Software Specification | Draft |
| Reference Implementations | Planned |
| Verification Framework | Draft |

OSI is under active development. Specifications and reference implementations will be published progressively.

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
