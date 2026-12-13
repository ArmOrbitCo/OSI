# Fluid Transfer Servicing Profile

**Part:** OSI-SRV-REFUEL-1

**Edition:** 0.10.0
**Status:** Draft

## Scope

This profile defines controlled fluid or propellant transfer interfaces. It does not define fluid compatibility, pressure, quantity, or mission procedures as universal values.

## Mandatory Requirements

- `OSI-REFUEL-001`: Fluid identity, composition, contamination limits, and allowable temperature/pressure SHALL be declared in a controlled ICD.
- `OSI-REFUEL-002`: The system SHALL establish positive mate, isolation, leakage-path, and deenergized states before transfer is enabled.
- `OSI-REFUEL-003`: Transfer authorization SHALL identify commanding role, source, destination, maximum quantity, maximum rate, timeout, and stop condition.
- `OSI-REFUEL-004`: Quantity accounting SHALL include source, delivered, residual, uncertainty, and anomaly state.
- `OSI-REFUEL-005`: Leak detection or an equivalent independent hazard control SHALL remain active throughout transfer and controlled shutdown.
- `OSI-REFUEL-006`: The system SHALL inhibit transfer for incompatible fluid, pressure, temperature, mate, or authorization state.
- `OSI-REFUEL-007`: Emergency stop SHALL isolate hazardous energy and fluid paths by the mission-approved safe disposition.
- `OSI-REFUEL-008`: The ICD SHALL define nominal, partial, trapped-fluid, leak, loss-of-communication, and abort sequences.
