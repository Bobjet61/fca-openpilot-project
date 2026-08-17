# Privacy and Data Handling

Vehicle research data is unusually sensitive. Raw openpilot logs can include GPS, exact time, VIN/firmware data, device and route identifiers, fingerprints, driver inputs, and vehicle behavior. Camera data can expose faces, plates, homes, workplaces, and habitual routes.

## Never commit

- rlogs, qlogs, CAN captures, HEVC/video, camera frames, or contact sheets;
- route, dongle, VIN, Panda, or hardware serial identifiers;
- IP addresses, Wi-Fi details, SSH keys, known-hosts files, or account tokens;
- deployment scripts pinned to a person’s device;
- local filesystem paths or usernames;
- device backups, firmware pulled from a vehicle, or calibration files;
- verbatim private conversations or screenshots.

## Preferred public evidence

- synthetic fixtures;
- aggregate counts and distributions;
- rounded relative time from an anonymous event origin;
- neutral labels such as `Drive A / Event 3`;
- plots with location, absolute time, identifiers, and video content removed;
- small byte-level examples only when they cannot identify a real route or device.

## Review before publication

Scan both the working tree and Git history. Deleting a secret or identifier in a later commit does not remove it from earlier commits. When in doubt, create a fresh repository from an explicit allowlist rather than copying an existing research tree.
