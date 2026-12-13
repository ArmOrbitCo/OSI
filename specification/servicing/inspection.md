# Inspection and Sensing Profile

**Part:** OSI-SRV-INSPECT-1

**Edition:** 0.10.0
**Status:** Draft

## Scope

This profile defines cooperative inspection that does not intentionally transfer material or power.

## Mandatory Requirements

- `OSI-INSPECT-001`: Inspection SHALL declare sensor type, pose reference, field of view, resolution basis, uncertainty, and environmental conditions.
- `OSI-INSPECT-002`: Approach and sensing windows SHALL define keep-out volumes, observation limits, and abort boundaries.
- `OSI-INSPECT-003`: Data acquisition SHALL identify sensor, geometry, timing, calibration state, data quality, and controlled image or measurement record.
- `OSI-INSPECT-004`: Illumination or active sensing SHALL remain within the target and vehicle environmental limits.
- `OSI-INSPECT-005`: Inspection actions SHALL NOT alter the target or initiate servicing unless explicitly authorized under a separate profile.
- `OSI-INSPECT-006`: Lost sensor, timing, navigation, or communication data SHALL inhibit proximity motion and report the affected mission evidence.
