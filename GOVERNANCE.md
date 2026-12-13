# OSI Governance

**Status:** Proposed operating model; not yet ratified
**Edition:** 0.10.0

## Purpose

This document proposes transparent technical stewardship for OSI. Until the project adopts a formal governance charter, OSI documents remain drafts and no contributor or maintainer may claim sole authority to certify an implementation.

## Proposed Working Groups

- **Interface Architecture:** profile dependencies, compatibility, and terminology
- **Mechanical and Operations:** grapple, capture, mission phases, and separation
- **Electrical and Environment:** auxiliary power, connectors, environmental limits, and materials
- **Software and Security:** messages, discovery, transport bindings, identity, and trust
- **Verification:** requirements, schemas, simulator, test procedures, and conformance evidence

Working groups may propose technical changes; they do not approve mission safety or assume a member's organizational authority.

## Change Process

1. A proposal identifies affected requirement IDs, profiles, sources, compatibility effects, hazards, and verification.
2. The relevant working group reviews technical correctness and testability.
3. Cross-cutting changes receive review from affected groups, security, and verification.
4. The designated maintainers publish the disposition and unresolved objections.
5. Approved changes are merged through a public pull request and released under the versioning rules in `specification/control.md`.

Until membership and voting rules are formally approved, changes require documented maintainer approval and review from at least one reviewer outside the proposal authorship. This interim rule is a project process, not a standards-body consensus claim.

## Decisions and Conflicts

Technical decisions should include alternatives considered, rationale, affected profiles, and evidence. Unresolved safety or interoperability objections block claims that the affected profile is complete. Mission-specific disputes remain under the responsible mission authority and ICD.

## Release Review

A release candidate shall have a completed requirement matrix, schema validation, test results, reviewed external references, change log, known-issues list, and release tag. The release note shall state draft/approved status and known limitations.

## Open Governance Decisions

- Establish maintainer eligibility and succession.
- Define working-group membership and quorum.
- Define voting, appeal, and conflict-of-interest rules.
- Establish the process for approving normative releases.
- Establish trademark and conformance-mark policies.

## Enterprise Governance Charter

OSI governance SHALL use a published, consensus-oriented charter. The charter
defines organizational roles and recordable decisions; it does not assign safety
approval or legal authority to OSI.

### Board and Technical Leadership

- A steering board SHALL contain technical, safety, security, verification,
  implementer, and public-interest seats.
- No organization SHALL hold a majority of voting seats.
- Board and working-group terms SHALL be published with succession rules.
- A conflict-of-interest register SHALL identify employed organizations,
  funded work, equity interests, patent interests, and material supplier roles.
- A conflicted member SHALL disclose the conflict and SHALL NOT vote on the
  affected decision.

### Working Groups

The following groups have defined charters:

- Interface Architecture
- Mechanical and Operations
- Electrical and Environment
- Software and Security
- Verification and Conformance
- Governance and Intellectual Property
- Enterprise Adoption and Ecosystem

Each group SHALL publish scope, membership, chair, decision log, meeting
schedule, and appeals channel.

### Quorum and Voting

- A technical decision SHALL require a quorum of at least 50 percent of eligible
  voting members and affirmative votes from at least two-thirds of the quorum.
- Safety, security, incompatibility, or patent objections SHALL require resolution
  by a designated safety/security review or a public documented disposition.
- A formal objection SHALL state requirement impact, evidence, alternatives,
  security/safety implications, and proposed remedy.
- Voting records SHALL be immutable and identify proposer, reviewers, votes,
  abstentions, conflicts, and rationale.

### Appeals

An appealed decision SHALL be reviewed by members without direct decision
authority over the original vote. Appeals may confirm, reverse, remand, or
require additional evidence. Appeal outcomes SHALL be published.

### Release Authority

A release authority SHALL verify that:

1. the requirement matrix is complete and traceable;
2. schemas, registries, examples, and reference vectors validate;
3. independent review is complete;
4. security and safety impacts are dispositioned;
5. legal and intellectual-property review is complete;
6. known issues and limitations are public;
7. the immutable tag and changelog agree with repository and specification
   versions.

Formal 1.0 ratification SHALL require adoption of this charter, a ratified
IPR policy, a conformance program, and evidence of two independent compatible
implementations.

## Ratification and Approval Criteria

A normative release SHALL NOT be declared approved until the project records:

- maintainer eligibility and conflict-of-interest rules;
- a published voting method and quorum;
- the technical, safety, security, verification, and legal review roster;
- a patent and intellectual-property policy approved by qualified counsel;
- an appeals process and the disposition of unresolved objections;
- immutable release tags and changelog entries;
- an approved trademark and conformance-mark policy, if conformance claims are enabled.

Before ratification, all releases remain **Draft**. A contribution or maintainer
MAY NOT use the word "certified", "approved", or "compliant" to imply a legal,
safety, mission, or standards-body authorization.
