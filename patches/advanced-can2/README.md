# Isolated-CAN research export plan

No advanced longitudinal patch is published in this directory yet. The
current research head spans host code, internal Panda firmware, external White
Panda firmware, generated DBCs, historical analysis documents, replay tools,
and hardware-specific deployment material. Exporting that branch wholesale
would mix safety-critical source with private identifiers and non-portable
artifacts.

The private research manifest records exact host, internal-Panda, and external-
Panda source references. They are intentionally not linked here because the
original experimental histories contain private deployment notes. A future
public export will receive new, squashed source identifiers after review.

## Proposed allowlist

A sanitized branch should begin at the same upstream source base and copy only:

- the two Chrysler DBC source/generated files;
- Chrysler runtime modules named `jeep_*.py`, controller/state/CAN/interface,
  and their unit tests;
- the explicitly required control-loop, planner, and radar modules;
- Panda safety source, Python flag definitions, build definitions, and safety
  tests for each physically distinct Panda.

## Mandatory exclusions

Do not copy:

- raw or derived drive logs, video, GPS, CAN captures, or route identifiers;
- bench notes containing device, account, or USB identifiers;
- firmware binaries, bootstubs, logos, update locks, or launch scripts;
- deployment helpers containing serial selectors, IP addresses, SSH state, or
  local filesystem paths;
- prose or code comments tied to identifiable route numbers.

## Release gate

The future export should use three matched source manifests—host, internal
Panda, and external Panda—plus reproducible build hashes. It should pass a
repository-wide privacy scan, complete Panda safety tests, Chrysler unit tests,
static checks, disconnected-bench validation, and recorded-log replay before
any closed-course test. Vision/radar lead association, late-braking behavior,
adjacent-lane radar ambiguity, and the effect of CAN isolation on OEM AEB all
remain unresolved research questions.
