from __future__ import annotations

import os
import platform
import shutil
import subprocess
from dataclasses import dataclass


@dataclass(frozen=True)
class Check:
  name: str
  ok: bool
  status: str
  tip: str


INSTALL_COMMANDS = {
  "arch": {
    "steam": "sudo pacman -S steam",
    "gamemode": "sudo pacman -S gamemode lib32-gamemode",
    "mangohud": "sudo pacman -S mangohud lib32-mangohud",
    "vulkan": "sudo pacman -S vulkan-tools",
    "controllers": "sudo pacman -S steam-devices",
  },
  "debian": {
    "steam": "sudo apt install steam",
    "gamemode": "sudo apt install gamemode",
    "mangohud": "sudo apt install mangohud",
    "vulkan": "sudo apt install vulkan-tools",
    "controllers": "sudo apt install steam-devices",
  },
  "fedora": {
    "steam": "flatpak install flathub com.valvesoftware.Steam",
    "gamemode": "sudo dnf install gamemode",
    "mangohud": "sudo dnf install mangohud",
    "vulkan": "sudo dnf install vulkan-tools",
    "controllers": "sudo dnf install steam-devices",
  },
  "opensuse": {
    "steam": "sudo zypper install steam",
    "gamemode": "sudo zypper install gamemode",
    "mangohud": "sudo zypper install mangohud",
    "vulkan": "sudo zypper install vulkan-tools",
    "controllers": "Install steam-devices or configure udev rules for controllers.",
  },
}


def distro_family(os_release: str | None = None) -> str:
  if platform.system().lower() != "linux":
    return "unknown"

  text = os_release
  if text is None:
    try:
      with open("/etc/os-release", encoding="utf-8") as file:
        text = file.read()
    except OSError:
      text = ""

  normalized = text.lower()
  if "arch" in normalized:
    return "arch"
  if "fedora" in normalized or "rhel" in normalized:
    return "fedora"
  if "opensuse" in normalized or "suse" in normalized:
    return "opensuse"
  if "ubuntu" in normalized or "debian" in normalized or "mint" in normalized or "pop!" in normalized:
    return "debian"
  return "unknown"


def run_command(args: list[str]) -> str:
  try:
    completed = subprocess.run(args, check=False, capture_output=True, text=True, timeout=5)
  except (OSError, subprocess.SubprocessError):
    return ""
  return (completed.stdout or completed.stderr).strip()


def command_exists(command: str) -> bool:
  return shutil.which(command) is not None


def check_command(name: str, command: str, tip: str) -> Check:
  if command_exists(command):
    version = run_command([command, "--version"]).splitlines()
    return Check(name, True, version[0] if version else "installed", tip)
  return Check(name, False, "missing", tip)


def check_gpu() -> Check:
  if command_exists("nvidia-smi"):
    version = run_command(["nvidia-smi", "--query-gpu=driver_version", "--format=csv,noheader"])
    return Check("NVIDIA driver", True, version or "nvidia-smi found", "Keep NVIDIA drivers current.")

  if os.path.exists("/dev/dri"):
    return Check("Mesa / DRM GPU", True, "/dev/dri found", "Mesa users should keep mesa and vulkan packages updated.")

  return Check("GPU driver", False, "no obvious GPU device found", "Install your distro GPU driver packages.")


def check_vulkan() -> Check:
  if command_exists("vulkaninfo"):
    summary = run_command(["vulkaninfo", "--summary"])
    first_line = summary.splitlines()[0] if summary else "vulkaninfo installed"
    return Check("Vulkan", True, first_line, "Vulkan is important for Proton/DXVK.")
  return Check("Vulkan", False, "vulkaninfo missing", "Install vulkan-tools to verify Vulkan support.")


def check_flatpak_steam() -> Check:
  if not command_exists("flatpak"):
    return Check("Flatpak", False, "flatpak missing", "Flatpak is useful for Steam/Proton tools on many distros.")
  apps = run_command(["flatpak", "list", "--app"])
  if "com.valvesoftware.Steam" in apps:
    return Check("Steam Flatpak", True, "installed", "Flatpak Steam is installed.")
  return Check("Steam Flatpak", False, "not found", "Optional: install Steam from Flathub.")


def all_checks() -> list[Check]:
  return [
    check_command("Steam", "steam", "Install Steam or Steam Flatpak."),
    check_command("GameMode", "gamemoded", "GameMode can improve game performance."),
    check_command("MangoHud", "mangohud", "MangoHud shows FPS, frame timing, temps, and GPU usage."),
    check_vulkan(),
    check_gpu(),
    check_flatpak_steam(),
    check_command("Protontricks", "protontricks", "Useful for fixing Windows game prefixes."),
    check_command("Wine", "wine", "Useful for non-Steam Windows games."),
  ]


def install_commands_for(family: str) -> dict[str, str]:
  return INSTALL_COMMANDS.get(family, {})
