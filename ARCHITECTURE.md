# Architecture

The project deliberately separates the standard factory topology from the advanced isolated-CAN2 topology. Mixing assumptions between them is a recurring source of faults.

## Standard-harness track

```mermaid
flowchart LR
  Driver["Driver and cruise buttons"] --> Vehicle["Factory ACC / EPS / powertrain"]
  Comma["openpilot-compatible host"] --> Internal["Internal Panda safety"]
  Internal --> Vehicle
  Vehicle --> Internal --> Comma
  HostSNG["Guarded stop/hold/resume extension"] --> Internal
  Lateral["Lateral control + optional bump filter"] --> Internal
```

Factory ACC continues to own normal acceleration and braking. The host extension watches tightly scoped standstill conditions and may emit bounded resume behavior. This track is the appropriate starting point for vehicles without isolated CAN2.

## Isolated-CAN2 track

```mermaid
flowchart LR
  Host["Host controller"] --> IP["Internal Panda safety"]
  IP --> WP["External White Panda bridge"]
  Buttons["Physical buttons"] --> WP
  Radar["FCA radar / ACC-side CAN"] <--> WP
  EPS["EPS / vehicle-side CAN"] <--> WP
  WP --> Telemetry["Ownership, failure, and forwarding telemetry"]
```

The external bridge arbitrates stock versus experimental ownership, forwards selected traffic between isolated sides, and substitutes longitudinal commands only when its ownership and safety conditions are satisfied. Host, internal Panda, and external bridge are separate firmware/software boundaries and must be versioned as a matched set.

## Radar and vision

Radar and vision are complementary only after association. FCA radar can report adjacent-lane or roadside targets without a lateral coordinate suitable for direct control. Therefore:

- vision remains the primary lane/object interpretation;
- raw radar alone must not initiate braking or acceleration;
- the current bounded continuity guard may retain a previously strong vision/radar association through a short degradation;
- ambiguous, stale, discontinuous, or missing tracks remove supplemental authority;
- camera distance-trend research remains telemetry-only until every trigger is reviewed.

Two sensors can improve robustness, but naïvely taking the nearest or most severe reading can cause false braking for traffic in another lane.

## Steering

The lateral work contains two independent ideas:

1. A bounded bump-transient filter that reduces a narrow class of road-disturbance feedback.
2. Optional steering-response safety modes that permit a faster torque slew while retaining the existing maximum torque and real-time limits.

Neither should be described as increasing maximum steering authority. Model/path discontinuities remain a separate problem; a filter must not conceal them or create a new steering command.
