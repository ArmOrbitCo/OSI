# Physical Operations Requirements

## OSI-MECH-1 Mechanical Applicability Profile

**Applicability:** Applies to implementations declaring OSI-MECH-1.

- `OSI-MECH-022`: The ICD SHALL identify the datum point used to verify each interface dimension.
- `OSI-MECH-023`: A dimensional inspection SHALL distinguish in-tolerance mate features from damaged or reworked features.
- `OSI-MECH-024`: The interface SHALL declare the inspection scale and measurement uncertainty for every mating datum.
- `OSI-MECH-025`: A mating feature SHALL have a defined reject criterion for cracks exceeding the ICD acceptance limit.
- `OSI-MECH-026`: Fastener preload evidence SHALL identify torque or tension, calibration status, and applicable residual uncertainty.
- `OSI-MECH-027`: The ICD SHALL identify replaceable parts whose loss or deformation can affect mate compatibility.
- `OSI-MECH-028`: Captured hardware SHALL have a defined indication of structural engagement distinct from contact evidence.
- `OSI-MECH-029`: Relative motion SHALL be inhibited when any required alignment datum is outside the ICD validity condition.
- `OSI-MECH-030`: An approach event SHALL record the configuration revision controlling the active keep-out envelope.
- `OSI-MECH-031`: The interface SHALL prevent an actuator command from exceeding the ICD state-dependent load limit.
- `OSI-MECH-032`: Load-path evidence SHALL identify the carrying member and the verified load direction for each interface state.
- `OSI-MECH-033`: A structural load event SHALL be tagged with the source estimate and the applicable confidence basis.
- `OSI-MECH-034`: The interface SHALL define an inspectable acceptance marker for each safety-critical latch position.
- `OSI-MECH-035`: A latch position SHALL NOT be reported open solely from command completion without position evidence.
- `OSI-MECH-036`: Wear inspection SHALL compare the controlled feature dimensions with the ICD wear reject limit.
- `OSI-MECH-037`: Lubricant application SHALL use the material and quantity state approved for the interface configuration.
- `OSI-MECH-038`: A lubricant condition SHALL be inspected against ICD contamination and depletion acceptance criteria.
- `OSI-MECH-039`: The release mechanism SHALL identify its independently verified restraint state before separation.
- `OSI-MECH-040`: Stored mechanical energy SHALL have an ICD-declared safe discharge or restraint criterion before release.
- `OSI-MECH-041`: Separation evidence SHALL identify achieved clearance and the position datum used for verification.
- `OSI-MECH-042`: A passive restraint SHALL remain at a defined safe state after the loss of actuator command.
- `OSI-MECH-043`: Debris-producing damage SHALL trigger rejection of the interface article from further mate operations.
- `OSI-MECH-044`: The ICD SHALL define the required evidence for classifying an interface article as serviceable.
- `OSI-MECH-045`: Reuse eligibility SHALL expire after the ICD mating-cycle or damage limit is reached.
- `OSI-MECH-046`: A mating attempt SHALL be inhibited when the interface configuration record is not traceable to flight hardware.
- `OSI-MECH-047`: Mechanical calibration artifacts SHALL be linked to the instrument and datum revision used for measurement.
- `OSI-MECH-048`: Relative displacement measurements SHALL report the coordinate frame and unit system used by the interface record.
- `OSI-MECH-049`: An unexpected mechanism position SHALL prevent the interface from advancing to a load-bearing state.
- `OSI-MECH-050`: The ICD SHALL define the observed evidence that closes a structural inspection discrepancy.
- `OSI-MECH-051`: Interface inspection records SHALL identify the article serial, feature, result, and controlling acceptance revision.

## OSI-ELEC-1 Electrical Applicability Profile

**Applicability:** Applies to implementations declaring OSI-ELEC-1 or OSI-ELEC-CORE-1.

