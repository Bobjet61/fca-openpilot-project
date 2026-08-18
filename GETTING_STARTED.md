# Guided Codex setup

This page is the single starting point for someone who has an FCA, Chrysler, Jeep, Dodge, or Ram vehicle and wants Codex to help assess or develop an openpilot-compatible component.

It does **not** install vehicle-control software or promise compatibility. It installs a guided project workflow, asks what vehicle and equipment you have, and uses this repository's sanitized engineering record to develop a scoped plan.

## 1. Install Codex

Install the current ChatGPT desktop app, which includes Codex on Windows and macOS, and sign in:

- [Official ChatGPT desktop installation guidance](https://help.openai.com/en/articles/20001276/)

Linux users may use the Codex CLI. Follow current official OpenAI guidance rather than an old third-party installer.

## 2. Install Git

Git retrieves the project and keeps every source change reviewable:

- [Git downloads](https://git-scm.com/downloads)

That is the only universal external development tool. Docker, Podman, WSL, Python packages, compilers, and firmware utilities depend on the selected openpilot fork, operating system, comma hardware, and Panda target. The guided check identifies what is present; Codex then reads the target fork's own build instructions before recommending anything else.

## 3. Open Codex and paste this request

Start a Codex task and paste:

```text
Install the Codex skill from
https://github.com/Bobjet61/fca-openpilot-project/tree/main/codex-skills/fca-openpilot-port

Then use $fca-openpilot-port to help me describe my FCA vehicle, comma hardware,
wiring, current software, and the one behavior I want to work on. Start with
discovery and a plan. Do not install or flash vehicle software.
```

Codex's built-in skill installer downloads the public skill into the user's Codex skills directory. The skill becomes available on the next task if the app asks for a restart or refresh.

## 4. Answer in ordinary language

The guide asks, a section at a time, about:

- the vehicle, model year, powertrain, factory ACC, and lane-keeping equipment;
- the comma model, current fork, harness, Panda hardware, and CAN topology;
- what currently happens and what one outcome is wanted;
- what source, logs, device access, bench equipment, or closed-course testing is available;
- whether the immediate request is discovery, planning, source work, building, installation, or flashing.

`I don't know` is a valid answer. Codex should help discover technical details instead of guessing or expecting the vehicle owner to know CAN terminology.

## 5. What knowledge it can use

The installed skill directs Codex through this repository's:

- compatibility and safety boundaries;
- standard-harness and isolated-CAN2 architecture;
- B6 Shadow historical findings and known blockers;
- bounded bump-response filter research;
- matched host/Panda steering-response constraints;
- radar/vision association lessons and rejected unsafe approaches;
- testing, replay, privacy, and contribution workflow.

It does **not** expose private conversations, raw drives, GPS, video, device identifiers, network information, or unpublished source. New findings belong in this sanitized repository before other users should rely on them.

## 6. What happens next

Codex produces an `FCA Port Intake` and a proposed path. It should select one topology and one component, identify unknowns, inspect the target fork, and state the minimum tests and rollback plan.

The normal progression is source review, focused tests, replay, bench validation with actuation disabled, independent review, and only then controlled closed-course testing. Each write, device installation, or Panda flash requires separate explicit approval.

## Share this page

Use this link:

`https://github.com/Bobjet61/fca-openpilot-project/blob/main/GETTING_STARTED.md`

A low-key description for Discord:

> Here is an FCA openpilot project I've been working on. This page can set up a guided Codex intake, ask what vehicle and comma hardware you have, and use the project's documented findings to help assess a careful component port. It is a research and planning workflow, not a ready-to-install build, but perhaps some of the work can help you.
