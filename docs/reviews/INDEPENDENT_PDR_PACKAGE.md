# SMART-QSO independent Preliminary Design Review package

**Document ID:** SQSO-REV-PDR-002

**Revision:** A

**Date:** 2026-12-05

**Status:** Draft for board appointment and package preparation.

**Planned review:** 2027-01-12.

## Review objective

Determine whether the requirements, preliminary design, architecture, risk and resource plan support proceeding
to engineering-model development. Apply the tailored Table G-6 criteria in the project criteria matrix. The
planned CDR is a later review of the detailed design with EM evidence. [Review criteria](../project/CDR_CRITERIA_MATRIX.md#5-table-g-6-pdr-success-criteria-quick-look-for-the-recommended-pdr)

## Reading list and evidence to resolve

| Review topic | Evidence in the packet | Board question or input still needed |
|---|---|---|
| Mission and requirements | [ConOps](../../mission/CONOPS.md), [mission requirements](../requirements/MISSION_REQUIREMENTS.md), [system requirements](../requirements/SYSTEM_REQUIREMENTS.md), [success criteria](../mission/MISSION_SUCCESS_CRITERIA.md), [baseline](../BASELINE_PARAMETERS.md) | Does flow-down cover first contact, loss of contact and disposal? Review DA-20 wordings, and DA-01 changes and proposed chair decisions against the working design. |
| Preliminary design, margins and interfaces | [October engineering assessment](CDR/CDR_2026_DESIGN_REVIEW.md), [master pin allocation](../../hardware/electrical/INTERCONNECT.md), [mechanical CAD](../../hardware/mechanical/MECHANICAL_DESIGN.md) | Which assumptions could invalidate EMC, EPS, RF, antenna deployment, pointing or stowed volume margins? Review [draft venting evidence](../../mission/LAUNCH_READINESS_PLAN.md#safety-and-venting), supplier dependencies and the steps from schematics to releasable layouts. |
| Technology, safety and verification | [TRL assessment](../project/TECHNOLOGY_READINESS_ASSESSMENT.md), [system safety](../safety/SYSTEM_SAFETY_DATA_PACKAGE.md), [requirement verification](../verification/VERIFICATION_MATRIX.md), [verification-item register](../verification/VI_REGISTER.md), [environmental test plan](../environment/ENVIRONMENTAL_TEST_PLAN.md) | Are fallbacks viable? Are independent inhibits, battery protection and launch-critical tests adequately addressed in the preliminary design? Identify measurements required before CDR. |
| Flight and ground software | [Flight software development plan](../software/SOFTWARE_DEVELOPMENT_PLAN.md), [board firmware draft](../software/BOARD_FIRMWARE_DESIGN.md), [SIL results](../test/SIL_MISSION_SIMULATION.md), [HIL plan](../../software/flight/tests/hil/HIL_TEST_PLAN.md), [ground design](../ground/GROUND_STATION_DESIGN.md) | Confirm the target/HIL plan and board firmware implementation path. Review interface and safety questions in the board firmware draft and the DA-22 toolchain choice. |
| Resources, risk and schedule | [Project plan](../project/PROJECT_PLAN.md), [risk register](../../mission/RISK_REGISTER.md), [schedule](../../mission/SCHEDULE.md), [cost ROM](../funding_audit/LIFECYCLE_COST_ROM.md), [hardware readiness](../project/HARDWARE_READINESS_TRACKER.md) | Are EM funds, two layout lanes, test resources and the procurement schedule credible with current quotes and staffing? Review DA-02 reliability options and sensitivity to delayed inputs. |
| Launch, spectrum and operations | [Orbital access](../ORBITAL_ACCESS.md), [launch vehicle requirements](../mission/LAUNCH_VEHICLE_REQUIREMENTS.md), [regulatory roadmap](../regulatory/REGULATORY_ROADMAP.md), [commissioning](../operations/COMMISSIONING_PLAN.md) | Review the timeline for contracting entity, quotes, consultation, station agreements and early FCC/IARU submissions. Confirm impact of both altitude scenarios. |

## Distribution and decisions

1. Record board names, affiliations, technical coverage and conflicts in the project plan under DA-03. The board
   needs a chair and at least two outside reviewers covering systems, electrical/RF and software.
2. Record the source commit and attached evidence revisions for distribution. `PDR_PKG` has an early finish of
   2026-12-15 in the CPM schedule. DA-03 sets the distribution latest date of 2026-12-29 for the 2027-01-12 review.
   Confirm the date with the board after reconciling the earlier appointment and firmware design dates.
3. Attach the current action report, cost and schedule assumptions, and the PI decision list. The PI records the
   dispositions for DA-01 changes and chair decisions, DA-02 reliability programme, DA-04 layout start, DA-20
   requirement wordings and DA-22 toolchains in their governing documents.
4. Capture findings against the criteria with severity, owner, due date, closure evidence and the gate affected.
   Record the board's recommendation and the PI's authorization or conditions for proceeding. Update the
   controlled requirements and make the functional baseline tag after the review under the configuration plan.
   [Schedule actions](../../mission/SCHEDULE.md#5-decision-points-and-dated-actions) · [Change control](../project/CHANGE_REQUEST_LOG.md) · [Configuration management](../project/CONFIGURATION_MANAGEMENT_PLAN.md)

## Review record to complete at the meeting

| Field | Record |
|---|---|
| Review date and package commit | Pending |
| Chair, reviewers, affiliations and conflicts | Pending |
| Tailored criteria assessed and open actions | Pending |
| Board recommendation and signed minutes | Pending |
| PI disposition and EM release conditions | Pending |
| Functional baseline tag and action follow-up | Pending |