- `OSI-ELEC-031`: Each electrical path SHALL identify a source-side and destination-side fault response.
- `OSI-ELEC-032`: Connector insertion evidence SHALL include keying, mate depth, and contact engagement state.
- `OSI-ELEC-033`: The pin map SHALL identify every shield termination and the permitted ground state.
- `OSI-ELEC-034`: A de-energized path SHALL be verified at the ICD-defined safe measurement reference.
- `OSI-ELEC-035`: Power enablement SHALL require valid mate evidence and a completed isolation check.
- `OSI-ELEC-036`: Pre-charge status SHALL be identified separately from main power enablement.
- `OSI-ELEC-037`: Inrush control SHALL remain active until the ICD current and time acceptance criteria are met.
- `OSI-ELEC-038`: A protection trip SHALL record the sensed quantity, threshold source, and event time quality.
- `OSI-ELEC-039`: Re-enable authorization SHALL require a reset and verification of the initiating fault condition.
- `OSI-ELEC-040`: Reverse-energy flow SHALL be detected or prevented according to the ICD source-sink declaration.
- `OSI-ELEC-041`: Touch-surface measurements SHALL use the ICD reference point and instrument uncertainty basis.
- `OSI-ELEC-042`: An unused contact SHALL remain electrically identifiable through the controlled pin map.
- `OSI-ELEC-043`: Harness routing SHALL preserve the ICD separation and shielding provisions.
- `OSI-ELEC-044`: Cable assembly inspection SHALL verify connector, shield, and strain-relief condition against the ICD.
- `OSI-ELEC-045`: Signal timing evidence SHALL identify the measured edge, path, and time reference.
- `OSI-ELEC-046`: A communication loss SHALL place powered interfaces in the ICD-defined safe electrical state.
- `OSI-ELEC-047`: Ground continuity SHALL be verified with the ICD-defined test method and acceptance threshold.
- `OSI-ELEC-048`: Insulation resistance evidence SHALL identify the test voltage, duration, and environmental state.
- `OSI-ELEC-049`: Electrical bonding hardware SHALL be traceable to the controlled configuration and torque evidence.
- `OSI-ELEC-050`: Radiated or conducted emission test records SHALL identify the operating mode and setup revision.
- `OSI-ELEC-051`: Susceptibility test records SHALL identify the injected domain, severity, and observed functional response.
- `OSI-ELEC-052`: Crosstalk acceptance SHALL be determined from the ICD signaling and noise margin declaration.
- `OSI-ELEC-053`: Stored-energy discharge SHALL be measured or independently bounded before service access.
- `OSI-ELEC-054`: Disconnected power conductors SHALL use the ICD termination and protection disposition.
- `OSI-ELEC-055`: A temperature sensor used for power protection SHALL report validity separately from its reading.
- `OSI-ELEC-056`: Voltage measurements SHALL identify common mode reference and instrument range.
- `OSI-ELEC-057`: Current measurements SHALL identify sensing location and bidirectional sign convention.
- `OSI-ELEC-058`: A protection threshold change SHALL require configuration authorization and recorded verification.
- `OSI-ELEC-059`: Fault isolation logic SHALL not be defeated unless the mission-authorized maintenance state is active.
- `OSI-ELEC-060`: Electrical configuration records SHALL identify the active pin map, grounding option, and protection revision.

## OSI-GRP-1 Grapple Applicability Profile

**Applicability:** Applies to implementations declaring OSI-GRP-1.

