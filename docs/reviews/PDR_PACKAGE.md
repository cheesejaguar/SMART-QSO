# SMART-QSO Preliminary Design Review (PDR) Package

> **Historical record (2026-01-02).** Superseded for current values by
> [`docs/BASELINE_PARAMETERS.md`](../BASELINE_PARAMETERS.md) and
> [`docs/reviews/CDR/CDR_2026_DESIGN_REVIEW.md`](CDR/CDR_2026_DESIGN_REVIEW.md). It is the PDR package generated on
> 2026-01-02 with the self-assessed review records (finding PI-03). No independent PDR has been held: the project is
> in Phase B (pre-PDR), and the independent PDR (2027-01-12) and CDR (2027-09-28) are planned in `mission/SCHEDULE.md`
> (BASELINE §1). The record is kept as written; its values, statuses, approvals and the dated "superseded" notes in
> its body are those of their dates and are not to be cited. Still useful for: the January 2026 requirements and
> design as the funding audit found them. The [draft independent PDR package](INDEPENDENT_PDR_PACKAGE.md) follows
> the distribution deadline in DA-03. Index of the review documents: [README.md](README.md).

> **Funding audit notice (2026-10-14): internal self-assessment, not an independent review.**
> This record was generated on 2026-01-02 without named independent reviewers, signatures, or a
> RID/RFA log. Its PASS/APPROVED/COMPLETE statements are **not substantiated** and must not be cited
> to funders or regulators as review outcomes. See `docs/funding_audit/FUNDING_AUDIT_REPORT.md` and
> finding PI-03 in `docs/funding_audit/FINDINGS_REGISTER.md`.

**Document Number**: SMART-QSO-PDR-001
**Version**: 1.4
**Date**: 2026-01-02
**Status**: Ready for Review

**Mission**: SMART-QSO 1U CubeSat - Onboard AI for Amateur Radio Transponder

**Governing Standards**:
- NPR 7120.5 Rev F - NASA Space Flight Program and Project Management Requirements
- NPR 7123.1 Rev E - NASA Systems Engineering Processes and Requirements
- NPR 7150.2 Rev B - NASA Software Engineering Requirements

**Heritage**: NASA Ames Research Center Small Satellite Division (GeneSat, PharmaSat, O/OREOS, EcAMSat)

---

## Executive Summary

SMART-QSO is a 1U CubeSat technology demonstration mission experimenting with onboard agentic AI to manage an amateur radio transponder. The satellite uses TinyML/TinyLM models accelerated by a Jetson Orin Nano to learn power availability, predict regional demand, prioritize QSOs fairly, and compose dynamic beacons.

This PDR package demonstrates that:
1. System requirements are complete and traceable
2. Preliminary design is feasible and meets requirements
3. Technical risks are identified and mitigated
4. Development approach follows NASA standards
5. Project is ready to proceed to Critical Design Review

---

## 1. PDR Entry Criteria Status

| Criterion | Status | Evidence |
|-----------|--------|----------|
| System Requirements Review (SRR) complete | PASS | Requirements baselined |
| Requirements traced to ConOps | PASS | RTM document |
| Technical Performance Measures defined | PASS | SEMP document |
| Risk assessment complete | PASS | Risk Register |
| Preliminary design defined | PASS | SDD document |
| Interface requirements documented | PASS | ICD documents |
| Software Development Plan approved | PASS | SDP document |
| Test approach defined | PASS | STP document |

---

## 2. Documentation Package

### 2.1 Project Management Documents

| Document | Number | Status | Location |
|----------|--------|--------|----------|
| Systems Engineering Mgmt Plan | SMART-QSO-SEMP-001 | Complete | `docs/project/SEMP.md` |
| Configuration Mgmt Plan | SMART-QSO-CMP-001 | Complete | `docs/project/CONFIGURATION_MANAGEMENT_PLAN.md` |
| Risk Register | SMART-QSO-RISK-001 | Complete | `mission/RISK_REGISTER.md` |

### 2.2 Requirements Documents

| Document | Number | Status | Location |
|----------|--------|--------|----------|
| Software Requirements Spec | SMART-QSO-SRS-001 | Complete | `docs/software/SOFTWARE_REQUIREMENTS.md` |
| Requirements Traceability Matrix | SMART-QSO-RTM-001 | Complete | `docs/requirements/REQUIREMENTS_TRACEABILITY.md` |

