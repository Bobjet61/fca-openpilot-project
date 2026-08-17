# Compatibility

Compatibility is a claim about a complete system: vehicle fingerprint, model year, powertrain, harness, CAN topology, host software, internal Panda target, external bridge firmware, and feature configuration. Matching only the badge or CAN message IDs is insufficient.

## Current matrix

| Platform | Standard B6 SNG | Bump filter | Steering response patches | Isolated-CAN2 research |
| --- | --- | --- | --- | --- |
| Tested Jeep Grand Cherokee fingerprint on comma 3X | Historical A0 review; redesign required | Single-vehicle evidence | Single-vehicle evidence | Single-vehicle research |
| Second Grand Cherokee fingerprint named in code | Code-scoped, not independently validated | Not currently generalized | Port and test required | Port and test required |
| Other Jeep/Chrysler/Dodge/Ram vehicles | Unsupported until reviewed | Unsupported until reviewed | Unsupported until reviewed | Unsupported until reviewed |
| comma 4 | Rebase/build/validation required | Rebase/build/validation required | New internal-Panda target review required | Architecture port required |
| Older/other comma hardware | Source reference only | Source reference only | Hardware-specific review required | Hardware-specific review required |

## Why comma 4 is not a drop-in target

The standard-track patches were developed against a sunnypilot/openpilot 0.9.7.1-era tree. Official comma 4 support arrived later, so these patches must be ported to a current codebase. A binary built for comma 3X internal Panda hardware must never be treated as a comma 4 binary.

## Vehicle port checklist

Before marking a vehicle supported, document:

- exact openpilot fingerprint and firmware versions;
- model year, engine/powertrain, transmission, radar, EPS, and ACC module;
- harness and whether ACC-side CAN is physically isolated;
- bus numbers as observed by the host and every Panda;
- stock button, hold, resume, AEB, EPS, ABS, and fault behavior;
- command checksums, counters, cadence, ownership, and timeouts;
- host and Panda source commits plus reproducible build hashes;
- replay and bench results;
- closed-course results, including negative cases and driver interventions.

## Feature names

- **B6 Shadow SNG:** a historical guarded factory-ACC stop/hold/resume prototype, published as A0 redesign material. It is not openpilot longitudinal control.
- **Bump-transient filter:** a bounded lateral-feedback filter intended to reduce short road-disturbance reactions. It is not additional steering authority.
- **Steering response 4/5:** higher allowed torque slew within an unchanged maximum torque limit. It requires matching host and Panda safety changes.
- **Isolated-CAN2 OP-long:** experimental longitudinal ownership using a separate CAN bridge. It is the highest-risk track in this repository.