- `OSI-GRP-021`: Capture indication SHALL identify the sensor or mechanism source independently of command state.
- `OSI-GRP-022`: Lock confirmation SHALL require evidence that remains valid through the ICD confirmation interval.
- `OSI-GRP-023`: The grapple state estimator SHALL report disagreement between lock indications as an unresolved state.
- `OSI-GRP-024`: A target fixture inspection SHALL verify all grapple contact surfaces against ICD damage criteria.
- `OSI-GRP-025`: Fixture protrusions SHALL be compared with the ICD prohibited-volume record before capture.
- `OSI-GRP-026`: The effector SHALL verify family and revision identity before it permits approach.
- `OSI-GRP-027`: Relative attitude evidence SHALL identify the datum pair used for grapple alignment.
- `OSI-GRP-028`: Approach velocity SHALL be compared with the state-dependent ICD limit before motion continuation.
- `OSI-GRP-029`: A capture attempt SHALL record the initial and final relative-position estimate quality.
- `OSI-GRP-030`: Partial capture evidence SHALL inhibit transition to load transfer or normal retreat.
- `OSI-GRP-031`: Load application SHALL use the lowest applicable limit across the grapple and structural envelopes.
- `OSI-GRP-032`: Load monitoring SHALL report each force and moment component with the ICD sign convention.
- `OSI-GRP-033`: Retention mechanism wear SHALL be compared with the ICD per-cycle and damage limits.
- `OSI-GRP-034`: A release command SHALL be suppressed while an active load exceeds the ICD release criterion.
- `OSI-GRP-035`: Release confirmation SHALL verify restraint release and separation direction independently.
- `OSI-GRP-036`: Loss of effector power SHALL preserve the ICD-declared retention or safe-failure disposition.
- `OSI-GRP-037`: Loss of target-fixture power SHALL not invalidate retention unless the ICD declares a power-dependent mechanism.
- `OSI-GRP-038`: A communication timeout SHALL cause the grapple controller to apply the ICD mission-approved response.
- `OSI-GRP-039`: The grapple log SHALL correlate each state transition with evidence source and time quality.
- `OSI-GRP-040`: A configuration mismatch SHALL inhibit capture until a matching record is loaded.
- `OSI-GRP-041`: A mismatch between estimated and measured alignment SHALL enter the ICD-defined fault condition.
- `OSI-GRP-042`: The end-effector SHALL report actuator position validity separately from commanded position.
- `OSI-GRP-043`: The target fixture SHALL report structural engagement evidence to the authorized monitoring role.
- `OSI-GRP-044`: A retention fault SHALL prevent release, load transfer, and normal operation until safe resolution.
- `OSI-GRP-045`: Post-release inspection SHALL verify the fixture and effector against ICD damage criteria.
- `OSI-GRP-046`: Cycle accounting SHALL record completed captures and partial captures against the hardware lifecycle limit.
- `OSI-GRP-047`: The grapple envelope record SHALL identify uncertainty contributions and their controlling analysis revision.
- `OSI-GRP-048`: Abort motion SHALL remain within the ICD retreat boundary until capture evidence is cleared.
- `OSI-GRP-049`: The grapple controller SHALL verify authorization state before accepting a state-changing command.
- `OSI-GRP-050`: Grapple conformance evidence SHALL identify the exact family, revision, and verified hardware configuration.

## OSI-OPS-1 Operations Applicability Profile

**Applicability:** Applies to implementations declaring OSI-OPS-1.

- `OSI-OPS-019`: A mission sequence SHALL identify the evidence prerequisites for every hold point.
- `OSI-OPS-020`: Each operation phase SHALL declare the actor authorized to initiate, inhibit, continue, and abort.
- `OSI-OPS-021`: Navigation validity SHALL be reassessed after each ICD-defined uncertainty or latency threshold crossing.
- `OSI-OPS-022`: An abort boundary SHALL remain verifiable at the control update interval declared by the mission.
- `OSI-OPS-023`: Relative-motion authorization SHALL expire at the mission-defined timeout.
- `OSI-OPS-024`: A stale communication path SHALL trigger the ICD-defined loss-of-control disposition.
- `OSI-OPS-025`: The mission SHALL identify the independent command path available for abort authorization.
- `OSI-OPS-026`: Abort command receipt SHALL be distinguished from successful abort execution.
- `OSI-OPS-027`: A collision-inhibiting action SHALL be initiated before the mission-defined boundary is crossed.
- `OSI-OPS-028`: The active flight-rule revision SHALL be recorded for every state-changing operation.
- `OSI-OPS-029`: A target-state anomaly SHALL inhibit capture and load transfer until cleared by authorized evidence.
- `OSI-OPS-030`: An unexpected relative motion SHALL trigger the mission-defined safe response within the approved decision interval.
- `OSI-OPS-031`: Separation authorization SHALL require positive release confirmation and an acceptable relative-motion state.
- `OSI-OPS-032`: Safe-mode exit SHALL require renewed entry evidence for all previously inhibited functions.
- `OSI-OPS-033`: A contingency state SHALL identify enabled propulsion, restraint, data, and electrical functions.
- `OSI-OPS-034`: Operator intent SHALL be correlated with command identity and the active authorization role.
- `OSI-OPS-035`: An autonomous transition SHALL record the approved rule and triggering evidence.
- `OSI-OPS-036`: State data from both vehicles SHALL use a declared correlation method or common time basis.
- `OSI-OPS-037`: A service phase SHALL remain inhibited until both vehicle records agree on the active configuration revision.
- `OSI-OPS-038`: Mission handover SHALL verify acceptance by the receiving role before command authority changes.
- `OSI-OPS-039`: The abort authority SHALL remain able to operate despite loss of the primary servicing link.
- `OSI-OPS-040`: An operation timeout SHALL produce the mission-defined safe disposition even when commands remain queued.
- `OSI-OPS-041`: Partial task completion SHALL be reported separately from final phase success.
- `OSI-OPS-042`: Resume authorization SHALL require a fresh applicability check after an interrupted operation.
- `OSI-OPS-043`: An invalid safety parameter SHALL prevent entry to the affected proximity phase.
- `OSI-OPS-044`: The mission log SHALL preserve the order of authorization, evidence, command, and result events.
- `OSI-OPS-045`: A fault in a required evidence source SHALL inhibit dependent autonomous transitions.
- `OSI-OPS-046`: Mutual vehicle state disagreement SHALL enter a safe operating state until reconciliation.
- `OSI-OPS-047`: Phase exit SHALL require all transition exit criteria to remain satisfied at confirmation.
- `OSI-OPS-048`: Operation closure SHALL identify residual hazards and the approved disposition.