### 2.3 Design Documents

| Document | Number | Status | Location |
|----------|--------|--------|----------|
| Software Development Plan | SMART-QSO-SDP-001 | Complete | `docs/software/SOFTWARE_DEVELOPMENT_PLAN.md` |
| Software Design Description | SMART-QSO-SDD-001 | Complete | `docs/software/SOFTWARE_DESIGN.md` |
| Software Test Plan | SMART-QSO-STP-001 | Complete | `docs/software/SOFTWARE_TEST_PLAN.md` |

### 2.4 Interface Control Documents

| Document | Number | Status | Location |
|----------|--------|--------|----------|
| OBC-EPS Interface | SMART-QSO-ICD-001 | Complete | `docs/interfaces/ICD_OBC_EPS.md` |
| OBC-Jetson Interface | SMART-QSO-ICD-002 | Complete | `docs/interfaces/ICD_OBC_JETSON.md` |
| Beacon Format | SMART-QSO-ICD-006 | Complete | `docs/interfaces/ICD_BEACON_FORMAT.md` |

---

## 3. Technical Summary

### 3.1 Mission Overview

**Objective**: Demonstrate TinyML/TinyLM inference in orbit for autonomous transponder management and beacon generation.

**Key Parameters**:
| Parameter | Value |
|-----------|-------|
| Form Factor | 1U CubeSat |
| Mass Budget | < 1.5 kg (threshold), < 1.2 kg (goal) *(superseded 2026-10-16: limit 2.00 kg; bottom-up CBE 1.69 kg, predicted 1.92–2.00 kg, `docs/environment/MASS_BUDGET.md` v2.0; BASELINE §4 carries CBE ≈ 1.51 kg pending the PI)* |
| Orbital Altitude | 400-500 km |
| Design Life | 1 year (minimum) |
| Deorbit | < 5 years (passive) |

### 3.2 System Architecture

```
+-------------------------------------------------------+
|                    SMART-QSO 1U CubeSat               |
|                                                       |
|  +-------------+    +-------------+    +----------+   |
|  |   Structure |    |     EPS     |    |   ADCS   |   |
|  | (1U frame)  |    | (solar+batt)|    | (B-dot)  |   |
|  +-------------+    +------+------+    +----+-----+   |
|                            |                |         |
|                     +------+------+         |         |
|                     |     OBC     +---------+         |
|                     | (STM32L4/   |                   |
|                     |  Apollo4)   |                   |
|                     +------+------+                   |
|                            |                          |
|               UART  +------+------+                   |
|              +------|   Jetson    |                   |
|              |      | Orin Nano   |                   |
|              |      +-------------+                   |
|              |                                        |
|       +------+------+                                 |
|       | RF Subsystem|    --> 2m/70cm Antennas         |
|       | (TX + XCVR) |                                 |
|       +-------------+                                 |
+-------------------------------------------------------+
```

### 3.3 Software Architecture

```
+------------------------------------------------------------------+
|                        APPLICATION LAYER                          |
|  +-------------+  +-------------+  +-------------+  +-----------+ |
|  | Main Task   |  | Beacon Task |  | Telemetry   |  | Command   | |
+------------------------------------------------------------------+
|                         SERVICES LAYER                            |
|  +----------+  +----------+  +----------+  +----------+           |
|  | EPS      |  | Fault    |  | Sensors  |  | Mission  |           |
|  | Control  |  | Mgmt     |  |          |  | Data     |           |
+------------------------------------------------------------------+
|                     HARDWARE ABSTRACTION LAYER                    |
|  +--------+  +--------+  +--------+  +--------+  +--------+       |
|  | GPIO   |  | I2C    |  | SPI    |  | UART   |  | Timer  |       |
+------------------------------------------------------------------+
```

### 3.4 Key Design Decisions

| Decision | Selection | Rationale |
|----------|-----------|-----------|
| OBC Processor | STM32L4/Apollo4 | Ultra-low power, flight heritage |
| AI Payload | Jetson Orin Nano Super | TensorRT INT8, power gating |
| ADCS | Passive magnetic + B-dot | Simplicity, reliability |
| RF | UHF downlink, VHF optional | Amateur band allocation |
| Software Class | Class D *(superseded 2026-10-25: NPR 7150.2D Class C; Appendix D excludes flight software from Class D; `docs/software/SOFTWARE_DEVELOPMENT_PLAN.md` §3.1)* | CubeSat risk tolerance |
| Test Approach | Protoflight | Cost and schedule |

