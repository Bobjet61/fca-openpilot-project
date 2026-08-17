#!/usr/bin/env python3
"""Fail a public-tree check on likely vehicle data, secrets, or personal identifiers."""

from __future__ import annotations

import pathlib
import re
import subprocess
import sys


ROOT = pathlib.Path(__file__).resolve().parents[1]

FORBIDDEN_SUFFIXES = {
  ".bin", ".hevc", ".img", ".mp4", ".pcap", ".pcapng", ".qlog", ".rlog", ".tar", ".ts", ".zip",
}

# Keep fragments split so this scanner does not flag its own source text.
PATTERNS = {
  "Windows user path": re.compile(r"[A-Za-z]:" + re.escape("\\Users\\"), re.IGNORECASE),
  "Unix user path": re.compile(r"/(?:home|Users)/[^/\s]+/"),
  "private IPv4 address": re.compile(r"\b(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})\b"),
  "openpilot route identifier": re.compile(r"\b\d{8}" + re.escape("--") + r"[0-9a-f]{10}\b", re.IGNORECASE),
  "likely dongle identifier": re.compile(r"(?<![0-9a-f])[0-9a-f]{16}(?![0-9a-f])", re.IGNORECASE),
  "likely long hardware serial": re.compile(r"(?<![0-9a-f])[0-9a-f]{24}(?![0-9a-f])", re.IGNORECASE),
  "private key marker": re.compile(r"BEGIN (?:OPENSSH|RSA|EC|DSA) PRIVATE KEY"),
}

SKIP_CONTENT_SCAN = {pathlib.Path("scripts/privacy_scan.py")}


def tracked_files() -> list[pathlib.Path]:
  result = subprocess.run(
    ["git", "ls-files", "-z"], cwd=ROOT, check=True, capture_output=True,
  )
  return [pathlib.Path(p.decode()) for p in result.stdout.split(b"\0") if p]


def main() -> int:
  failures: list[str] = []
  for relative in tracked_files():
    path = ROOT / relative
    name_lower = path.name.lower()
    if path.suffix.lower() in FORBIDDEN_SUFFIXES or name_lower.endswith(".bin.signed"):
      failures.append(f"forbidden artifact: {relative}")
      continue

    data = path.read_bytes()
    if b"\0" in data:
      failures.append(f"binary file: {relative}")
      continue
    if relative in SKIP_CONTENT_SCAN:
      continue

    text = data.decode("utf-8", errors="replace")
    for label, pattern in PATTERNS.items():
      if match := pattern.search(text):
        line = text.count("\n", 0, match.start()) + 1
        failures.append(f"{label}: {relative}:{line}")

  if failures:
    print("Privacy scan failed:")
    for failure in failures:
      print(f"  - {failure}")
    return 1

  print("Privacy scan passed.")
  return 0


if __name__ == "__main__":
  raise SystemExit(main())