## OSI-ENV-1 Environmental Applicability Profile

**Applicability:** Applies to implementations declaring OSI-ENV-1.

- `OSI-ENV-013`: The controlled environment record SHALL list every interface article exposed to each applicable domain.
- `OSI-ENV-014`: Environmental exposure evidence SHALL identify article configuration and exposure duration.
- `OSI-ENV-015`: A qualification limit SHALL include the margin basis declared in the controlled record.
- `OSI-ENV-016`: Sensor placement for environmental monitoring SHALL be traceable to the monitored interface location.
- `OSI-ENV-017`: Temperature validation SHALL distinguish measured, predicted, and extrapolated values.
- `OSI-ENV-018`: Vacuum exposure evidence SHALL identify pressure history and trapped-volume configuration.
- `OSI-ENV-019`: Radiation exposure records SHALL identify particle or photon domain, dose basis, and article state.
- `OSI-ENV-020`: Thermal cycling evidence SHALL identify rate, dwell, extrema, and as-run uncertainty.
- `OSI-ENV-021`: Contamination-sensitive areas SHALL be identified on the controlled interface drawing.
- `OSI-ENV-022`: Cleaning evidence SHALL identify material, process, residue acceptance, and article identity.
- `OSI-ENV-023`: Surface condition SHALL be measured by the ICD-selected method at the defined sampling location.
- `OSI-ENV-024`: Outgassing evidence SHALL identify sample identity, environment, duration, and acceptance revision.
- `OSI-ENV-025`: Lubrication compatibility evidence SHALL include all exposed materials and operating states.
- `OSI-ENV-026`: Sealing surfaces SHALL be evaluated for the ICD temperature and pressure environment.
- `OSI-ENV-027`: Electrostatic control evidence SHALL identify bonding state, charge source, and discharge disposition.
- `OSI-ENV-028`: Atomic oxygen exposure evidence SHALL identify fluence basis and pre/post inspection state.
- `OSI-ENV-029`: Micrometeoroid or debris hazard analysis SHALL use the mission-approved exposure record.
- `OSI-ENV-030`: Environmental fault limits SHALL trigger the mission-defined inhibit or protective response.
- `OSI-ENV-031`: Protective cover removal SHALL be recorded with contamination and exposure status.
- `OSI-ENV-032`: Environmental qualification articles SHALL remain traceable to the conforming production configuration.
- `OSI-ENV-033`: An environmental anomaly SHALL include the affected domain, location, and disposition evidence.
- `OSI-ENV-034`: Passivation evidence SHALL identify residual fluid, charge, stored energy, and contamination state.
- `OSI-ENV-035`: Post-mission interface records SHALL identify handling constraints and disposal authorization.
- `OSI-ENV-036`: Environmental model configuration SHALL identify uncertainty and controlled limit revision.
- `OSI-ENV-037`: A domain declared non-applicable SHALL include the physical reason and approving evidence.
- `OSI-ENV-038`: Environmental measurement instruments SHALL report calibration validity for the applicable range.
- `OSI-ENV-039`: Environmental data SHALL identify the sample time and measurement-to-event correlation uncertainty.
- `OSI-ENV-040`: Exposure outside the declared operating range SHALL inhibit operation until impact is evaluated.
- `OSI-ENV-041`: Environmental limits SHALL be consistent across both ends of the interface record.
- `OSI-ENV-042`: Environmental conformance records SHALL identify as-used articles, methods, limits, and accepted deviations.

