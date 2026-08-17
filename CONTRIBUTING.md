# Contributing

Contributions are welcome from developers, reverse engineers, safety reviewers, data analysts, and vehicle testers. The most valuable contribution is a reproducible result, including a result that disproves a proposed fix.

## Before opening a pull request

1. Identify the exact component and actuation level.
2. State the vehicle and hardware scope without publishing unique identifiers.
3. Explain the failure mode and why the chosen layer is responsible.
4. Add focused unit/safety tests before changing authority.
5. Run the relevant upstream test suite.
6. Include replay or bench evidence and limitations.
7. Confirm disabled and non-target vehicles remain unchanged.
8. Update compatibility, safety, and rollback documentation.

## Required change format

Use this structure in an issue or pull request:

- **Observation:** what happened, without speculation.
- **Hypothesis:** the proposed causal mechanism.
- **Change:** the smallest scoped intervention.
- **Fail-closed behavior:** how authority is removed on uncertainty.
- **Tests:** positive, negative, boundary, stale-input, reset, and non-target cases.
- **Evidence:** replay/bench/closed-course results.
- **Limitations:** what the evidence cannot prove.
- **Rollback:** exact source/firmware state to restore.

## Code expectations

- Keep vehicle-specific behavior narrowly scoped.
- Prefer small state machines with explicit time and freshness bounds.
- Never use a UI toggle as the only safety boundary.
- Do not relax checksum, counter, torque, rate, or timeout checks broadly.
- Avoid hidden global tuning changes.
- Log why a guard activates and why it resets.
- Preserve stock behavior when a feature is disabled.
- Keep host, internal Panda, and external bridge commits independently identifiable.

## Data and privacy

Do not attach raw routes, logs, video, GPS, VIN, device IDs, Panda serials, IP addresses, SSH material, or local filesystem paths. Follow [PRIVACY.md](PRIVACY.md) and [docs/LOG_SHARING.md](docs/LOG_SHARING.md).

## Testing vehicles

Public-road experimentation is not an acceptance test. Start with static analysis, unit tests, safety tests, replay, and a bench. Use a closed course and a dedicated safety driver for the first actuation tests. Record every intervention and fault, not only successful behavior.

## Attribution

Preserve upstream notices and component licenses. If a patch is substantially rewritten during a port, retain its provenance in the commit message without copying private route or device details.
