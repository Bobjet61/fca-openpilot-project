# FCA openpilot Project

An independent, community-oriented research project for improving FCA/Chrysler/Jeep driver-assistance support on openpilot-compatible hardware.

The project grew from instrumented work on a Jeep Grand Cherokee and is organized here so experienced developers can review, reproduce, challenge, and extend it. Field observations have been rewritten as engineering findings; no private conversations, route logs, camera footage, device identifiers, or personal network details are included.

> [!WARNING]
> This is experimental vehicle-control software, not a finished product. It can brake too late, brake unexpectedly, steer incorrectly, fault factory systems, or fail to actuate. Do not install it on a road vehicle unless you understand the complete host, Panda-safety, harness, and vehicle implications. Use simulation, replay, bench testing, and a closed course before supervised road testing.

## Project tracks

| Track | Vehicle topology | Goal | Current maturity |
| --- | --- | --- | --- |
| Standard harness | Factory ACC remains connected normally | Guarded stop/hold/resume, bounded bump-transient filtering, and steering-response research | Component patches; single-vehicle evidence |
| Isolated CAN2 | ACC-side CAN is isolated through an external Panda bridge | Experimental longitudinal control, bounded radar/vision continuity research, and CAN ownership arbitration | Advanced research; not a public installer |

Most contributors should start with the **standard-harness track**. It does not require isolating CAN2 and keeps factory ACC responsible for ordinary longitudinal control.

## What is available

- A sanitized **historical** B6 Shadow stop/hold/resume host patch for code review.
- Its matching historical Chrysler Panda-safety source and tests.
- A bounded bump-transient filter as an independent porting patch.
- Optional steering-response source patches. These increase torque slew rate within the existing maximum torque envelope; they do **not** increase maximum steering torque.
- Architecture, compatibility, safety, evidence, and contribution guides.
- A manifest for the advanced isolated-CAN2 research lineage without private device or route data.

See [the component map](docs/COMPONENT_MAP.md) before applying anything.

> [!CAUTION]
> The B6 host/Panda pair is preserved to help developers understand and improve the prototype. It has known release-blocking state, feature-gating, and dependency issues documented in [patches/standard-harness/KNOWN_BLOCKERS.md](patches/standard-harness/KNOWN_BLOCKERS.md). Do not flash or road-test it as published.

## Proven scope

The road evidence so far comes from one Jeep Grand Cherokee using a comma 3X. Some code paths also name a second Grand Cherokee fingerprint, but that is not equivalent to independent vehicle validation.

- **comma 3X:** development hardware used for the documented vehicle.
- **comma 4:** a desired port, not currently validated. The project lineage predates official comma 4 support and must be rebased and rebuilt for current hardware/software.
- **Other comma devices:** source reference only until a maintainer validates the matching host build, internal Panda target, harness, and vehicle.
- **Other FCA vehicles:** not yet validated. Treat every model year, powertrain, radar, EPS, and ACC variant as a new safety port.

Read [COMPATIBILITY.md](COMPATIBILITY.md) for the full matrix.

## Engineering method

Reports are organized as:

1. Observation
2. Hypothesis
3. Reproducible test
4. Evidence
5. Result
6. Remaining question

This preserves the useful ideas without publishing conversational transcripts. Project direction and vehicle testing were led by **Bobjet61**. Development and route analysis have been AI-assisted; safety-critical changes require independent human review.

## Start here

1. For a guided Codex setup and vehicle intake, begin with [GETTING_STARTED.md](GETTING_STARTED.md).
2. For the detailed Codex project rules, read [AGENTS.md](AGENTS.md).
3. Read [SAFETY.md](SAFETY.md).
4. Identify your hardware, vehicle fingerprint, harness, and CAN topology in [COMPATIBILITY.md](COMPATIBILITY.md).
5. Select only one component from [docs/COMPONENT_MAP.md](docs/COMPONENT_MAP.md).
6. Review the patch and its safety counterpart line by line.
7. Run upstream and focused tests.
8. Bench-test with actuation disabled.
9. Replay recorded data locally; publish only anonymized aggregate results.
10. Move to closed-course testing with a safety driver only after the earlier gates pass.

## Upstream and naming

This is an unofficial research project and is not endorsed by comma.ai, openpilot, sunnypilot, Stellantis, FCA, Chrysler, Jeep, Dodge, or Ram. Product names are used only to describe compatibility. Preserve all upstream licenses and attribution when porting a patch.

## Contributing

Developers, reverse engineers, safety reviewers, data analysts, and careful vehicle testers are welcome. A useful contribution can be code, a negative result, a decoded signal, a reproducible replay, a safety test, or a carefully anonymized observation.

See [CONTRIBUTING.md](CONTRIBUTING.md) and [the drive-report template](templates/DRIVE_REPORT.md).

A ready-to-edit contributor invitation is in [SHARE.md](SHARE.md).
