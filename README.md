Open Servicing Interface (OSI)

<div align="center">

<h3>An open standard for interoperable spacecraft servicing.</h3>

<p>
Defining how spacecraft are designed to be serviced, inspected,<br/>
maintained, and operated cooperatively in orbit.
</p>

<p>
<a href="#overview">Overview</a> ·
<a href="#specification">Specification</a> ·
<a href="#architecture">Architecture</a> ·
<a href="#getting-started">Getting Started</a> ·
<a href="#contributing">Contributing</a>
</p>

<p>
<img src="https://img.shields.io/badge/Status-Under%20Development-orange?style=flat-square" alt="Status"/>
<img src="https://img.shields.io/badge/Domain-Space%20Servicing-34495e?style=flat-square" alt="Domain"/>
<img src="https://img.shields.io/badge/Standard-Open-2ea44f?style=flat-square" alt="Open Standard"/>
</p>

</div>

Overview

The Open Servicing Interface (OSI) is an open mechanical, electrical, and software interface standard designed to enable cooperative spacecraft servicing.

As orbital servicing capabilities evolve, interoperability between spacecraft, robotic systems, and servicing vehicles becomes increasingly important.

OSI establishes a common interface through which servicing clients can interact with compatible spacecraft, reducing integration complexity and enabling a more accessible servicing ecosystem.

Rather than requiring every servicing mission to develop proprietary interfaces, OSI provides a shared foundation for interoperability.

Design Principles
Interoperability — Establish common interfaces across spacecraft and servicing systems.
Modularity — Enable independent development of servicing clients and compatible spacecraft.
Extensibility — Allow the standard to evolve alongside new servicing technologies.
Verifiability — Provide testable requirements and reference implementations.
Openness — Make the specification publicly accessible and available for adoption.
Specification

OSI defines four primary interface domains.

01. Mechanical Interface

Defines the physical interaction between a servicing client and a compatible spacecraft.

Mechanical connector geometry
Alignment and engagement references
Structural interface requirements
Keep-out zones
Mechanical compatibility requirements
02. Electrical Interface

Defines the electrical connections and power-related requirements.

Connector pin assignments
Electrical characteristics
Power interface definitions
Grounding and isolation requirements
Electrical safety constraints
03. Software Interface

Defines the communication and command structure used by servicing clients.

Command set and message definitions
Communication protocols
State and status reporting
Fault handling
Interface discovery and compatibility
04. Verification & Test Harness

Defines how implementations can be tested against the standard.

Interface compliance tests
Reference test harness
Protocol validation
Simulation interfaces
Conformance reporting
Architecture

<div align="center">

<pre>
┌───────────────────────────────┐
│ SERVICING CLIENT │
│ │
│ Robotic System / Servicer │
└───────────────┬───────────────┘
│
│
╔═══════════════╧═══════════════╗
║ ║
║ OPEN SERVICING INTERFACE ║
║ ║
║ ┌───────────────────────┐ ║
║ │ Mechanical Layer │ ║
║ ├───────────────────────┤ ║
║ │ Electrical Layer │ ║
║ ├───────────────────────┤ ║
║ │ Software Layer │ ║
║ ├───────────────────────┤ ║
║ │ Verification Layer │ ║
║ └───────────────────────┘ ║
║ ║
╚═══════════════╤═══════════════╝
│
│
┌───────────────┴───────────────┐
│ SERVICED SPACECRAFT │
│ │
│ OSI-Compatible Spacecraft │
└───────────────────────────────┘
</pre>

Conceptual architecture — subject to specification development.

</div>

Repository Structure
text
osi/
├── specification/
│   ├── mechanical/
│   ├── electrical/
│   ├── software/
│   └── verification/
│
├── interfaces/
│   ├── connectors/
│   ├── commands/
│   └── messages/
│
├── reference/
│   ├── cad/
│   ├── schematics/
│   └── implementations/
│
├── test-harness/
│   ├── tests/
│   ├── simulator/
│   └── compliance/
│
├── docs/
├── LICENSES/
└── README.md

Getting Started

OSI is currently under development.

The repository will progressively contain:

Interface specifications and requirements.
Mechanical and electrical reference designs.
Software interface definitions.
Reference implementations.
Verification tools and compliance tests.

Implementers should treat published specifications as authoritative only where explicitly marked as released.

Contributing

OSI is intended to be developed as an open technical standard.

Contributions are welcome from spacecraft manufacturers, servicing providers, robotics developers, researchers, and other interested parties.

Potential contributions include:

Interface proposals
Technical reviews
Reference implementations
Test cases and verification tools
Documentation improvements

Please open an issue before proposing substantial changes to the specification.

Licensing

OSI uses licenses appropriate to each technical domain:

Component	License
Mechanical & Electrical Designs	CERN-OHL-P-2.0
Software & Test Harness	Apache-2.0
Documentation & Specifications	CC-BY-4.0

See the respective license files for details.

About

<div align="center">

ArmOrbitCo

Developing open infrastructure for the future of orbital servicing.

Open interfaces. Interoperable spacecraft. Sustainable orbital infrastructure.

</div>

<div align="center">
<sub>Open Servicing Interface (OSI) · An ArmOrbitCo initiative</sub>
</div>
