<div align="center">

# OPEN SERVICING INTERFACE

## OSI

**An open standard for interoperable spacecraft servicing.**

Defining how spacecraft are designed to be serviced, inspected, maintained, and operated cooperatively in orbit.

<p>
<img src="https://img.shields.io/badge/Status-Under%20Development-orange?style=flat-square" alt="Status"/>
<img src="https://img.shields.io/badge/Domain-Space%20Servicing-34495e?style=flat-square" alt="Domain"/>
<img src="https://img.shields.io/badge/Standard-Open-2ea44f?style=flat-square" alt="Open Standard"/>
<img src="https://img.shields.io/badge/Version-0.10.0-blue?style=flat-square" alt="Version"/>
</p>

</div>

## Overview

The Open Servicing Interface (OSI) is an open, modular interface standard for cooperative spacecraft servicing. Its draft profiles cover mechanical and electrical interfaces, mission operations, identity, data, time, security, environmental compatibility, and verification.

OSI establishes common interface contracts between servicing clients and compatible spacecraft, reducing integration complexity and enabling interoperability across orbital servicing systems.

OSI is a specification, not a flight-ready product: its normative text defines
the interface contracts, while schemas, conformance tests, and reference peers
help implementers interpret and verify them. The included network peer and
simulator are development examples only; neither controls hardware nor provides
mission authorization or qualification evidence.

**The objective is simple:** make spacecraft servicing interoperable by design.

## Specification

OSI defines interoperable technical profiles and controlled specification documents:

| Profile or document | Scope |
|---|---|
| OSI-CORE-1 | Integrated grapple-servicing baseline |
| OSI-GRP-1 | Scalable client-effector and target-fixture contract |
| OSI-ELEC-CORE-1 | Data plus auxiliary power; ratings and pinout in the ICD |
| OSI-ETH-TCP-1 | Ethernet/TCP/JSON reference transport binding |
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
| Compatibility | Deterministic profile and interface-record negotiation |
| Lifecycle | Inspection, wear, calibration, contamination, and retirement |
| Hardened Security | Algorithm agility and trust rollover |
| Modular Servicing | Refueling, payload, inspection, and manipulation profiles |
| Enterprise Governance | Charter, voting, appeals, conflicts, and succession |
| Conformance | Laboratory, certificates, deviations, and interoperability |
| Assurance | Safety, security, SBOM, provenance, and audit evidence |
| Compliance | Export, privacy, retention, accessibility, and jurisdiction |
| Ecosystem | SDKs, reference implementations, testbeds, and registries |
| Command Lifecycle | Transaction status, retry safety, cancellation, and reconciliation |

- [Specification Overview](specification/README.md)
- [Implementer Guide](specification/implementer-guide.md)
- [Specification Control](specification/control.md)
- [Requirement Verification Matrix](specification/requirements.md)
- [Machine-Readable Requirement Registry](specification/requirements-registry.json)
- [Integrated Core Profile](specification/core-profile.md)
- [Scalable Grapple Interface](specification/grapple/README.md)
- [Mechanical Interface](specification/mechanical/README.md)
- [Electrical Interface](specification/electrical/README.md)
- [Core Electrical Profile](specification/electrical/core-profile.md)
- [Ethernet/TCP/JSON Binding](specification/software/bindings/ethernet-tcp.md)
- [Engineering Limits](specification/engineering-limits.md)
- [Servicing Operations](specification/operations/README.md)
- [Software Interface](specification/software/README.md)
- [Command Lifecycle and Retry Semantics](specification/software/command-lifecycle.md)
- [Reference Integration Package](examples/reference-integration/README.md)
- [Cross-Language Network Interoperability Demo](test-harness/NETWORK_INTEROP.md)
- [Identity and Capability Discovery](specification/identity/README.md)
- [Data and Telemetry](specification/data/README.md)
- [Time, Ordering, and Deadlines](specification/time/README.md)
- [Interface Security](specification/security/README.md)
- [Environmental and Materials Compatibility](specification/environment/README.md)
- [Verification and Validation](specification/verification/README.md)
- [Compatibility and Negotiation](specification/compatibility.md)
- [Lifecycle and Sustained Compatibility](specification/lifecycle/README.md)
- [Hardened Security](specification/security/hardened-profile.md)
- [Modular Servicing Profiles](specification/servicing/README.md)
- [Enterprise Readiness Gate](docs/ENTERPRISE_READINESS.md)
- [Enterprise Charter](specification/governance/enterprise-charter.md)
- [Conformance Program](specification/conformance/program.md)
- [Release Lifecycle](specification/lifecycle/releases.md)
- [Enterprise Assurance](specification/assurance/enterprise.md)
- [Compliance Controls](specification/compliance/README.md)
- [Enterprise Operations](specification/enterprise/operations.md)
- [Ecosystem Program](specification/ecosystem/README.md)
- [Research and Reference Register](specification/references.md)
- [Governance Proposal](GOVERNANCE.md)
- [Patent Policy Notice](PATENT_POLICY.md)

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

