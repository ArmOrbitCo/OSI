# Engineering Limits and ICD Values

**Edition:** 0.10.0 | **Status:** Draft

OSI standardizes interface semantics and required declarations. The project does not assign arbitrary universal values for grapple geometry, loads, power, timing, or environment. Numeric limits become normative only when approved in a controlled profile revision with traceable rationale and verification criteria.

## Required Limit Definition

Each ICD limit shall state:

- quantity, unit, reference frame, direction, and sign convention;
- nominal, allowable operating, transient, and fault values as applicable;
- measurement location, accuracy, uncertainty, and calibration basis;
- duration, rate, duty cycle, and environmental conditions;
- analysis, test, or heritage evidence and safety margin;
- operational inhibit/abort threshold and recovery behavior;
- applicable hardware, software, profile, and document revisions.

## OSI-CORE-1 Open Parameters

| Area | Controlled parameter set | Required evidence |
|---|---|---|
| Grapple geometry | Family/revision, datums, envelope, tolerances, capture clearances | CAD/drawing inspection and tolerance analysis |
| Grapple dynamics | Relative motion, contact force, load/moment envelope, mechanism compliance | Coupled dynamics analysis and representative capture test |
| Retention and release | Lock proof, load transfer, release limits, failure state | Fault-injection and mechanism demonstration |
| Auxiliary power | Low-voltage boundary, operating/fault voltage/current, inrush, ripple, grounding | Load analysis, isolation test, protection test |
| Data connection | Electrical signaling, transport binding, rate, latency, max record size | Interface test and protocol conformance suite |
| Time | Clock source, uncertainty, expiry bounds, synchronization loss | Time-correlation analysis and delayed-message tests |
| Environmental compatibility | Thermal, vacuum, contamination, radiation, charging, EMC and duration | Mission environment matrix and qualification evidence |

## Change Rule

Changing an approved numeric limit requires impact analysis across all dependent profiles and ICDs. Values from examples, simulations, public standards, or vendor catalogs do not become OSI limits without a reviewed change proposal, source/revision, rationale, and verification method.