## OSI-SRV-REFUEL-1 Refueling Applicability Profile

**Applicability:** Applies to implementations declaring OSI-SRV-REFUEL-1.

- `OSI-REFUEL-009`: Fluid compatibility evidence SHALL identify the source fluid, destination fluid, and exposure limit.
- `OSI-REFUEL-010`: Tank and hose identity SHALL be recorded in the transfer configuration manifest.
- `OSI-REFUEL-011`: Valve position evidence SHALL distinguish commanded position from verified position.
- `OSI-REFUEL-012`: Isolation SHALL require independent indication of each fluid path segment controlled by the interface.
- `OSI-REFUEL-013`: Transfer pressure SHALL be compared with the ICD source and destination limits before enablement.
- `OSI-REFUEL-014`: Transfer temperature SHALL be compared with the ICD declared operating range before enablement.
- `OSI-REFUEL-015`: Fluid quantity uncertainty SHALL be identified as an independent accounting term.
- `OSI-REFUEL-016`: Quantity measurement devices SHALL report calibration validity alongside transfer readings.
- `OSI-REFUEL-017`: Leak detection coverage SHALL identify the monitored volume or region and detection evidence.
- `OSI-REFUEL-018`: A leak indication SHALL inhibit transfer and initiate the ICD-defined isolation sequence.
- `OSI-REFUEL-019`: Venting disposition SHALL remain within the mission-approved fluid and pressure constraints.
- `OSI-REFUEL-020`: Trapped-fluid state SHALL be identified before disconnect or energy isolation.
- `OSI-REFUEL-021`: Disconnect authorization SHALL require mate verification and fluid-path safe-state evidence.
- `OSI-REFUEL-022`: Emergency isolation SHALL remain effective despite loss of the primary command link.
- `OSI-REFUEL-023`: Flow reversal prevention SHALL be demonstrated for each permitted transfer configuration.
- `OSI-REFUEL-024`: Transfer rate limit SHALL be enforced by a control path independent of quantity display.
- `OSI-REFUEL-025`: The maximum quantity authorization SHALL trigger transfer termination at the ICD bound.
- `OSI-REFUEL-026`: Transfer timeout SHALL terminate flow or place the interface in the approved safe state.
- `OSI-REFUEL-027`: Loss of communication SHALL cause transfer to follow the mission-defined shutdown sequence.
- `OSI-REFUEL-028`: Partial transfer records SHALL identify measured delivered and residual quantity.
- `OSI-REFUEL-029`: Source and destination accounting SHALL reconcile within the ICD uncertainty allowance.
- `OSI-REFUEL-030`: Fluid sampling or contamination evidence SHALL identify location, method, and acceptance result.
- `OSI-REFUEL-031`: Coupler mating inspection SHALL verify seal, keying, and damage condition before transfer.
- `OSI-REFUEL-032`: A pressure relief event SHALL be recorded with sensed state and resulting fluid disposition.
- `OSI-REFUEL-033`: Transfer hardware reuse SHALL require the ICD lifetime and contamination assessment.
- `OSI-REFUEL-034`: Post-transfer residual pressure SHALL be verified before access or separation authorization.
- `OSI-REFUEL-035`: Abort completion SHALL report valve state, leak state, quantity state, and residual-hazard state.
- `OSI-REFUEL-036`: Fluid transfer conformance evidence SHALL identify the exact ICD revision and tested configuration.
- `OSI-REFUEL-037`: Hazardous energy isolation SHALL remain latched until authorized restoration evidence is complete.
- `OSI-REFUEL-038`: Transfer anomaly disposition SHALL record cause evidence and approval for continued operation.

## OSI-SRV-PAYLOAD-1 Payload Applicability Profile

**Applicability:** Applies to implementations declaring OSI-SRV-PAYLOAD-1.

