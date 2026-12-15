# Security Policy

OSI is a specification and development test project. It is not flight software,
mission authorization, or security certification.

## Supported Versions

The current release line is 0.10.x. Security fixes may be applied to the
latest draft and its maintained release artifacts. Pre-release and historical
draft branches receive no guarantee of support.

## Reporting a Vulnerability

Do not open a public issue for a vulnerability that could expose credentials,
test infrastructure, maintainers, or users.

Report suspected vulnerabilities privately by opening a GitHub Security
Advisory in this repository with:

- affected files, workflows, schemas, or executable components;
- reproduction steps or a minimized proof of concept;
- impact and attacker prerequisites;
- suggested mitigation, if known;
- whether the issue is also relevant to an OSI implementation.

## Response Expectations

The maintainers will acknowledge a report, assess affected scope, assign
severity, and coordinate remediation and disclosure. The project may publish a
security advisory containing affected profiles and configurations, exploit
preconditions, mitigations, fixed releases, and disclosure dates.

Credential material, private keys, and reusable authenticators must never be
included in issue reports or attachments.