## Documentation

The complete specification is published as searchable, responsive HTML through
GitHub Pages. Pull requests build and validate the documentation, and merges to
`main` publish it.

Build locally:

```sh
python -m pip install -r requirements-docs.txt
mkdocs serve
```

Build a deployable static site:

```sh
mkdocs build --strict --clean --site-dir site
python test-harness/check_markdown_links.py
```

Every successful push to `main` publishes the generated static HTML to the
`rel/html` branch. The branch is suitable for downloading or for configuring a
static host. The Pages workflow can be run manually with **Actions → Build and
publish documentation → Run workflow**.

## Repository Structure

```text
osi/
├── specification/
│   ├── mechanical/
│   ├── electrical/
│   ├── grapple/
│   ├── operations/
│   ├── identity/
│   ├── data/
│   ├── time/
│   ├── security/
│   ├── environment/
│   ├── software/
│   ├── verification/
│   ├── control.md
│   ├── core-profile.md
│   ├── engineering-limits.md
│   ├── requirements.md
│   └── references.md
├── schemas/
├── registry/
├── examples/
├── reference/
│   ├── cad/
│   ├── schematics/
│   └── implementations/
├── test-harness/
│   ├── tests/
│   ├── reference_simulator.py
│   ├── tcp_framing.py
│   └── validate_osi.py
├── CONTRIBUTING.md
├── GOVERNANCE.md
├── LICENSE
├── PATENT_POLICY.md
└── README.md
```

## Development Status

| Component | Status |
|---|---|
| Specification Edition | 0.10.0 Enterprise Readiness Draft |
| Mechanical / Electrical / Operations Profiles | Draft |
| Software Profile | Draft |
| Verification and Validation | Draft |
| Reference Implementations | Development examples; not flight-ready |

## Security

Report suspected vulnerabilities privately using the
[security policy](SECURITY.md). Public implementation claims must not be
presented as safety qualification, mission authorization, or OSI conformance
accreditation.

OSI is under active development. Draft requirements and example records are not operational authorization or certification.

## Contributing

OSI is intended to be developed as an open technical standard. Contributions from spacecraft manufacturers, orbital servicing providers, robotics developers, aerospace engineers, and research institutions are welcome.

- [Contributing Guide](CONTRIBUTING.md)
- [Authors](AUTHORS.md)
- [Maintainers and governance status](MAINTAINERS.md)

## Licensing

| Component | License |
|---|---|
| Specifications and Documentation | CC-BY-4.0 |

See [LICENSE](LICENSE) for the full license text.

CC-BY-4.0 does not grant patent rights. The project's patent policy is intentionally deferred; see [PATENT_POLICY.md](PATENT_POLICY.md). Governance is still proposed and unratified.

---

<div align="center">

**An ArmOrbitCo Initiative**

<i>Open interfaces. Interoperable spacecraft. Sustainable orbital infrastructure.</i>

</div>
