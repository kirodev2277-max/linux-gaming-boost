from __future__ import annotations

import argparse
from typing import Sequence

from .checks import all_checks, distro_family, install_commands_for


def print_banner() -> None:
  print("Linux Gaming Boost — Made with AI")
  print("Safe checker for Steam, Proton, Vulkan, MangoHud, GameMode, and drivers.\n")


def run(args: Sequence[str] | None = None) -> int:
  parser = argparse.ArgumentParser(description="Linux gaming setup checker and install guide.")
  parser.add_argument("--commands", action="store_true", help="Print distro-specific install commands")
  parser.add_argument("--markdown", action="store_true", help="Print report as markdown")
  parser.add_argument("--strict", action="store_true", help="Exit 1 when checks are missing")
  parsed = parser.parse_args(args)

  family = distro_family()
  checks = all_checks()
  print_banner()
  print(f"Detected distro family: {family}\n")

  if parsed.commands:
    commands = install_commands_for(family)
    if not commands:
      print("Unknown distro. Install Steam, GameMode, MangoHud, vulkan-tools, and GPU drivers with your package manager.")
      return 0
    for name, command in commands.items():
      print(f"{name}: {command}")
    return 0

  if parsed.markdown:
    print("| Check | Status | Tip |")
    print("| --- | --- | --- |")
    for check in checks:
      mark = "OK" if check.ok else "MISSING"
      print(f"| {check.name} | {mark}: {check.status} | {check.tip} |")
    return 0

  missing = 0
  for check in checks:
    mark = "OK" if check.ok else "MISSING"
    if not check.ok:
      missing += 1
    print(f"[{mark}] {check.name}: {check.status}")
    print(f"  tip: {check.tip}")

  print("\nRecommended launch options:")
  print("  gamemoderun mangohud %command%")
  print("  mangohud %command%")
  print("\nRun with --commands for install commands.")
  print(f"\nSummary: {len(checks) - missing} OK, {missing} missing.")
  return 1 if parsed.strict and missing else 0


def main() -> None:
  raise SystemExit(run())
