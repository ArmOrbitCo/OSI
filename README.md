<div align="center">

# OPEN SERVICING INTERFACE

## OSI

**An open standard for interoperable spacecraft servicing.**

Defining how spacecraft are designed to be serviced, inspected, maintained, and operated cooperatively in orbit.

<p>
<img src="https://img.shields.io/badge/Status-Under%20Development-orange?style=flat-square" alt="Status"/>
<img src="https://img.shields.io/badge/Domain-Space%20Servicing-34495e?style=flat-square" alt="Domain"/>
<img src="https://img.shields.io/badge/Standard-Open-2ea44f?style=flat-square" alt="Open Standard"/>
</p>

</div>

## Overview

The Open Servicing Interface (OSI) is an open mechanical, electrical, and software interface standard developed to enable cooperative spacecraft servicing.

OSI establishes a common interface between servicing clients and compatible spacecraft, reducing integration complexity and enabling interoperability across orbital servicing systems.

The standard defines the physical connections, electrical requirements, software protocols, and verification procedures necessary to build compatible servicing infrastructure.

**The objective is simple:** make spacecraft servicing interoperable by design.

## Interface Architecture

| Interface Layer | Scope |
|---|---|
| Mechanical | Connectors, geometry, alignment, and keep-out zones |
| Electrical | Pin assignments, power, and electrical characteristics |
| Software | Commands, protocols, telemetry, and state reporting |
| Verification | Test harnesses, simulations, and compliance testing |

## Core Specifications

### 01 — Mechanical Interface

Defines the physical interaction between a servicing client and a compatible spacecraft.

- Mechanical connector geometry
- Alignment and engagement references
- Structural interface requirements
- Keep-out zones
- Mechanical compatibility requirements

### 02 — Electrical Interface

Defines the electrical connections and power-related requirements.

- Connector pin assignments
- Electrical characteristics
- Power interface definitions
- Grounding and isolation
- Electrical safety requirements

### 03 — Software Interface

Defines the communication and command structure used by servicing clients.

- Command set and message definitions
- Communication protocols
- State and status reporting
- Fault handling
- Interface discovery and compatibility

### 04 — Verification and Test Harness

Defines how implementations are validated against the standard.

- Interface compliance tests
- Reference test harness
- Protocol validation
- Simulation interfaces
- Conformance reporting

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
├── interfaces/
│   ├── connectors/
│   ├── commands/
│   └── messages/
├── reference/
│   ├── cad/
│   ├── schematics/
│   └── implementations/
├── test-harness/
│   ├── tests/
│   ├── simulator/
│   └── compliance/
├── docs/
├── LICENSES/
└── README.md
```

## Development Status

| Component | Status |
|---|---|
| Mechanical Specification | Planned |
| Electrical Specification | Planned |
| Software Specification | Planned |
| Reference Implementations | Planned |
| Verification Framework | Planned |

OSI is under active development. Specifications and reference implementations will be published progressively.

## Contributing

OSI is intended to be developed as an open technical standard.

Contributions are welcome from:

- Spacecraft manufacturers
- Orbital servicing providers
- Robotics developers
- Aerospace engineers
- Research institutions

Technical proposals, specification reviews, reference implementations, and verification tools are welcome.

## Licensing

| Component | License |
|---|---|
| Mechanical and Electrical Designs | CERN-OHL-P-2.0 |
| Software and Test Harness | Apache-2.0 |
| Documentation and Specifications | CC-BY-4.0 |

See the individual license files for applicable terms.

---

<div align="center">

**An ArmOrbitCo Initiative**

<i>Open interfaces. Interoperable spacecraft. Sustainable orbital infrastructure.</i>

</div>
