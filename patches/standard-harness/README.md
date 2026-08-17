# Standard-harness stop/hold/resume

> **Historical prototype — do not install or flash as-is.** Read
> [KNOWN_BLOCKERS.md](KNOWN_BLOCKERS.md) before reviewing the diff.

This pair explored extending factory ACC at standstill without isolating CAN 2. The host
captures the stock `DAS_3` state, maintains a tightly bounded standstill hold
after the OEM timeout, and emits RESUME only while stopped. The Panda patch
adds a corresponding transmit allowlist, payload masks, counter/checksum
checks, standstill constraints, and focused safety tests. The published
historical RESUME exception does not yet have release-quality feature/pedal
gating; this is a documented blocker, not an accepted design.

## Exact provenance

- Host base: `5ba3d8ea92603fff5edddaf25ee3e679f791f277`
- Host reference head: `34c764b75abb6f7574065a1dccc4310cd6611192`
- Panda base: `b1eaf465019be0b76d208a820face2a62a711a8f`
- Panda reference head: `a314899687917f7ab66ebe8b06ff0c19fed83d0e`

The host patch intentionally omits embedded Panda binaries and the private-log
analyzer. The Panda patch contains only safety source and tests.

## Review workflow

Use `git apply --check` only to reconstruct the historical source for review.
Do not interpret a clean textual apply as permission to build or flash.

From the matching host repository:

```sh
git apply --check patches/standard-harness/0001-b6-host-stop-hold-resume.patch
git apply patches/standard-harness/0001-b6-host-stop-hold-resume.patch
```

From the matching Panda source repository:

```sh
git apply --check patches/standard-harness/0002-panda-guarded-stop-hold-resume.patch
git apply patches/standard-harness/0002-panda-guarded-stop-hold-resume.patch
```

These paths are illustrative; use paths appropriate to your checkout. The
result must be redesigned and independently reviewed before any actuation test.

## Known limits

- The allowlist shares the upstream Chrysler/Pacifica safety platform, but the
  host activation allowlist names only the two Grand Cherokee fingerprints.
- Testing represents one Grand Cherokee configuration, not every vehicle that
  shares the DBC.
- The source is tied to the sunnypilot 0.9.7.1-era tree and requires a careful
  port to newer openpilot releases.
- This is factory-ACC standstill extension, not openpilot longitudinal control.
- The host diff also contains MADS compatibility and controls-mismatch handling
  inherited from its experimental lineage; those changes are not part of the
  stop/hold/resume concept and must be separated or independently justified.
