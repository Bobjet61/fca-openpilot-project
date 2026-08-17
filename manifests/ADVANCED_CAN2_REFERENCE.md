# Advanced Isolated-CAN2 Reference

This manifest records the reviewed source lineage for developers. It is not an installation recipe and intentionally omits device identifiers, routes, local paths, and firmware downloads.

## Matched source set

The reviewed candidate consisted of three independently versioned boundaries:

| Boundary | Purpose | Public status |
| --- | --- | --- |
| Host | Chrysler control, planner, telemetry, and ownership integration | Sanitized source export pending independent review |
| Internal Panda | Chrysler safety and bounded OEM button-release handling | Sanitized source export pending independent review |
| External bridge | CAN2 isolation, ownership arbitration, and forwarding | Sanitized source export pending independent review |

The original research references came from separate Git histories and included private deployment notes. They are intentionally not linked here. Future public exports must be source-only, squashed, privacy-scanned, and identified by a new manifest digest.

## Reproducible artifact record

The reviewed build used source archives from exact internal references, an offline pinned container, two isolated builds, byte comparison, focused Chrysler/Panda tests, and hardware-size gates. Firmware binaries are intentionally not distributed here because they are hardware-specific and unsafe as general installers.

## Current behavior boundaries

- Vision is primary for lead interpretation.
- Radar cannot cold-acquire authority by itself.
- The bounded radar continuity guard only extends a previously strong association and fails closed on stale, ambiguous, discontinuous, or ineligible input.
- The camera distance-trend detector is telemetry-only.
- The old stateless fused brake floor is not part of the current actuation path.
- The advanced track does not solve every late-braking event.

## Known unresolved risks

- late or insufficient braking with a healthy but incorrect camera lead;
- adjacent-lane/static radar ambiguity;
- experimental-mode speed shortfall;
- hill acceleration and factory gear/downshift strategy;
- throttle/brake hunting;
- lateral path discontinuities;
- incomplete multi-vehicle and multi-hardware validation.
