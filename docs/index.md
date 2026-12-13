# Open Servicing Interface

<div class="osi-hero" markdown>

**An open, modular standard for interoperable spacecraft servicing.**

OSI defines common mechanical, electrical, digital, operational, security,
verification, enterprise, and lifecycle interfaces across servicing missions.

[Explore the specification](specification/README.md){ .md-button .md-button--primary }
[View the 1.0 readiness gate](ENTERPRISE_READINESS.md){ .md-button }

</div>

## Standards in one controlled system

| Area | Purpose |
|---|---|
| **Core interfaces** | Grapple, mechanical, electrical, software, and operations |
| **Cross-cutting services** | Identity, discovery, telemetry, time, security, and environment |
| **Servicing profiles** | Refueling, payload exchange, inspection, and manipulation |
| **Enterprise controls** | Governance, conformance, assurance, lifecycle, compliance, and ecosystem |

!!! warning "Draft standard"
    OSI 0.10.0 is an enterprise-readiness draft. It is not mission approval,
    safety certification, regulatory authorization, or a conformance claim.

## Start here

1. Start with the [Implementer Guide](specification/implementer-guide.md).
2. Read the [Specification Overview](specification/README.md).
3. Review [Normative Control](specification/control.md).
4. Check the [Requirement Matrix](specification/requirements.md).
5. Use the [Interface Compatibility](specification/compatibility.md) rules.
6. Follow the [Enterprise Readiness Gate](ENTERPRISE_READINESS.md) for 1.0.

## Machine-readable assets

The repository publishes JSON Schemas, controlled registries, examples,
executable conformance vectors, an application-layer reference exchange, and a
reference simulator. These assets support implementation and automated review
but do not prove mission safety or certification.

- [Schemas](schemas/README.md)
- [Registries](registry/README.md)
- [Test Harness](test-harness/README.md)
- [Reference Integration Package](examples/reference-integration/README.md)

## Maintainer contact

For project questions or contribution coordination, contact OSI's core
maintainer at [al@fyntoraos.com](mailto:al@fyntoraos.com). See the
[maintainer contact page](maintainers.md) for public discussion channels and
the role's scope.