- `OSI-PAYLOAD-007`: Payload identity SHALL be cryptographically or procedurally bound to the controlled carrier manifest.
- `OSI-PAYLOAD-008`: Payload center of gravity evidence SHALL identify measurement uncertainty and coordinate datum.
- `OSI-PAYLOAD-009`: Carrier retention SHALL use the ICD-defined independent evidence for each retained state.
- `OSI-PAYLOAD-010`: Payload alignment evidence SHALL be reported relative to the declared interface datum.
- `OSI-PAYLOAD-011`: A retention fault SHALL inhibit payload release and powered separation actions.
- `OSI-PAYLOAD-012`: Load transfer SHALL remain inhibited until carrier and payload support states agree.
- `OSI-PAYLOAD-013`: Payload handling limits SHALL include dynamic and static load components declared by the ICD.
- `OSI-PAYLOAD-014`: Separation clearance SHALL be verified against the ICD relative-position acceptance bound.
- `OSI-PAYLOAD-015`: Release indication SHALL be independent of the command that initiates release.
- `OSI-PAYLOAD-016`: Payload ownership SHALL remain traceable throughout preparation, transfer, and post-transfer custody.
- `OSI-PAYLOAD-017`: Transfer authorization SHALL identify the sending role and receiving role.
- `OSI-PAYLOAD-018`: Data isolation status SHALL be recorded independently of mechanical retention status.
- `OSI-PAYLOAD-019`: Thermal isolation status SHALL be recorded independently of electrical isolation status.
- `OSI-PAYLOAD-020`: Optical isolation evidence SHALL identify cover state or interface attenuation state.
- `OSI-PAYLOAD-021`: Payload drop prevention SHALL remain effective during loss of carrier control or power.
- `OSI-PAYLOAD-022`: Partial transfer SHALL preserve retention until a complete safe disposition is confirmed.
- `OSI-PAYLOAD-023`: An unexpected payload motion SHALL trigger the mission-defined inhibit and restraint response.
- `OSI-PAYLOAD-024`: Post-release inspection SHALL identify damage, contamination, and remaining attachments.
- `OSI-PAYLOAD-025`: Payload configuration revision SHALL be verified before power or data activation.
- `OSI-PAYLOAD-026`: The payload interface SHALL report the active retention, mate, and isolation states separately.
- `OSI-PAYLOAD-027`: Carrier hardware reuse SHALL be limited by the ICD cycle and damage criteria.
- `OSI-PAYLOAD-028`: Payload handling fixtures SHALL be identified in the controlled interface configuration.
- `OSI-PAYLOAD-029`: A custody change SHALL require evidence recorded with time quality and responsible role.
- `OSI-PAYLOAD-030`: Payload exchange abort SHALL preserve the safe preexisting retention state where it remains available.
- `OSI-PAYLOAD-031`: Final release SHALL require confirmation that no prohibited attachment path remains active.
- `OSI-PAYLOAD-032`: Payload transport orientation SHALL remain within the ICD handling envelope.
- `OSI-PAYLOAD-033`: Payload inspection evidence SHALL link the observed article to the serialized payload identity.
- `OSI-PAYLOAD-034`: Payload anomaly disposition SHALL identify return-to-service or quarantine authority.
- `OSI-PAYLOAD-035`: Payload exchange timing SHALL correlate command, state change, and custody evidence.
- `OSI-PAYLOAD-036`: Payload conformance evidence SHALL identify exact carrier, payload, and ICD revisions.

## OSI-SRV-INSPECT-1 Inspection Applicability Profile

**Applicability:** Applies to implementations declaring OSI-SRV-INSPECT-1.

