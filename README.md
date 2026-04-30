# Linux Gaming Boost

[![CI](https://img.shields.io/github/actions/workflow/status/kirodev2277-max/linux-gaming-boost/ci.yml?branch=devin%2Flinux-gaming-boost&style=for-the-badge&label=CI)](https://github.com/kirodev2277-max/linux-gaming-boost/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](LICENSE)
[![Made with AI](https://img.shields.io/badge/Made%20with-AI-22c55e?style=for-the-badge)](https://github.com/kirodev2277-max/linux-gaming-boost)

![Linux Gaming Boost terminal demo](docs/demo.svg)

A safe Linux gaming setup checker for Steam, Proton, Vulkan, MangoHud, GameMode, GPU drivers, Wine, Protontricks, and controller support.

It does **not** randomly change system settings. It checks your machine and prints clear install/fix tips.

Live demo page: https://docs-pzdeqgml.devinapps.com

## Features

- Detects Arch, Ubuntu/Debian/Mint/Pop, Fedora/RHEL, openSUSE, and unknown Linux
- Checks Steam
- Checks Steam Flatpak
- Checks GameMode
- Checks MangoHud
- Checks Vulkan tools
- Checks NVIDIA/Mesa GPU clues
- Detects AMD, NVIDIA, and Intel GPU cards when Linux exposes PCI/DRM info
- Checks Protontricks
- Checks Wine
- Prints distro-specific install commands
- Shows recommended Steam launch options

## Install

Linux:

```bash
bash scripts/install.sh
linux-gaming-boost
```

Windows / PowerShell for editing or testing the package:

```powershell
.\scripts\install.ps1
linux-gaming-boost
```

The scripts install this project from the current folder.

## Run without installing

```bash
python3 -m linux_gaming_boost
```

## Commands

Normal report:

```bash
linux-gaming-boost
```

Install commands for your distro:

```bash
linux-gaming-boost --commands
```

Markdown report:

```bash
linux-gaming-boost --markdown
```

Fail CI if anything is missing:

```bash
linux-gaming-boost --strict
```

## Recommended Steam launch options

Use these in a game's Steam launch options:

```txt
gamemoderun mangohud %command%
```

or just:

```txt
mangohud %command%
```

## Distro install examples

### Arch Linux

```bash
sudo pacman -S steam gamemode lib32-gamemode mangohud lib32-mangohud vulkan-tools steam-devices
# AMD GPU:
sudo pacman -S mesa vulkan-radeon lib32-mesa lib32-vulkan-radeon
# NVIDIA GPU:
sudo pacman -S nvidia nvidia-utils lib32-nvidia-utils
# Intel GPU:
sudo pacman -S mesa vulkan-intel lib32-mesa lib32-vulkan-intel
```

### Ubuntu / Debian

```bash
sudo apt install steam gamemode mangohud vulkan-tools steam-devices
sudo apt install mesa-vulkan-drivers mesa-utils
```

### Fedora

```bash
sudo dnf install gamemode mangohud vulkan-tools steam-devices
flatpak install flathub com.valvesoftware.Steam
```

### openSUSE

```bash
sudo zypper install steam gamemode mangohud vulkan-tools
```

## Safety

This project is a checker and guide. It avoids risky automatic system changes.

Before changing drivers, kernels, or launch options, read the output and use your distro docs.

## Development

```bash
bash scripts/install.sh
pytest
python3 -m linux_gaming_boost --markdown
```

Want to help? Read [CONTRIBUTING.md](CONTRIBUTING.md).
