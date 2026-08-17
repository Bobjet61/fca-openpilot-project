# Evidence Levels

Actuation maturity and evidence strength are recorded separately. A feature can be high-risk even when it has extensive replay evidence.

| Level | Evidence |
| --- | --- |
| E0 | Design or hypothesis only |
| E1 | Focused unit/safety tests |
| E2 | Bench or hardware-in-the-loop validation |
| E3 | Recorded-log replay with stated limitations |
| E4 | Closed-course or supervised single-vehicle road evidence |
| E5 | Independent reproduction on another vehicle/hardware setup |

## Claim examples

Good:

> A1/E3: the telemetry-only observer triggered once in the target event and 24 times over the full anonymous drive; no actuation path exists.

> A3/E4: guarded resume worked on one Jeep Grand Cherokee, with matching source and Panda safety tests. Independent reproduction is still required.

Avoid:

> Safe, solved, production-ready, works on FCA, or supports comma 4.

Replay is open-loop unless the entire planner, controller, mapper, CAN transport, actuator dynamics, and vehicle response are modeled. State that limitation prominently.