- `OSI-INSPECT-007`: Sensor identity SHALL be recorded for every controlled inspection record.
- `OSI-INSPECT-008`: Sensor pose SHALL be expressed in the datum frame declared for the inspection.
- `OSI-INSPECT-009`: Field-of-view coverage SHALL be demonstrated for each required inspection feature.
- `OSI-INSPECT-010`: Spatial resolution evidence SHALL identify the measurement basis and achieved uncertainty.
- `OSI-INSPECT-011`: Image or measurement timing SHALL be correlated with sensor and vehicle time quality.
- `OSI-INSPECT-012`: Calibration validity SHALL be checked before acquisition of acceptance evidence.
- `OSI-INSPECT-013`: A data-quality flag SHALL distinguish invalid, degraded, and acceptable acquisition.
- `OSI-INSPECT-014`: Observation illumination SHALL remain within the target and sensor ICD limits.
- `OSI-INSPECT-015`: Active sensing power SHALL remain within the mission-approved target exposure limit.
- `OSI-INSPECT-016`: Inspection motion SHALL remain within the declared keep-out envelope.
- `OSI-INSPECT-017`: Observation completion SHALL require coverage of all required features or an explicit deviation.
- `OSI-INSPECT-018`: Sensor occlusion SHALL invalidate affected measurements until coverage is repeated or dispositioned.
- `OSI-INSPECT-019`: Loss of navigation validity SHALL inhibit continued inspection motion.
- `OSI-INSPECT-020`: Loss of communication SHALL stop inspection actions unless the authorized policy permits a declared safe continuation.
- `OSI-INSPECT-021`: Inspection control SHALL remain independent of servicing activation unless explicitly authorized.
- `OSI-INSPECT-022`: The target artifact record SHALL include feature identity and controlling inspection revision.
- `OSI-INSPECT-023`: Inspection images SHALL preserve source identity, pose, timing, and unmodified acquisition metadata.
- `OSI-INSPECT-024`: Measurement processing SHALL preserve the source record and software or analysis revision.
- `OSI-INSPECT-025`: Accept or reject decisions SHALL cite the controlled feature criterion and observed evidence.
- `OSI-INSPECT-026`: Inspection uncertainty SHALL be compared with the tolerance or resolution criterion used by the feature.
- `OSI-INSPECT-027`: A sensor anomaly SHALL prevent use of its observations until a valid disposition is recorded.
- `OSI-INSPECT-028`: Repeat observations SHALL identify whether the view is independent or a reacquisition.
- `OSI-INSPECT-029`: Environmental condition deviations SHALL be marked on the associated inspection record.
- `OSI-INSPECT-030`: Inspection access SHALL remain compatible with the target and vehicle keep-out constraints.
- `OSI-INSPECT-031`: Abort of an inspection motion SHALL preserve the ICD-defined safe sensor and vehicle disposition.
- `OSI-INSPECT-032`: Target illumination changes SHALL be authorized for active sensing or recorded as passive observation.
- `OSI-INSPECT-033`: Inspection records SHALL be retrievable by mission, article, feature, and acquisition time.
- `OSI-INSPECT-034`: Degraded sensor health SHALL be reported separately from degraded target view quality.
- `OSI-INSPECT-035`: Inspection conformance evidence SHALL identify the exact sensor, pose process, and environmental configuration.
- `OSI-INSPECT-036`: Final inspection closure SHALL identify unresolved anomalies and the authorized disposition.

## OSI-SRV-MANIP-1 Manipulation Applicability Profile

**Applicability:** Applies to implementations declaring OSI-SRV-MANIP-1.

- `OSI-MANIP-007`: Tool identity SHALL be verified before engagement authorization.
- `OSI-MANIP-008`: Tool datum realization SHALL be traceable to the interface coordinate frame.
- `OSI-MANIP-009`: Tool engagement evidence SHALL distinguish latch state from structural support state.
- `OSI-MANIP-010`: Tool disengagement SHALL require release authorization and verified clearance.
- `OSI-MANIP-011`: Tool mass and inertia records SHALL match the active control configuration.
- `OSI-MANIP-012`: Force sensing SHALL report validity separately from the measured force component.
- `OSI-MANIP-013`: Torque sensing SHALL report validity separately from the measured torque component.
- `OSI-MANIP-014`: Applied force SHALL remain within the lowest active ICD envelope.
- `OSI-MANIP-015`: Applied torque SHALL remain within the lowest active ICD envelope.
- `OSI-MANIP-016`: Manipulation motion SHALL remain inside the approved workspace and keep-out volumes.
- `OSI-MANIP-017`: Stopping distance SHALL be demonstrated using the active tool and control configuration.
- `OSI-MANIP-018`: Control-loop latency SHALL remain within the ICD operating criterion.
- `OSI-MANIP-019`: Tool actuator energy SHALL be isolated when engagement evidence becomes invalid.
- `OSI-MANIP-020`: Unexpected tool motion SHALL trigger inhibition and the mission-defined safe response.
- `OSI-MANIP-021`: Loss of command authority SHALL place manipulation in the ICD safe state.
- `OSI-MANIP-022`: Loss of feedback validity SHALL inhibit motion before the next control update.
- `OSI-MANIP-023`: Partial tool engagement SHALL prevent tool-actuated functions.
- `OSI-MANIP-024`: Tool exchange abort SHALL preserve the active latch or safe-disengagement state.
- `OSI-MANIP-025`: Tool drop prevention SHALL remain effective during loss of manipulator power.
- `OSI-MANIP-026`: Tool lifecycle records SHALL include engagements and the configuration used for each event.
- `OSI-MANIP-027`: Worksite inspection SHALL verify target and tool keep-outs before manipulation authorization.
- `OSI-MANIP-028`: Tool-actuated function authorization SHALL identify target state and interface interlock state.
- `OSI-MANIP-029`: Force-control switching SHALL require valid evidence and a controlled transition.
- `OSI-MANIP-030`: Position-control switching SHALL require valid evidence and a controlled transition.
- `OSI-MANIP-031`: Manipulator configuration changes SHALL be checked against the active workspace envelope.
- `OSI-MANIP-032`: Collision detection evidence SHALL identify sensor source, validity, and response latency.
- `OSI-MANIP-033`: A dropped or detached tool SHALL enter a logged lost-tool disposition.
- `OSI-MANIP-034`: Tool health anomalies SHALL prevent reuse until authorized resolution.
- `OSI-MANIP-035`: Manipulation conformance evidence SHALL identify exact tool, robot, target, and ICD revisions.
- `OSI-MANIP-036`: Post-operation tool inspection SHALL verify latch, actuator, and contact-feature condition.

