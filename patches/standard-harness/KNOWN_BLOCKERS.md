# B6 Historical Prototype: Release Blockers

The B6 source pair is published to accelerate review and redesign, not to invite installation. A clean `git apply` is only evidence that the archival diff can be reconstructed.

## Host state reset

`bh_hold_decel` is updated with `min()` while a stop is active. The historical implementation does not reset it on every activation/deactivation path, so a more-negative value can carry into a later stop. A replacement must define and test resets for activation, deactivation, pedals, cancel, gear, faults, disengagement, process restart, and a new standstill episode.

## RESUME authorization

The historical Panda exception permits RESUME at standstill while ACC main is available. It lacks a dedicated feature/vehicle safety parameter and does not include gas/brake in that particular exception. A replacement must be opt-in, scoped to reviewed fingerprints/topologies, pedal-aware, counter/checksum constrained, time bounded, and covered by positive and negative safety tests.

## Bundled MADS behavior

The host diff includes always-on-lateral/MADS compatibility and a Chrysler controls-mismatch exception. Those changes are not intrinsic to factory-ACC stop/hold/resume. They must be split out or justified and reviewed as their own safety behavior.

## Required before actuation

- split unrelated behavior into independent patches;
- implement explicit state resets and a dedicated feature gate;
- add boundary, stale-state, pedal, fault, gear, re-engagement, and non-target tests;
- run the full upstream host and Panda Chrysler safety suites;
- perform disconnected bench/HIL validation;
- obtain independent safety review;
- only then consider a controlled-course test.

Until all of those gates pass, classify this pair as **A0 review material** despite its historical road observations.