---

## 4. Requirements Summary

### 4.1 Requirements Status

| Category | Total | Verified | Partial | Pending |
|----------|-------|----------|---------|---------|
| Functional (SRS-F) | 45 | 38 | 4 | 3 |
| Performance (SRS-P) | 8 | 1 | 0 | 7 |
| Interface (SRS-I) | 12 | 5 | 0 | 7 |
| Quality (SRS-Q) | 9 | 3 | 2 | 4 |
| Safety (SRS-S) | 5 | 2 | 1 | 2 |
| **Total** | **79** | **49** | **7** | **23** |

### 4.2 Critical Requirements

| Requirement | Description | Status |
|-------------|-------------|--------|
| SRS-F012 | Power modes SAFE, IDLE, ACTIVE (state machine) | Implemented |
| SRS-F023 | AI-generated beacon text | Implemented |
| SRS-F040 | Detect and log all fault conditions | Implemented |
| SRS-F050 | Kick hardware watchdog at least every 30 seconds | Designed |
| SRS-S001 | RF after separation only | Design |

---

## 5. Technical Performance Measures

| TPM | Threshold | Goal | Current | Status |
|-----|-----------|------|---------|--------|
| Total mass | < 1.5 kg | < 1.2 kg | TBD *(superseded 2026-10-16: limit 2.00 kg; bottom-up CBE 1.69 kg, predicted 1.92–2.00 kg, `docs/environment/MASS_BUDGET.md` v2.0; BASELINE §4 carries CBE ≈ 1.51 kg pending the PI)* | On track |
| Power generation (EOL) | > 2.0 W | > 2.5 W | TBD | On track |
| Beacon interval | < 60 s | < 30 s | 30 s *(superseded 2026-10-16: 60 s ACTIVE, 120 s IDLE, 180 s SAFE, SYS-211)* | Met |
| AI inference latency | < 10 s | < 5 s | TBD | On track |
| Link margin (downlink) | > 6 dB | > 10 dB | TBD *(superseded 2026-10-16: 1200 bps beacon at 0.5 W, +7.7 dB at 5° elevation, analysis, `docs/environment/LINK_BUDGET_ANALYSIS.md` v2.0)* | On track |
| Code coverage | > 80% | > 90% | 80%+ | On track |

---

## 6. Risk Assessment

### 6.1 Top Risks

| ID | Risk | L | C | Mitigation | Status |
|----|------|---|---|------------|--------|
| R-001 | Jetson power consumption | M | H | DVFS limiting, power gating | Active |
| R-002 | UART communication loss | L | M | Fallback to template beacons | Mitigated |
| R-003 | Memory corruption | L | H | CRC protection, TMR | Mitigated |
| R-004 | Thermal management | M | M | Duty cycling, monitoring | Active |
| R-005 | Schedule delay | M | M | Incremental development | Active |

L = Likelihood, C = Consequence

### 6.2 Risk Trend

All risks are either stable or decreasing as design matures.

---

## 7. Development Status

### 7.1 Software Development

| Module | Status | Coverage |
|--------|--------|----------|
| EPS Control | Complete | 85% |
| Fault Management | Complete | 80% |
| Sensors | Complete | 82% |
| Mission Data | Complete | 78% |
| UART Communication | Complete | 75% |
| HAL Layer | Complete | N/A |
| Main Application | Complete | 70% |

### 7.2 Build and Test Infrastructure

| Component | Status |
|-----------|--------|
| CMake build system | Complete |
| CI/CD pipeline | Complete |
| Unit test framework | Complete |
| Static analysis | Complete |
| Code formatting | Complete |

---

## 8. Schedule to CDR

| Milestone | Target Date | Status |
|-----------|-------------|--------|
| PDR | 2026-01-02 | Ready |
| Hardware procurement | PDR + 2 weeks | Pending |
| Flatsat integration | PDR + 6 weeks | Pending |
| Flight software freeze | PDR + 10 weeks | Pending |
| CDR | PDR + 12 weeks | Planned |