## OSI-CORE-1 Integrated Applicability Profile

**Applicability:** Applies to implementations declaring OSI-CORE-1.

- `OSI-CORE-014`: A core manifest SHALL identify every required component profile and revision.
- `OSI-CORE-015`: Cross-profile configuration validation SHALL cover geometry, load, power, and operating-state compatibility.
- `OSI-CORE-016`: Session establishment SHALL require validated identity and profile-negotiation evidence.
- `OSI-CORE-017`: State-changing commands SHALL require authorization evidence from the active core state machine.
- `OSI-CORE-018`: Grapple lock SHALL remain verified when electrical or payload functions are enabled.
- `OSI-CORE-019`: Auxiliary power SHALL remain disabled until all core prerequisite evidence is valid.
- `OSI-CORE-020`: Fluid transfer SHALL remain inhibited unless the core grapple and authorization states permit servicing.
- `OSI-CORE-021`: Payload exchange SHALL remain inhibited until retention and interface configuration evidence agree.
- `OSI-CORE-022`: Inspection functions SHALL remain non-servicing until a separate servicing authorization is active.
- `OSI-CORE-023`: Manipulation functions SHALL remain inhibited until tool and target interlocks agree.
- `OSI-CORE-024`: Environmental validity SHALL be checked at every core phase boundary.
- `OSI-CORE-025`: Cross-profile limit conflicts SHALL inhibit operation and identify the conflicting record.
- `OSI-CORE-026`: Unit mismatch across component records SHALL prevent configuration approval.
- `OSI-CORE-027`: Time correlation SHALL meet the strictest applicable component-profile criterion.
- `OSI-CORE-028`: A core fault SHALL identify the affected profile dependency and mission response.
- `OSI-CORE-029`: Loss of communication SHALL produce one end-to-end disposition shared with each connected vehicle.
- `OSI-CORE-030`: Core state logs SHALL link each transition to configuration identity and evidence source.
- `OSI-CORE-031`: Abort evidence SHALL remain available independently of the primary servicing software path.
- `OSI-CORE-032`: Nominal core paths SHALL be demonstrated with the exact controlled component configurations.
- `OSI-CORE-033`: Boundary core paths SHALL be demonstrated at or across each ICD-defined operating bound.
- `OSI-CORE-034`: Fault core paths SHALL demonstrate isolation, inhibition, and mission-safe disposition.
- `OSI-CORE-035`: Recovery paths SHALL require renewed prerequisite evidence before operation resumes.
- `OSI-CORE-036`: Core configuration changes SHALL invalidate operations until dependency closure is revalidated.
- `OSI-CORE-037`: Core conformance SHALL be rejected while any required component record contains unresolved TBD values.
- `OSI-CORE-038`: The core transport binding SHALL match the manifest and both endpoint declarations.
- `OSI-CORE-039`: Core evidence SHALL identify the exact software, hardware, ICD, and profile revisions used.
- `OSI-CORE-040`: An authorized override SHALL be recorded with scope, duration, approver, and affected prerequisite.
- `OSI-CORE-041`: End-to-end safe separation SHALL require grapple, fluid, payload, and electrical disposition evidence.
- `OSI-CORE-042`: Core mission closure SHALL identify residual state, enabled energy, and unresolved anomalies.
- `OSI-CORE-043`: Integrated core conformance evidence SHALL demonstrate both endpoint compatibility and independent evidence validity.
