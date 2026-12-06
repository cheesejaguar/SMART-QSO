# SMART-QSO launch readiness plan

**Document ID:** SQSO-LRP-001

**Revision:** A

**Date:** 2026-12-05

**Status:** Working plan for Phase B and the independent PDR.

## Current maturity

SMART-QSO is in **Phase B, before independent Preliminary Design Review (PDR)**. The custom electronics have
schematic capture, netlists, BOMs and electrical rule checks. The mechanical stack has CAD and finite-element
analysis. The October engineering assessment dispositioned 412 review discrepancies, with hardware and external
evidence carried into planned verification and decision items. The hardware tracker records zero PCB layouts and
no hardware ordered, built or tested. Pin assignments are provisional and the OBC firmware has yet to run on an
STM32L4R5ZI. Eight critical elements were assessed at TRL 3. The verification-item register records **0 of 228
closed**. It also records 22 dated actions, while the requirement verification matrix governs requirement closure.
[Baseline](../docs/BASELINE_PARAMETERS.md) · [Engineering review](../docs/reviews/CDR/CDR_2026_DESIGN_REVIEW.md#7-verdict) · [Technology readiness](../docs/project/TECHNOLOGY_READINESS_ASSESSMENT.md) · [Hardware tracker](../docs/project/HARDWARE_READINESS_TRACKER.md) · [Verification register](../docs/verification/VI_REGISTER.md)

PDR is planned for **2027-01-12**, independent CDR with engineering-model (EM) results for **2027-09-28**, and the
planning launch for **2028-11-01**. The schedule model gives the environmental campaign 71 days of float against
the launch-provider deadline, about four days beyond the mission's 67-day schedule-margin target. It assumes two
layout designers, funding dates, a viable orbit and an integrator agreement. The licensee has draft filings and
the repository records no launch booking. With one layout designer the same model misses the deadline by 20 days.
Use signed decisions, quotations and actual dates to refresh the
schedule before committing to the launch window. [Integrated schedule](SCHEDULE.md#3-critical-path-and-margin) · [Orbital access](../docs/ORBITAL_ACCESS.md)

## Ten highest-impact actions

Ranked by ability to unblock the next review or build, retire mission-loss risk, and reduce the risk of costly
rework. Licensing, launch access, procurement and bench preparation should start in parallel. PI means principal
investigator. EM and FM mean engineering model and flight model. Role assignments follow the project plan.

| # | Action, accountable role and timing | Implemented preparation | Evidence to finish the action |
|---|---|---|---|
| 1 | Convene the independent PDR and decide the baseline. PI. Reconcile the board appointment now, distribute the package by 2026-12-29, and hold the planned 2027-01-12 review. | Current [review packet](../docs/reviews/INDEPENDENT_PDR_PACKAGE.md) with the evidence index, unresolved decisions and record for the board. | Chair and at least two external reviewers with conflicts recorded. Signed minutes and dispositions for the chair decisions, change requests and requirement wordings under DA-01 and DA-20. Log review actions before the PI decides whether EM commitments can proceed. |
| 2 | Fund the EM and release PCB layout and long-lead procurement. PI and board leads. DA-04 by 2026-12-15, panel RFQ by 2026-12-31 and pre-order reviews by 2027-01-15. | [Layout and procurement release checklist](#layout-and-procurement-release) covering two layout lanes, vendor data and release outputs. | Two layout agreements, committed EM funds or a rerun funding scenario, supplier quotes and current manufacturer drawings, completed DA-18 and DA-19 checks at their applicable gates, and peer-reviewed EM fabrication outputs. |
| 3 | Recover the spectrum and orbital-debris schedule. Licensee and systems engineer. Reconcile the November requests now, prepare the January FCC and IARU submissions. | [Filing dependency checklist](#spectrum-and-orbital-debris) and dated-action report. | Receipts or correspondence for the requests, DAS agreement and saved results reconciled to the debris assessment, recorded FCC consultation, filed notification and IARU request, and frequency or altitude decisions through change control. |
| 4 | Establish the contracting entity and obtain written launch offers. PI. Entity and integrator RFQs by 2026-12-31, contract and mission inputs by 2027-06-30. | [Integrator RFQ](#integrator-rfq-draft) and response fields keyed to the orbit and provider data the design needs. | Written quotes at both orbit cases, down-selection decision, signed agreement and mission-specific ICD, environments, shock, dispenser thermal and inhibit requirements. Use the existing backup decision if the primary path misses its gate. |
| 5 | Resolve safety and mechanical issues that can change the hardware. Safety and mechanical leads with EPS/RF. PDR and applicable pre-layout gates. | [Safety and venting worksheet](#safety-and-venting) with a numeric CAD envelope screen, missing vent sections and the first control demonstrations. | Reviewed inhibit independence, verified free vent paths and drawing callouts, documented fuse and lockout inputs, measured control evidence on the EM and hazards updated by the safety lead. |
| 6 | Design and deliver the EPS and RF board firmware. Flight software lead with board leads. Reconcile DA-22 now and review designs in the PDR packet. | [Board firmware preliminary design](../docs/software/BOARD_FIRMWARE_DESIGN.md) for both controllers, with explicit review questions and host-to-EM tests. | PI toolchain decision, approved peripheral mappings, implementation and host/dev-board tests, then controller integration on EM and qualification on FM. |
| 7 | Run the production OBC image on real hardware. Flight software lead. Start as soon as a NUCLEO-L4R5ZI and instruments are available. | [HIL evidence sequence](#obc-hardware-in-the-loop) with a decoder for the baseline AX.25 beacon on raw captures and the OBC's FCS-free KISS interface. | Record exact firmware image, wiring, measured startup, watchdog, loop time and stack use, followed by interface captures. Repeat flight pin and monitor checks on the OBC EM. |
| 8 | Establish two command sites and rehearse first contact. Licensee and ground lead. DA-10 by 2027-01-05, end-to-end demonstration before L−2 months. | [Ground rehearsal](#ground-and-first-contact) tracing the actual beacon, command confirmation and GNSS-to-ephemeris output. | Signed agreements with independently capable stations at least 1,000 km apart, documented site evidence, a test-station rehearsal including TX-OFF and delivery of an accepted ephemeris product via test interfaces. |
| 9 | Build the EM, correlate the design and pass an independent CDR. Test lead and subsystem leads. Bring-up from June 2027, CDR planned 2027-09-28. | [EM evidence sequence](#engineering-model-test-and-cdr) keyed to governing verification items and the reliability decision. | Measured RF, deployment, power, thermal, vibration and EMC results at the applicable levels, anomalies dispositioned, model correlation and technology readiness reassessed with EM evidence. |
| 10 | Qualify the FM and deliver the launch acceptance package. PI, test and operations leads. After the CDR through the pre-ship review. | [Flight release checklist](#flight-acceptance-and-delivery) linking as-built evidence, qualification and launch constraints. | Approved as-built release, protoflight and post-environment functional records, retained safety evidence, accepted regulatory and provider deliverables, signed pre-ship review and receipt at the integrator. |

## Reconcile the first deadlines

As of this snapshot, the following dates have passed and completion is unrecorded in the repository. Confirm actual
status with each owner. For an incomplete action, record the recovery date and the downstream effect in the schedule.

| Baseline date | Record to obtain | Follow-on gate |
|---|---|---|
| 2026-11-06 | NASA DAS request receipt (DA-06) and ISIS AntS RFQ with ICD request (DA-19) | 2026-12-15 DAS agreement and RF layout inputs |
| 2026-11-13 | Manufacturer drawings review (VI-RFB-12 in DA-19) | RF layout before 2027-02-16 |
| 2026-11-15 | FCC consultation request and agenda (DA-11) | 2027-01-05 meeting and 2027-01-19 early filing |
| 2026-12-01 | PDR board appointment and language decisions (DA-03 and DA-22) | PDR packet distribution and firmware design review |

Run `python3 scripts/mission_readiness.py --as-of 2026-12-05 --through 2027-01-15` from the repository root to
list open schedule actions, dated checkpoints in their descriptions and first verification events with owners and
source locations. The report uses repository status. Pass the current date at each status review. The schedule
sets the deadlines, the verification matrix records requirement closure, and change control records baseline
decisions. [Integrated schedule](SCHEDULE.md#5-decision-points-and-dated-actions) · [Verification matrix](../docs/verification/VERIFICATION_MATRIX.md) · [Change request log](../docs/project/CHANGE_REQUEST_LOG.md)

## Layout and procurement release

- **Staff and fund.** Assign designer A to EPS then carrier and designer B to OBC then RF and auxiliary boards.
  Obtain quotes with a defined fabrication release, engagement dates and responsibilities for DRC and assembly
  review. Record the EM funding decision and any authorization to start layout on the review package.
- **Before layout or purchase.** Close each applicable drawing and BOM review at its existing gate. In particular,
  request RF connectors and coax evidence, carrier guides and height drawings, AntS command and temperature data,
  and panel sweep/1 mm offset confirmation. Review connector fit, harness outgassing, the EPS fuse ratings and
  transient suppressor leakage, and the carrier line-by-line MPN check. Record manufacturer revision, page, result
  and disposition beside each BOM or verification item. Use the hardware tracker to record quote, order and receipt.
- **Before fabrication.** Compare the layout netlist with the released schematic, check pin mapping and stackup
  against the board and harness interface data, and peer-review DRC, STEP fit in the stowed stack, fabrication and
  assembly drawings and matching BOM/pick-and-place data. Capture the release revision and which test article uses it.
  [Hardware tracker](../docs/project/HARDWARE_READINESS_TRACKER.md) · [Cross-board interface](../hardware/electrical/INTERCONNECT.md) · [Build versus buy](../docs/hardware/BUILD_VS_BUY.md)

## Spectrum and orbital debris

- Request or recover the DAS agreement and record the software version, inputs, cases, reproducible output and
  comparison against ODAR Draft D. Prepare the Draft E update for the early FCC filing. If DAS moves the feasible
  ceiling, raise the altitude change before launch negotiation under DA-06.
- Use the FCC consultation agenda to capture answers on the ITU API route, early failure and disposal, loss-of-contact
  timing and the receiver-failure beacon. Have the licensee review the stated fallback orbit with those answers in hand.
- Verify station agreements and the API/ODAR attachments before the planned FCC notification and subsequent IARU request.
  Log submitted artifacts and receipts. Update the frequency configuration through a change request when coordination
  is evidenced. [Regulatory roadmap](../docs/regulatory/REGULATORY_ROADMAP.md) · [ODAR](../docs/regulatory/filings/ODAR_SMART-QSO.md) · [IARU coordination](../docs/regulatory/IARU_COORDINATION.md)

## Integrator RFQ draft

**Subject** · SMART-QSO 1U rideshare quote and interface data for late 2028

SMART-QSO is a 1U CubeSat in preliminary design. Please quote a late-2028 launch and deployment into a nominal
475 km sun-synchronous orbit, with a 3σ-high mean deployment altitude (or apogee for an eccentric orbit) at or
below 485 km. Please provide a separate 460 km case. For each case, identify the candidate flight, deployer, slot,
price, deposit, rebooking terms and injection dispersion. If available, include recent comparable drop-off altitudes.

Please confirm which mission-specific ICD and environments will be supplied and when. We need the coupled-loads
approach, attenuated shock maximum predicted environment at the spacecraft interface, dispenser thermal history
through deployment and deployer ICD. Please identify applicable battery, inhibit, failure-tolerance and SSCMAN
91-710 requirements, accepted test and shipment milestones, export path, and post-deployment ephemeris handoff.

**Reply fields** · Record provider, response date, signer, each orbit and dispersion, flight and deployer, ICD and
environment delivery timing, commercial terms, missing data and action owner in the orbital access plan. The
contracting entity and export review govern who sends which material. [Orbital access](../docs/ORBITAL_ACCESS.md#5-decision-points) · [Launch requirements](../docs/mission/LAUNCH_VEHICLE_REQUIREMENTS.md)

## Safety and venting

For DA-15 and VI-LV-12, the CDS envelope gives a gross upper volume of 100 × 100 × 113.5 mm, or 1,135,000 mm³.
The 50.8 m limit requires at least **22.35 mm²** net vent area at that volume. The RF board design reports V/A of
3.2, 4.1 and 9.4 m for the three shield cavities. Carry those forward with the actual drawing and keepout checks.

| Volume | Evidence to enter in the CAD review | Current disposition |
|---|---|---|
| Gross stowed stack | Smallest unobstructed sections to the dispenser exterior, with panels and access hardware installed | CAD envelope size screened. Effective vent area awaits path tracing. |
| Battery clamp cavity | Nominal bounding box 71 × 80 × 24 mm, 136,320 mm³. Screen for at least 2.69 mm² of net vent area. | Trace the routes past ends, straps and adjacent structure. The CAD cuts both end caps while the mechanical design describes a solid +X cap. Reconcile the drawing before crediting a path through either cap. |
| Pocket behind heat spreader | Screen the nominal 100 × 100 mm full body footprint from carrier top at z = 19.6 mm to RF substrate bottom at z = 34.8 mm. The resulting 152,000 mm³ requires at least 3.00 mm² of net vent area. | Locate the actual pocket boundaries and trace paths past the plate, flanges, board, gaskets and harness. |
| RF receive, transmit and digital cans | Confirm the per-lid vents in the released drawing and the route through the surrounding stack | Cavity-level design analysis exists. Verify against the released layout. |

For each pocket record drawing revision, volume upper bound, parallel exits, the smallest free section along each
route and the common downstream bottleneck. Compute `V/A (m) = V (mm³) / A (mm²) / 1000` using worst-case tolerances.
Check purchased enclosures against their supplier drawings. Add any needed opening and its keepout to the drawing.
Recompute the nominal area targets with `software/simulation/cdr/launch/leop_feasibility.py --out <dir>`.
The worksheet leaves VI-LV-12 open pending that review.
[CAD model](../hardware/mechanical/model.py) · [Mechanical design](../hardware/mechanical/MECHANICAL_DESIGN.md) · [RF vent design](../hardware/electrical/rf/RF_BOARD_DESIGN.md) · [Launch requirements](../docs/mission/LAUNCH_VEHICLE_REQUIREMENTS.md)

Start the safety evidence sequence with VI-SAF-02 schematic independence, then test the as-built pack overcharge
controls, the three deployment inhibits and hardware TX-OFF independently. Use the system safety package to record
control-level evidence, battery-lot and transport disposition, and faults that require a redesign or supplier input.
[System safety data package](../docs/safety/SYSTEM_SAFETY_DATA_PACKAGE.md) · [Battery safety assessment](../docs/environment/BATTERY_SAFETY_ASSESSMENT.md)

## OBC hardware-in-the-loop

1. Inventory the NUCLEO-L4R5ZI, capture equipment and power source. Build the release image, record the commit,
   toolchain, image hash and development-board pin differences. Keep the logs with the test article and test IDs.
2. Run the bring-up order in the HIL plan. Capture startup and reset cause, watchdog timeout, stack guard,
   loop timing, stack watermark and power. Use the existing probe scripts and retain their raw output.
3. Capture USART2 in HIL-030 and compare decoded frame identity and telemetry to the debug console. Use
   `python3 software/ground/tools/beacon_decoder.py --kiss-file usart2.bin` for the OBC-to-TNC stream. Archive raw
   bytes and analyzer settings. At the EM, repeat with the connected TNC, run transmit inhibit tests with the designated fixture, and
   run the sensor and separation interface tests with real inputs. Scope both lines for V-EPS-9 to confirm the
   OBC's 220 ms nominal pulse and the actual overlap with `UNLOCK`.
   [HIL test plan](../software/flight/tests/hil/HIL_TEST_PLAN.md) · [Ground decoder](../software/ground/tools/beacon_decoder.py)

## Ground and first contact

1. Capture each candidate station's single-site command capability and required site measurements from the ground
   station plan. Record agreement, operator role, station index, common UTC and acknowledgement/counter handoff.
2. Rehearse the first contact on a recorded or bench data stream. Record receipt UTC independently of the beacon's
   boot-relative `T`. Decode the source, mode, SOC, battery voltage, sun state and RF state. Use test credentials in
   the command rehearsal and retain acknowledgements and the measured TX-OFF result for the bench test.
3. Replay a GNSS pass archive through the existing ephemeris tool, retaining residuals, OEM with covariance and
   timestamps from first contact through output generation. Use the designated external test interfaces for the
   subsequent VI-LV-13 demonstration and record their acknowledgements.
   [Ground station design](../docs/ground/GROUND_STATION_DESIGN.md) · [Operator ephemeris](../docs/ground/ORBIT_DETERMINATION_AND_EPHEMERIS.md) · [Commissioning plan](../docs/operations/COMMISSIONING_PLAN.md)

## Engineering-model test and CDR

- Assign a test lead and secure facilities, instrumentation, pod and EM configuration. Capture hardware IDs,
  firmware hashes, calibration, acceptance limits, raw data and discrepancy dispositions with each test.
- Bring up the board stack and verify interfaces and fault recovery. Characterize the RF chain, EPS load steps
  and protected outputs, actuator interference, battery controls and deployment on the EM. Correlate thermal
  balance, structural response, antenna pattern and EMC with VI-03 through VI-06. Use DA-21 to disposition shock.
- Execute the applicable reliability runs after the PI records DA-02. Update the verification and technology
  readiness records with actual evidence, margin changes and unresolved anomalies for the independent CDR.
  [Environmental test plan](../docs/environment/ENVIRONMENTAL_TEST_PLAN.md) · [Flatsat configuration](../docs/integration/FLATSAT_CONFIGURATION.md)

## Flight acceptance and delivery

- Tie the approved physical configuration to the serialized FM, released drawings, firmware hashes, deviations,
  lot records and safety status. Review the mission ICD's test levels and their approved tailoring at test readiness.
- Record FM functional baseline and repeat after applicable vibration, thermal vacuum, EMC and deployment tests.
  Close due requirements with evidence. Record test failures and change impact before approving any retest or waiver.
- At pre-ship, confirm pack transport evidence, handling and stowed inhibits, launch provider data acceptance,
  license and coordination status, orbital access decision points and trained staffing. Capture signed review and
  delivery receipts. [Pre-ship checklist](../docs/integration/PRE_SHIP_CHECKLIST.md) · [Launch readiness review](../docs/reviews/LAUNCH_READINESS_REVIEW.md) · [Launch campaign checklist](../docs/operations/LAUNCH_CAMPAIGN_CHECKLIST.md)
