# RF TNC and EPS controller preliminary firmware design

**Document ID:** SQSO-SDD-BOARD-001

**Revision:** A

**Date:** 2026-12-05

**Status:** Proposed PDR input for `TNC_DES` and `EPS_DES`. DA-22 remains open.

These are two independently built and released software items. Their requirements and ICDs govern timings, ranges
and hardware boundaries. Review the task split, peripheral allocation, fault states and test sequence before starting
target implementation. The proposed toolchains are pinned `no_std` Rust for the STM32L431 TNC and C11 with TI
MSP430-GCC for the MSP430FR2355 EPS controller. [TNC requirements](TNC_FIRMWARE_REQUIREMENTS.md) · [EPS requirements](EPS_CONTROLLER_FIRMWARE_REQUIREMENTS.md) · [Software development plan](SOFTWARE_DEVELOPMENT_PLAN.md)

## RF TNC on the STM32L431

| Component | Proposed design and failure behavior | Requirements |
|---|---|---|
| Startup and configuration | Put keying, tone-valid and receiver-health outputs in their reset states, start the hardware watchdog per option bytes, and validate the compiled configuration and calibration records before enabling service. Load receiver and audio configuration from the defined record. Report reset cause and image identity in STATUS. | TNC-F001–F007, F060–F063 |
| OBC UART and packet path | The USART2 receiver runs a bounded port-0 KISS parser with complete-frame admission and a minimum two-frame transmit queue. UART errors discard the current packet through the next delimiter. A serializer owns outbound framing and inserts STATUS only between whole frames. Use the shared `sqso-protocol` formats and CRC. RF receive bytes enter only the HDLC receiver and outbound KISS data path. | TNC-I001–I013, F010–F014 |
| Receiver and repeat audio | At each 80 µs CFM sample, produce the bounded high-pass-filtered DAC2 output and hand a sample to the Bell 202 demodulator through a bounded path. Count missed samples. Use the FCS-valid HDLC output for outbound KISS. Service CMX138A tone-status changes and hold tone-valid low whenever receiver/tone configuration is unhealthy. Keep sampling enabled during OBC packet transmission. | TNC-F011–F015, F030–F034, P001–P005 |
| Modulator and keying | One transmit state machine progresses from idle through key delay, frame, tail and unkey. Preflight each transmission against the duty-history window. Check hardware permit before keying and synthesizer lock at the end of key delay. Route permit and lock loss into the abort path and measure the worst-case response. Use timer-driven DAC1 DMA for phase-continuous AFSK. Allocate PA8 to a hardware timer output whose compare forces it inactive even if software stops progressing. | TNC-F020–F028 |
| Supervision and SPI | Schedule configuration and scrub in bounded transfers with explicit maximum latency for CFM and tone interrupts. Use the flight receiver-only command set. Keep the health decision and watchdog service in the main loop. A failed health criterion suppresses `RX_ALIVE` and eligible receiver resets are rate-limited. | TNC-F004, F006–F007, F040–F056 |

**PDR review questions.** Confirm the PA8 alternate function, timer output fail state, force-low compare and DMA/interrupt
mapping on the schematic. Demonstrate that the shared SPI transactions can neither drop CFM samples nor miss the CMX138A
response bound. Verify the LMX2571 can take its register image while in the specified power-down state. Allocate CPU
time by measuring the 12.5 kS/s sample path, 50 kS/s DAC DMA and the concurrent processing load against TNC-C004. Record
the test-only configuration and the controlled frequency inputs for a flight build separately from its release evidence.
[TNC requirements](TNC_FIRMWARE_REQUIREMENTS.md) · [RF board design](../../hardware/electrical/rf/RF_BOARD_DESIGN.md)

## EPS controller on the MSP430FR2355

| Component | Proposed design and failure behavior | Requirements |
|---|---|---|
| Startup, acquisition and persistence | Establish safe GPIO and high-impedance DAC states before enabling outputs. Start the watchdog before allowing actuation. Use bounded monitor reads, reset-cause capture and the specified two-copy CRC-protected FRAM record. Exercise resets between writes and readback. Keep the AFE interface read-only and compare settings to the acceptance record. | EPSC-F001–F006, F010–F015, F063 |
| I²C target and telemetry | Validate each complete I²C write against the register definition before applying any command. Freeze one complete measurement snapshot for the duration of each read. Publish the next snapshot only after acquisition completes and protect the active reader from buffer reuse. Bus recovery reinitializes the target interface while preserving control outputs. Generate address and field definitions from a shared machine-readable map checked against the OBC. | EPSC-I001–I010 |
| SOC, energy and MPPT | Separate unit conversion and plausibility checking from the SOC, energy and tracker policies. Use the AFE coulomb count with end-of-charge calibration and the low-cell SOC clamp. Apply bounded DAC steps to enabled trackers. Hold in CV/CC and release the DAC to its passive set point on a missing or low-power measurement. | EPSC-F040–F053 |
| Recharge lockout and passivation | Give each timed output one owning state machine with explicit reset and expiration paths. Independent hardware overcharge and inhibit paths remain authoritative. The lockout clear requires the EPS UNLOCK pulse and the OBC `LOCK_CLR` pulse per ICD-001. The passivation path validates both key bytes and fresh input conditions before raising its time-limited output. | EPSC-F060–F073 |
| OBC and subsystem supervision | Track heartbeat validity, delay and bounded cycle history across resets. Gate AntS power by the defined timeout and validate the tracker-disable write before any output or FRAM change. Supply register readback and ensure timeouts still run while I²C is stalled. | EPSC-F080–F092 |

**PDR review questions.** Confirm bus ownership and timing for all monitor paths, DAC channels and GPIO reset states.
Agree how the controller conservatively ages the persisted 24-hour retry history after complete power loss. Reconcile
the required 24-hour limit and the ten-heartbeat recovery path, including reset behavior, before sign-off. Confirm with
the board lead that valid overlapping lockout-clear signals meet the one-shot minimum over tolerances. Prove that a
stalled I²C transaction cannot delay expiring the passivation key or refreshing a healthy watchdog loop.
[EPS requirements](EPS_CONTROLLER_FIRMWARE_REQUIREMENTS.md) · [OBC–EPS ICD](../interfaces/ICD_OBC_EPS.md) · [EPS board design](../../hardware/electrical/eps/EPS_BOARD_DESIGN.md)

## Evidence for implementation and integration

| Gate | Evidence to collect |
|---|---|
| Host logic | TNC vectors for KISS/HDLC, boundaries and aborts, concurrent RX/TX, duty and valid STATUS. EPS cases for torn reads, stalled bus, power loss during each FRAM write, bad values and expiration or reset of every timed output. Trace coverage to the safety-critical modules in each specification. |
| Development board | Inspect reset pin states and option bytes. Measure TNC interrupt load, SPI timing and timer key release. Measure EPS acquisition, target timing and behavior with a pack and array simulator. Use instrument traces for deadlines. |
| EM and flatsat | Integrate both board images with the OBC. Run RF-board verification VI-RFB-01, -05, -07, -08 and -10 and the applicable EPS board verification and interface tests IFT-EPS-001 through -006. Archive exact image IDs, scope traces, captured packets and discrepancies. |
| FM qualification | Rebuild the reviewed configurations under controlled releases. Load identified images on the flight boards, run their qualification and retain evidence against the FM functional baseline. |

[Verification register](../verification/VI_REGISTER.md) · [Integrated schedule](../../mission/SCHEDULE.md)
