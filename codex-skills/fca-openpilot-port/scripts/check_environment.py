#!/usr/bin/env python3
"""Read-only baseline environment check for an FCA openpilot port workspace."""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import platform
import shutil
import subprocess
from typing import Any


def tool(name: str) -> dict[str, Any]:
  path = shutil.which(name)
  return {"available": path is not None, "path": path}


def git(args: list[str], target: pathlib.Path) -> str | None:
  try:
    result = subprocess.run(
      ["git", "-C", str(target), *args], check=True, capture_output=True,
      text=True, timeout=10,
    )
    return result.stdout.strip()
  except (FileNotFoundError, subprocess.SubprocessError):
    return None


def inspect_target(target: pathlib.Path) -> dict[str, Any]:
  resolved = target.resolve()
  is_repo = git(["rev-parse", "--is-inside-work-tree"], resolved) == "true"
  report: dict[str, Any] = {
    "path": str(resolved),
    "exists": resolved.exists(),
    "is_git_repository": is_repo,
    "agents_md": (resolved / "AGENTS.md").is_file(),
  }
  if is_repo:
    status = git(["status", "--porcelain"], resolved)
    report.update({
      "branch": git(["branch", "--show-current"], resolved),
      "commit": git(["rev-parse", "HEAD"], resolved),
      "dirty": bool(status),
    })
  return report


def build_report(target: pathlib.Path | None) -> dict[str, Any]:
  report: dict[str, Any] = {
    "platform": {
      "system": platform.system(),
      "release": platform.release(),
      "machine": platform.machine(),
      "python": platform.python_version(),
      "wsl": "microsoft" in platform.release().lower() or bool(os.environ.get("WSL_DISTRO_NAME")),
    },
    "baseline_tools": {name: tool(name) for name in ("git", "ssh", "docker", "podman")},
    "notes": [
      "Git is required to retrieve and inspect source repositories.",
      "SSH is needed only for authorized device access.",
      "Docker, Podman, WSL, and compiler requirements depend on the selected fork and hardware target.",
      "This check does not install software, contact a device, or validate vehicle compatibility.",
    ],
  }
  if target is not None:
    report["target"] = inspect_target(target)
  return report


def main() -> int:
  parser = argparse.ArgumentParser(description=__doc__)
  parser.add_argument("--target", type=pathlib.Path, help="Optional target source repository")
  parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON")
  args = parser.parse_args()
  report = build_report(args.target)

  if args.json:
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0

  p = report["platform"]
  print(f"Platform: {p['system']} {p['release']} ({p['machine']})")
  print(f"Python: {p['python']}  WSL: {'yes' if p['wsl'] else 'no'}")
  print("Baseline tools:")
  for name, details in report["baseline_tools"].items():
    state = details["path"] if details["available"] else "not found"
    print(f"  {name}: {state}")
  if "target" in report:
    target = report["target"]
    print(f"Target: {target['path']}")
    print(f"  exists: {target['exists']}")
    print(f"  Git repository: {target['is_git_repository']}")
    print(f"  AGENTS.md: {target['agents_md']}")
    if target["is_git_repository"]:
      print(f"  branch: {target['branch'] or '(detached)'}")
      print(f"  commit: {target['commit']}")
      print(f"  dirty: {target['dirty']}")
  print("Notes:")
  for note in report["notes"]:
    print(f"  - {note}")
  return 0


if __name__ == "__main__":
  raise SystemExit(main())
