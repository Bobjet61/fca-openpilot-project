# Safety Policy

This repository concerns steering, acceleration, braking, and CAN safety. A defect can cause a collision, injury, death, or damage to factory safety systems. Treat every change as safety-critical until proven otherwise.

## Non-negotiable rules

- The driver remains responsible for the vehicle and must be able to take over immediately.
- Never describe a replay, simulation, or single-vehicle drive as proof of safety.
- Never weaken Panda safety merely to make a command transmit.
- Never suppress or cosmetically hide a real EPS, ACC, ABS, AEB, or CAN fault.
- Never flash firmware whose hardware target, source commit, build provenance, and signature have not been verified.
- Never connect an external Panda during a generic internal-Panda auto-flash unless the flash path explicitly identifies and protects each device.
- Never road-test a change that has not passed source review, focused tests, upstream safety tests, bench checks, and a fail-safe audit.
- Do not test emergency behavior in traffic. Use simulation, replay, a bench, or a controlled closed course.

## Fail-closed behavior

“Fail closed” means uncertainty removes experimental authority and returns control to the safer available state. It does not mean the vehicle is guaranteed safe.

It also does not prove that OEM AEB or any other factory protection remains available after a wiring or ownership change.

Examples:

- A stale or ambiguous radar track cannot initiate acceleration or braking.
- A malformed button frame is rejected or handled by a tightly bounded, tested exception—not accepted generically.
- Loss of ownership heartbeat stops substituted commands.
- A pedal press, disengagement, fault, invalid gear, or stale sensor input clears experimental state.
- A component timeout removes supplemental authority instead of preserving a stale command.

## Required review layers

### Host control

- Inputs are fresh, finite, and scoped to the intended vehicle.
- State cannot leak across disengagement, pedal override, lead switch, reboot, or mode change.
- Supplemental braking can only make an existing safe path more conservative and is bounded in time and magnitude.
- Steering-feedback filters remain bounded, cannot bypass Panda limits, and are tested for sign changes, driver override, saturation, and invalid-input passthrough. Because they modify feedback, they can change requested torque.

### Panda safety

- Every new safety parameter is narrowly scoped.
- RX validity, counters, checksums, forwarding, TX allowlists, torque limits, and rate limits are tested.
- Stock behavior remains unchanged when the feature is disabled.
- Full Chrysler/Panda safety tests pass on the exact source used to build firmware.

### Harness and forwarding

- CAN topology is documented before code changes.
- Both sides of an isolated bus receive the intended, checksum-correct representation.
- A forwarding change cannot duplicate a message, create a loop, or silently bless corruption.
- Recovery and rollback are rehearsed before a flash.

## Acceptance ladder

| Level | Meaning | Minimum evidence |
| --- | --- | --- |
| A0 | Analysis only | Design review or offline calculation |
| A1 | Shadow only | Runtime telemetry with no actuation path |
| A2 | Lateral actuation | Focused tests, Panda safety tests, bench, replay, closed course |
| A3 | Factory-long extension | All A2 gates plus stop/hold/resume state-machine and button-fault testing |
| A4 | Experimental full longitudinal | All prior gates plus planner, actuator, perception, fault, and closed-loop validation |

Evidence strength is tracked separately in [docs/EVIDENCE_LEVELS.md](docs/EVIDENCE_LEVELS.md).

## Reporting a safety issue

Do not post device identifiers, routes, VINs, raw logs, or exploit details in a public issue. Open a minimal issue saying that a private safety report is available, or contact the repository owner privately. Include a sanitized reproducer when possible.

## Upstream guidance

Follow the current upstream safety and contribution requirements before proposing integration. In particular, safety changes require full testing and clear evidence; custom forks should not imply official openpilot approval or branding.
