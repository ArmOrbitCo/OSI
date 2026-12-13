# Capability Compatibility and Negotiation

**Part:** OSI-COMPAT-1

**Edition:** 0.10.0
**Status:** Draft

## 1. Scope

This part defines the deterministic comparison of profile declarations and interface control records before integration or state-changing operation.

## 2. Mandatory Requirements

- `OSI-COMPAT-001`: Each party SHALL provide an OSI edition, profile identifier, profile revision, and applicable interface-record revision for negotiation.
- `OSI-COMPAT-002`: The implementation SHALL resolve all declared profile dependencies before accepting a session or a state-changing command.
- `OSI-COMPAT-003`: Shared values SHALL compare for semantic value, unit, measurement basis, uncertainty, validity interval, and document revision.
- `OSI-COMPAT-004`: Pre-0.1 incompatibility SHALL be treated as incompatible unless the two revisions are exactly equal.
- `OSI-COMPAT-005`: An implementation SHALL reject negotiation when the remote declares an unknown profile, unknown mandatory field, critical extension, or ambiguous revision.
- `OSI-COMPAT-006`: Negotiation SHALL produce an explicit record containing common profiles, rejected profiles, interface-record references, and compatibility result.
- `OSI-COMPAT-007`: Capability disagreement SHALL inhibit state-changing operations until the disagreement is resolved through a controlled ICD or a compatible negotiation fallback.
- `OSI-COMPAT-008`: A compatibility result SHALL remain bound to the session and SHALL be invalidated when any relevant profile or interface-record revision changes.

## 3. Compatibility Algorithm

1. Parse the declared OSI edition and profile revisions.
2. Resolve the profile dependency graph and detect cycles or unresolved identifiers.
3. Reject unknown, withdrawn, or duplicate profile identifiers.
4. Compare each shared profile revision using the edition compatibility rule:
   - exact revision is compatible;
   - for an `0.x` pre-release, incompatible unless revisions are exact;
   - for a stable major version, compatible if a higher revision is declared backward-compatible with the required revision.
5. Compare all shared interface-record values and their units or uncertainty.
6. Produce `COMPATIBLE`, `INCOMPATIBLE`, or `INDETERMINATE`.

`INDETERMINATE` is a non-operational result and SHALL use the same fail-closed behavior as `INCOMPATIBLE`.
