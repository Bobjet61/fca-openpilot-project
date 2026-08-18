---
name: fca-openpilot-port
description: Guide discovery, planning, implementation, and validation for an FCA, Chrysler, Jeep, Dodge, or Ram openpilot-compatible component port. Use when someone wants to assess a vehicle, fork, comma device, harness, factory ACC or LKAS behavior, B6 Shadow stop-and-go research, bump-response filtering, steering-response changes, or isolated-CAN2 longitudinal research. Also use for intake when the person knows the vehicle behavior but not the code or CAN terminology.
---

# FCA openpilot Port

Use the FCA openpilot Project as a contributor knowledge base. Convert plain-language vehicle observations into a precise, safely scoped engineering plan. Never imply that a source patch is a supported installation.

## Establish the knowledge base

1. Locate the `fca-openpilot-project` repository in the workspace.
2. If it is absent, offer to clone `https://github.com/Bobjet61/fca-openpilot-project` into a new folder. Treat cloning as source retrieval, not authorization to install or flash vehicle software.
3. Read the repository's `AGENTS.md` completely and obey its routing instructions.
4. Read `SAFETY.md`, `COMPATIBILITY.md`, `PROJECT_STATUS.md`, and `docs/COMPONENT_MAP.md` before proposing a component.
5. Treat the public repository—not private chats, memories, or unpublished logs—as the canonical project record.

If the target openpilot or sunnypilot fork has its own `AGENTS.md`, read that too. The stricter safety boundary wins.

## Run intake

Read [references/intake.md](references/intake.md). Ask the questions conversationally, one short section at a time. Explain unfamiliar terms and accept `unknown` without criticism. Do not make the user provide a fingerprint, bus layout, or firmware detail from memory; help discover it read-only when a device or repository is available.

Summarize the answers as an `FCA Port Intake` before changing code. Mark every inferred field as an inference.

## Classify before changing anything

Choose exactly one topology:

- **Standard harness:** Factory ACC remains connected normally. Start here unless CAN2 isolation is positively established.
- **Isolated CAN2:** An external Panda or equivalent bridge owns an isolated ACC-side bus. Treat this as advanced unfinished research.
- **Unknown:** Perform read-only discovery. Do not choose a patch or build firmware.

Then choose exactly one component objective. Do not bundle stop-and-go, steering response, bump filtering, longitudinal control, and Panda safety into one first change.

## Inspect the environment

Run `scripts/check_environment.py` from this skill. If a target fork is available, pass `--target PATH`. Use its report to identify missing baseline tools and repository state.

Do not install packages, change system configuration, switch branches, download firmware, SSH to a device, or flash a Panda without explicit authorization. Dependencies differ by fork, branch, operating system, comma hardware, and Panda target; inspect the target repository's own build documentation before naming an exact toolchain.

## Produce the plan

Give the user a compact plan containing:

1. Confirmed vehicle and hardware facts.
2. Unknowns that affect safety or compatibility.
3. Selected topology and component.
4. Closest project evidence and its limitations.
5. Host, internal-Panda, and external-Panda boundaries affected.
6. Minimum proposed source change.
7. Tests and replay evidence required.
8. Rollback path.
9. Explicitly excluded work.

For standard-harness B6 research, state that the published B6 material is historical A0 source with known blockers and is not installable as published. For isolated-CAN2 work, state that public documentation is incomplete and never reconstruct private implementation details from recollection.

## Implement only within authorization

When asked to build or change code:

- Start from the user's named fork, branch, and commit.
- Preserve unrelated changes.
- Keep host and Panda safety changes matched.
- Prefer the smallest reversible component port.
- Add focused regression tests before any firmware build.
- Never weaken checksum, counter, torque, rate, pedal, fault, or ownership checks merely to make a feature work.
- Keep radar-only observations diagnostic unless a reviewed design establishes target identity. Raw FCA radar can include adjacent-lane traffic.
- Keep telemetry-only observers out of actuation paths.

## Validate in stages

Use the repository acceptance ladder:

1. Static review and focused tests.
2. Upstream tests relevant to the changed subsystem.
3. Replay or simulation with positive and negative controls.
4. Bench testing with actuation disabled.
5. Closed-course testing only after independent review.

Do not describe archive replay as closed-loop proof. Do not describe a build as safe, supported, collision-avoiding, or ready for public roads.

## Protect privacy

Never publish raw routes, GPS, video, VINs, plates, dongle IDs, Panda serials, IP addresses, SSH material, local user paths, or private conversation transcripts. Use the repository's sanitized drive-report format for evidence.

## Finish with a handoff

Report the exact repository, branch, commit, changed files, test results, unresolved hazards, and the next permitted validation step. If a required vehicle or topology fact remains unknown, stop at a discovery plan rather than guessing.
