from __future__ import annotations

import os
import platform
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path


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
    "amd_gpu": "sudo pacman -S mesa vulkan-radeon lib32-mesa lib32-vulkan-radeon",
    "nvidia_gpu": "sudo pacman -S nvidia nvidia-utils lib32-nvidia-utils",
    "intel_gpu": "sudo pacman -S mesa vulkan-intel lib32-mesa lib32-vulkan-intel",
    "controllers": "sudo pacman -S steam-devices",
  },
  "debian": {
    "steam": "sudo apt install steam",
    "gamemode": "sudo apt install gamemode",
    "mangohud": "sudo apt install mangohud",
    "vulkan": "sudo apt install vulkan-tools",
    "amd_intel_gpu": "sudo apt install mesa-vulkan-drivers mesa-utils",
    "nvidia_gpu": "Use Software & Updates → Additional Drivers, or install your distro NVIDIA driver package.",
    "controllers": "sudo apt install steam-devices",
  },
  "fedora": {
    "steam": "flatpak install flathub com.valvesoftware.Steam",
    "gamemode": "sudo dnf install gamemode",
    "mangohud": "sudo dnf install mangohud",
    "vulkan": "sudo dnf install vulkan-tools",
    "amd_intel_gpu": "sudo dnf install mesa-vulkan-drivers vulkan-tools",
    "nvidia_gpu": "Enable RPM Fusion, then install akmod-nvidia xorg-x11-drv-nvidia-cuda",
    "controllers": "sudo dnf install steam-devices",
  },
  "opensuse": {
    "steam": "sudo zypper install steam",
    "gamemode": "sudo zypper install gamemode",
    "mangohud": "sudo zypper install mangohud",
    "vulkan": "sudo zypper install vulkan-tools",
    "amd_intel_gpu": "sudo zypper install Mesa-vulkan-device-select vulkan-tools",
    "nvidia_gpu": "Use the official openSUSE NVIDIA repository for your distro version.",
    "controllers": "Install steam-devices or configure udev rules for controllers.",
  },
}

PCI_VENDOR_NAMES = {
  "0x1002": "AMD",
  "0x1022": "AMD",
  "0x10de": "NVIDIA",
  "0x8086": "Intel",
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
  vendors = detect_gpu_vendors()
  if vendors:
    names = ", ".join(vendors)
    return Check("GPU card", True, f"{names} detected", gpu_tip(vendors))

  if command_exists("nvidia-smi"):
    version = run_command(["nvidia-smi", "--query-gpu=driver_version", "--format=csv,noheader"])
    return Check("GPU card", True, f"NVIDIA detected ({version or 'nvidia-smi found'})", gpu_tip(["NVIDIA"]))

  if os.path.exists("/dev/dri"):
    return Check("GPU card", True, "DRM GPU device found", "Could not identify vendor. Keep Mesa/NVIDIA and Vulkan packages updated.")

  return Check("GPU card", False, "no AMD/NVIDIA/Intel GPU found", "Install your distro GPU driver and Vulkan packages.")


def detect_gpu_vendors(sys_class_drm: Path = Path("/sys/class/drm")) -> list[str]:
  vendors: list[str] = []
  vendors.extend(gpu_vendors_from_sysfs(sys_class_drm))

  if command_exists("lspci"):
    vendors.extend(gpu_vendors_from_lspci(run_command(["lspci"])))

  unique: list[str] = []
  for vendor in vendors:
    if vendor not in unique:
      unique.append(vendor)
  return unique


def gpu_vendors_from_sysfs(sys_class_drm: Path) -> list[str]:
  if not sys_class_drm.exists():
    return []

  vendors: list[str] = []
  for vendor_file in sorted(sys_class_drm.glob("card*/device/vendor")):
    vendor_id = read_text(vendor_file).lower()
    vendor_name = PCI_VENDOR_NAMES.get(vendor_id)
    if vendor_name:
      vendors.append(vendor_name)
  return vendors


def gpu_vendors_from_lspci(output: str) -> list[str]:
  vendors: list[str] = []
  for line in output.splitlines():
    normalized = line.lower()
    if not any(label in normalized for label in ("vga", "3d controller", "display controller")):
      continue
    if "nvidia" in normalized:
      vendors.append("NVIDIA")
    elif "advanced micro devices" in normalized or "amd/ati" in normalized or " radeon" in normalized:
      vendors.append("AMD")
    elif "intel" in normalized:
      vendors.append("Intel")
  return vendors


def read_text(path: Path) -> str:
  try:
    return path.read_text(encoding="utf-8").strip()
  except OSError:
    return ""


def gpu_tip(vendors: list[str]) -> str:
  if "NVIDIA" in vendors:
    return "NVIDIA detected. Keep NVIDIA drivers, 32-bit libs, and Vulkan support installed."
  if "AMD" in vendors:
    return "AMD detected. Use Mesa RADV packages plus 32-bit Vulkan libs for Steam."
  if "Intel" in vendors:
    return "Intel detected. Use Mesa ANV packages plus 32-bit Vulkan libs for Steam."
  return "Keep GPU drivers and Vulkan packages updated."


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
