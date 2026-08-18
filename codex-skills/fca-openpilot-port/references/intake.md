# FCA Port Intake

Ask these sections conversationally. Explain terms in plain language and accept `unknown`. Do not present the entire form at once unless the user requests it.

## 1. Vehicle

- Make, model, model year, and trim
- Engine or powertrain and transmission, if known
- Country or market
- Factory adaptive cruise control (ACC) present?
- Factory lane-keeping or lane-centering present?
- Does factory ACC already stop, hold, and resume?
- Any dashboard warnings or existing vehicle faults?

## 2. comma hardware and software

- comma device model: 3X, 4, another model, or unknown
- Current openpilot-compatible project or fork
- Repository URL, branch, and commit, if known
- Harness type
- Internal Panda hardware target, if known
- External Panda or other CAN bridge present?
- Is ACC-side CAN2 physically isolated, standard, or unknown?

Explain that “CAN2 isolated” means a factory module's CAN connection has been separated and routed through another controller. Do not infer it merely because a Panda is present.

## 3. Requested behavior

Ask what one outcome matters most:

- Factory-ACC stop, hold, or resume behavior
- Bump-response steering filtering
- Steering response within existing safety limits
- Full openpilot longitudinal research
- Fault diagnosis
- Vehicle support or fingerprint port
- Replay or test tooling

Capture what currently works, what fails, and what the driver expects instead. Preserve their words as a concise observation; do not embellish it into a diagnosis.

## 4. Evidence available

- Target source repository available locally?
- Device reachable read-only by USB, ADB, or SSH?
- Sanitized logs or replay extracts available?
- Bench harness available?
- Closed-course access and independent safety reviewer available?

Device access is not permission to write, install, reboot, flash, or change vehicle settings.

## 5. Authority boundary

Confirm the immediate task:

- Discovery and explanation only
- Plan only
- Source changes and local tests
- Build an artifact
- Install to a comma device
- Flash a Panda

Treat each later step as separate authorization. Never assume “make it work” authorizes a firmware flash or road test.

## Intake summary format

```text
FCA Port Intake
Vehicle:
Factory systems:
comma hardware:
Software fork / branch / commit:
Harness and CAN topology:
Requested component:
Current observation:
Available evidence:
Authorized work:
Unknowns:
Inferences:
```