---

## 9. Action Items for CDR

### 9.1 Design Actions

| ID | Action | Owner | Due |
|----|--------|-------|-----|
| A-001 | Complete HAL STM32L4 implementation | SW Lead | CDR-4w |
| A-002 | Finalize power budget analysis | EE Lead | CDR-6w |
| A-003 | Complete thermal analysis | ME Lead | CDR-6w |
| A-004 | Integrate Jetson payload software | SW Lead | CDR-4w |

### 9.2 Documentation Actions

| ID | Action | Owner | Due |
|----|--------|-------|-----|
| D-001 | Complete remaining ICDs | SE Lead | CDR-4w |
| D-002 | Finalize test procedures | Test Lead | CDR-2w |
| D-003 | Complete verification matrix | SE Lead | CDR-2w |
| D-004 | Update risk register | PM | CDR-2w |

### 9.3 Test Actions

| ID | Action | Owner | Due |
|----|--------|-------|-----|
| T-001 | Achieve 80% coverage all modules | SW Lead | CDR-4w |
| T-002 | Complete integration tests | Test Lead | CDR-2w |
| T-003 | Hardware-in-loop testing | Test Lead | CDR-2w |

---

## 10. PDR Exit Criteria

| Criterion | Status | Evidence |
|-----------|--------|----------|
| Design meets requirements | PASS | RTM shows 100% allocation |
| Interfaces defined | PASS | ICDs complete |
| Risks identified and mitigated | PASS | Risk Register |
| CDR path clear | PASS | Action items assigned |
| Team concurrence | TBD | PDR meeting |

---

## 11. Recommendations

Based on this PDR package, the SMART-QSO project is recommended to proceed to the Critical Design Review phase. The following conditions apply:

1. Complete all action items before CDR
2. Achieve 80% unit test coverage on all modules
3. Complete hardware-in-loop testing on flatsat
4. Finalize all ICDs
5. Update verification matrix with test results

---

## Appendix A: Acronyms

| Acronym | Definition |
|---------|------------|
| ADCS | Attitude Determination and Control System |
| CDR | Critical Design Review |
| COTS | Commercial Off-The-Shelf |
| EPS | Electrical Power Subsystem |
| FDIR | Fault Detection, Isolation, and Recovery |
| HAL | Hardware Abstraction Layer |
| ICD | Interface Control Document |
| OBC | On-Board Computer |
| PDR | Preliminary Design Review |
| RTM | Requirements Traceability Matrix |
| SDD | Software Design Description |
| SEMP | Systems Engineering Management Plan |
| SRS | Software Requirements Specification |
| STP | Software Test Plan |
| TPM | Technical Performance Measure |

---

## Appendix B: Reference Documents

1. SMART-QSO-SEMP-001 - Systems Engineering Management Plan
2. SMART-QSO-SRS-001 - Software Requirements Specification
3. SMART-QSO-SDD-001 - Software Design Description
4. SMART-QSO-SDP-001 - Software Development Plan
5. SMART-QSO-STP-001 - Software Test Plan
6. SMART-QSO-RTM-001 - Requirements Traceability Matrix
7. SMART-QSO-CMP-001 - Configuration Management Plan
8. SMART-QSO-ICD-001 through ICD-006 - Interface Control Documents

---

**Document History**

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-01-02 | SMART-QSO Team | Initial PDR release |
| 1.1 | 2026-10-16 | SMART-QSO Team | Requirement rows use the SRS wording (finding VV-06) |
| 1.2 | 2026-10-16 | SMART-QSO Team | Dated notes beside the superseded mass, beacon interval and link margin (MASS_BUDGET v2.0, SYS-211, LINK_BUDGET_ANALYSIS v2.0; findings TB-05, TB-06); recorded values kept |
| 1.3 | 2026-10-25 | SMART-QSO Team | Dated note beside the superseded software class in §3.4 (NPR 7150.2D Class C, SDP §3.1; findings PI-18, VV-12); recorded value kept |
| 1.4 | 2026-10-27 | SMART-QSO Team | Documentation audit (post-CDR 2026): historical-record banner (superseded by BASELINE and SQSO-REV-CDR-002; no PDR held); notice cites finding PI-03 (was F-PI-03); body unchanged |
