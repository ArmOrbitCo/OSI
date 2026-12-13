# Specification Control and Normative Conventions

**Applies to:** OSI specification parts

**Edition:** 0.10.0
**Status:** Draft

## 1. Authority and Applicability

This document controls how OSI requirements are written, identified, changed, and verified. Its editorial and release rules govern OSI document maintenance; they are not spacecraft implementation requirements. Implementation requirements in a part apply only to implementations that declare the corresponding profile, except for requirements explicitly identified as general.

Each published edition SHALL identify its edition, status, publication date, applicable profiles, and change history. A draft SHALL NOT be represented as an approved or certified standard.

## 2. Normative Language

The uppercase terms **MUST**, **MUST NOT**, **REQUIRED**, **SHALL**, **SHALL NOT**, **SHOULD**, **SHOULD NOT**, **RECOMMENDED**, **NOT RECOMMENDED**, **MAY**, and **OPTIONAL** are to be interpreted as described by RFC 2119 and RFC 8174 only when they appear in uppercase.

Every normative requirement on an implementation SHALL:

1. State one testable obligation or prohibition.
2. Use a unique, permanent requirement identifier.
3. Identify its applicability and verification method.
4. Avoid relying on an example, rationale, or informative note as a source of obligation.
5. Define measurable limits where interoperability depends on a value; otherwise require the implementation to declare that value in its interface record.

Rationale and implementation guidance SHALL be marked **Informative** and SHALL NOT introduce additional obligations.

## 3. Requirement Identifiers and Verification

Requirement identifiers use `OSI-{DOMAIN}-{NNN}`, where `{DOMAIN}` is `GEN`, `OPS`, `MECH`, `ELEC`, `GRP`, `CORE`, `ID`, `DATA`, `TIME`, `SEC`, `ENV`, `SW`, `NET`, `VV`, `COMPAT`, `LIFE`, `SECH`, `REFUEL`, `PAYLOAD`, `INSPECT`, `MANIP`, `GOV`, `CONF`, `REL`, `ASSURE`, `COMPLY`, `ENT`, `ECO`, or `CMD`. Identifiers SHALL NOT be reused, even after a requirement is withdrawn.

Each requirement SHALL have one primary verification method and MAY have supplementary methods:

| Code | Method | Meaning |
|---|---|---|
| `I` | Inspection | Examine a design, record, or implementation |
| `A` | Analysis | Evaluate evidence using a documented method |
| `D` | Demonstration | Observe the implementation performing an operation |
| `T` | Test | Execute a repeatable procedure with defined stimuli and acceptance criteria |

Test procedures SHALL state configuration, preconditions, steps, expected results, and evidence to retain.

The [Requirement Verification Matrix](requirements.md) is the authoritative index of requirement identifiers, primary methods, and supplementary methods. The generated [machine-readable requirement registry](requirements-registry.json) SHALL remain synchronized with the normative clauses and matrix. A requirement without an assigned primary method is incomplete and SHALL NOT be used to claim conformance.

## 4. Document Classes and Precedence

- **Normative:** OSI specification requirements, controlled interface profiles, and approved amendments.
- **Informative:** examples, rationale, research notes, reference implementations, and non-normative guidance.
- **External normative reference:** an external document explicitly invoked by a normative requirement with an exact title, identifier, and revision/date.

If requirements conflict, the following order applies: applicable law and mission/host-vehicle safety constraints; the agreed mission interface control document; the declared OSI profile; informative OSI material. OSI does not supersede applicable law, mission approval, or a host vehicle's safety authority.

External references SHALL be checked for title, identifier, revision, access status, and applicability before a release. A link alone does not make the linked document normative.

## 5. Change Control

Changes to normative requirements SHALL be submitted as a proposal that includes:

- The motivation and affected requirement identifiers
- Compatibility impact and affected profiles
- Safety and hazard impact
- Proposed verification method and acceptance criteria
- Source references and any licensing or distribution constraints

An accepted change SHALL receive technical review by affected interface disciplines and safety/verification reviewers. The change record SHALL document disposition, reviewers, and rationale. Until an approval authority is established, releases SHALL be labeled **Draft** and no contributor MAY imply formal OSI certification.

## 6. Versioning and Baselines

OSI uses semantic versioning for controlled editions:

- **Major:** incompatible requirement, profile, or interface change
- **Minor:** backward-compatible addition or clarification that does not change existing mandatory behavior
- **Patch:** editorial correction that does not alter interpretation

While the major version is `0`, all editions remain pre-release and MAY change incompatibly. Each release SHALL include a changelog and immutable source-control tag. The version in the repository `VERSION`, specification metadata, profile records, examples, and release tag SHALL agree.

An approved release SHALL NOT be modified in place. Corrected content requires a new patch edition and tag.

## 7. Deviations and Waivers

An implementation deviation does not change the specification. A conformance statement SHALL list every unmet or inapplicable requirement, its rationale, hazard impact, compensating controls, and approving mission authority. OSI itself does not grant waivers or accept mission risk.

## 8. Normative Reference Baseline

The initial OSI baseline normatively references RFC 2119 and RFC 8174 for requirement language. RFC 3339 defines the wire representation for UTC timestamps in `OSI-TIME-1`. Other external documents are informative unless a requirement identifies a specific revision as normative. Where referenced documents are unavailable for independent review, the affected requirement SHALL remain a draft proposal.
