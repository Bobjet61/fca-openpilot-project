# Lateral research patches

## Bounded bump-feedback filter

`0001-bounded-bump-feedback-filter.patch` suppresses a short steering-angle
feedback transient only after a sufficiently large vertical acceleration
impulse and only above 25 m/s. It passes through exactly at lower speed, while
the driver is steering, while controls are inactive, or when sensor input is
invalid. Its lateral-acceleration correction is capped at 0.35 m/s².

This is a squashed, source-only export from the B6 research lineage. It was
also verified to apply cleanly after the public B6 host patch. The original
advanced-branch ancestry is intentionally not linked because it contains
private research notes unrelated to this component.

The integration currently activates only for `JEEP_GRAND_CHEROKEE`, not
`JEEP_GRAND_CHEROKEE_2019`. That fingerprint restriction is preserved so this
export does not claim validation that never occurred.

## Rate-4 porting candidate

Apply `0002-rate4-host-porting-candidate.patch` after the B6 host patch and
`0003-rate4-panda-porting-candidate.patch` after the B6 Panda patch. The two
patches must remain matched.

This candidate isolates the essential rate-4 behavior from the later
isolated-CAN research branch:

- Jeep host command slew changes from 3 to 4 per update.
- Panda permits the same rate only when a dedicated safety-parameter bit is
  selected.
- Maximum steering torque stays 261.
- Real-time delta stays 112 per 250 ms.
- Measured torque-error tolerance stays 80.
- The default and non-Jeep Chrysler envelopes remain unchanged.

The extracted pair passes patch, syntax, and source-level validation, but this
exact combination has not been road-tested. Treat it as a focused review and
porting candidate, not a release.
