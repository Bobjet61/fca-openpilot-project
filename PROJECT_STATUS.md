# Project Status

This page distinguishes observed behavior from promising research and unresolved problems. An observation on one vehicle does not make the corresponding historical source patch release-ready.

## Standard-harness track

| Component | Status | Evidence | Important limitation |
| --- | --- | --- | --- |
| Guarded factory-ACC stop/hold/resume | Historical prototype; redesign required | Focused source/safety tests and single-vehicle driving | Published diff has known state-reset and dependency blockers |
| Immediate factory-ACC resume attempt | Historical prototype; safety redesign required | Single-vehicle traffic observations | Published Panda exception needs a dedicated feature gate and pedal constraints |
| Bump-transient steering-feedback filter | Provisional | Unit tests and single-vehicle observations | Separate from B6 Shadow; one fingerprint; does not fix path errors |
| Steering response 4/5 | Provisional | Matched host/Panda tests and single-vehicle observations | Faster slew only; maximum torque remains unchanged |

## Isolated-CAN2 track

| Component | Status | Evidence | Important limitation |
| --- | --- | --- | --- |
| Stock-command pass-through | Demonstrated on one setup | Bus/ownership telemetry and road observations | External bridge and harness are custom |
| Experimental longitudinal ownership | Research prototype | Unit tests, replay, and supervised drives | Late braking and control quality remain unresolved |
| Radar continuity after strong fusion | Archive-tested candidate | Focused tests and recorded-data replay | Not radar-only braking; cannot solve healthy but wrong vision lead |
| Camera distance-trend detector | Shadow only | Unit tests and telemetry replay | No actuation authority; many triggers still require review |
| OEM button arbitration | Provisional | Exact incident regression and reproducible firmware build | Needs broader independent platform validation |

## Confirmed negative findings

- Raw FCA radar lacks sufficient lateral identity for safe radar-only braking authority.
- Taking the nearest or most severe radar target can react to adjacent-lane or roadside objects.
- Raising a requested engine-torque ceiling does not necessarily overcome the ECU’s available-torque or gear strategy.
- A bump filter cannot correct a perception/model path discontinuity.
- A replay cannot prove a collision would or would not occur after a driver intervenes.

## Release posture

- There is no general installer.
- No firmware binary is published for arbitrary flashing.
- The public patches are review/porting references; the B6 pair is explicitly blocked from installation.
- comma 4 and non-Grand-Cherokee FCA platforms are contributor targets only.
- The advanced isolated-CAN2 source set will remain unpublished until its sanitized export receives independent review.
