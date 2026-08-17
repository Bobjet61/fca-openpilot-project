# FCA research source patches

These are reviewable source diffs, not installers or prebuilt firmware. They
exclude drive logs, route identifiers, device identifiers, deployment scripts,
local paths, firmware binaries, and the original development conversation.

The patches preserve two distinct repositories:

- `standard-harness/0001` is applied to the openpilot/sunnypilot host tree.
- `standard-harness/0002` is applied to the Panda source tree used to build the
  matching safety firmware.
- `lateral/0001` is a host-side bump-feedback filter.
- `lateral/0002` and `lateral/0003` are a matched, opt-in rate-4 porting
  candidate for host and Panda respectively.

Apply and review the standard-harness pair before considering either lateral
experiment. Never combine a host safety parameter with unmatched Panda
firmware.

## Maturity

| Component | Topology | Status |
| --- | --- | --- |
| B6 stop/hold/resume | Standard FCA harness; no isolated CAN 2 | Historical A0 review material; redesign required; do not install |
| Bounded bump-feedback filter | Host-side lateral feedback only | Unit tested; originally developed later in the research lineage |
| Rate-4 steering response | Standard-harness porting candidate | Applies cleanly and preserves the 261 maximum; the combined port has not been road-validated |
| Isolated-CAN longitudinal | Modified CAN 2 topology | Not exported here; see `advanced-can2/README.md` |

The rate-4 change increases the allowed per-update torque slew from 3 to 4. It
does **not** raise maximum steering torque, the real-time delta, or the driver
torque-error bound.

## Required review

Before any future vehicle use, a contributor must first resolve the documented
B6 blockers. They should then rebase the changes onto their exact
openpilot fork, rebuild Panda from source, run the complete Panda safety suite,
run the vehicle-interface tests, inspect every changed TX allowlist and safety
parameter, and begin with bench or closed-course validation. Compatibility has
not been established for comma 4, other comma hardware, other Jeep
fingerprints, Chrysler minivans, Dodge vehicles, or Ram trucks.

## Integrity

Hashes are recorded in `SHA256SUMS`. Regenerate them after any intentional
edit; otherwise a mismatch means the reviewed patch changed.
