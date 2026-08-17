# Component Map

Every patch is a porting aid, not an installer. Read its header and inspect the complete diff before use.

## Standard harness

### B6 Shadow stop/hold/resume

- **Purpose:** extend factory ACC at standstill with guarded hold/resume behavior.
- **Topology:** normal factory ACC wiring; no isolated CAN2 required.
- **Historical actuation:** A3; the published export is A0 review material only.
- **Vehicle scope:** Grand Cherokee fingerprints named by the original patch; road evidence from one vehicle.
- **Required pair:** host patch plus matching Panda-safety patch/tests.
- **Release blockers:** persistent hold state, over-broad RESUME authorization, and bundled MADS/controls-mismatch behavior.
- **Known limitation:** this is an older 0.9.7.1-era code lineage and requires a safety redesign and careful rebase.

Read [the full blocker list](../patches/standard-harness/KNOWN_BLOCKERS.md). Do not install the exported pair as-is.

### Bump-transient filter

- **Purpose:** attenuate a bounded lateral feedback transient associated with road disturbances.
- **Topology:** independent of isolated CAN2.
- **Actuation:** A2.
- **Vehicle scope:** original implementation was hard-coded for one Grand Cherokee fingerprint.
- **Known limitation:** it does not correct perception/path errors and must not conceal steering saturation.

### Steering response 4/5

- **Purpose:** allow faster torque slew while retaining the existing maximum torque envelope.
- **Topology:** source concept can be ported to the standard track.
- **Actuation:** A2.
- **Required pair:** matching host flag/configuration and Panda-safety implementation.
- **Known limitation:** these patches are not a substitute for a clean current-hardware release; response 5 was developed in the advanced lineage.

## Isolated CAN2

### Advanced host/internal-Panda/external-bridge set

- **Purpose:** experimental longitudinal ownership and guarded radar/vision research.
- **Topology:** ACC-side CAN physically isolated through an external Panda bridge.
- **Actuation:** A4.
- **Required set:** host, internal Panda, and external bridge source commits from one manifest.
- **Known limitation:** research only; not offered as a public vehicle installer.

See [the advanced reference manifest](../manifests/ADVANCED_CAN2_REFERENCE.md).
