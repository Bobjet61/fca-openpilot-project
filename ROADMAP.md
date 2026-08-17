# Roadmap

## Near term

- Rebase B6 Shadow stop/hold/resume onto a current supported upstream tree.
- Generalize and independently review the bump-transient filter.
- Build a clean standard-topology branch combining only validated components.
- Validate steering-response modes with matched host/Panda safety on current hardware.
- Add anonymized replay fixtures that contain synthetic or consent-cleared data only.
- Obtain independent reproduction on another Jeep Grand Cherokee.

## Vehicle expansion

- Document FCA message and topology differences by platform and model year.
- Recruit maintainers for Chrysler Pacifica, Dodge, Ram, and additional Jeep variants.
- Require a new compatibility record and safety review for each port.

## Hardware expansion

- Port the standard track to a current comma 4-supported upstream tree.
- Identify and validate the correct internal Panda target for each device generation.
- Keep hardware-specific firmware out of general-purpose install instructions.

## Isolated-CAN2 research

- Improve camera-lead distance-trend telemetry and review every trigger before actuation.
- Design a stateful healthy-lead threat response without adjacent-lane radar authority.
- Resolve late braking independently from lead-dropout continuity.
- Investigate factory acceleration/downshift strategy before requesting more torque.
- Eliminate throttle/brake hunting with closed-loop replay and actuator-state modeling.
- Harden cruise-button arbitration across host, internal Panda, and external bridge.
- Investigate lateral path discontinuities separately from bump filtering.

## Explicitly unresolved

- Radar-only emergency braking is not implemented.
- The advanced controller has not demonstrated reliable emergency stopping.
- Hill performance cannot be fixed safely by merely raising a torque number.
- Adjacent-lane radar association remains a fundamental ambiguity.
- comma 4 and non-Grand-Cherokee FCA compatibility are unvalidated.
- OEM AEB behavior under every isolated-CAN2 ownership state is not proven.
