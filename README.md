# Linux Gaming Boost

[![Made with AI](https://img.shields.io/badge/Made%20with-AI-22c55e?style=for-the-badge)](https://github.com/kirodev2277-max/linux-gaming-boost)

A safe Linux gaming setup checker for Steam, Proton, Vulkan, MangoHud, GameMode, GPU drivers, Wine, Protontricks, and controller support.

It does **not** randomly change system settings. It checks your machine and prints clear install/fix tips.

## Features

- Detects Arch, Ubuntu/Debian/Mint/Pop, Fedora/RHEL, openSUSE, and unknown Linux
- Checks Steam
- Checks Steam Flatpak
- Checks GameMode
- Checks MangoHud
- Checks Vulkan tools
- Checks NVIDIA/Mesa GPU clues
- Checks Protontricks
- Checks Wine
- Prints distro-specific install commands
- Shows recommended Steam launch options

## Install

```bash
python3 -m pip install .
linux-gaming-boost
```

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
```

### Ubuntu / Debian

```bash
sudo apt install steam gamemode mangohud vulkan-tools steam-devices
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
python3 -m pip install -e ".[dev]"
pytest
python3 -m linux_gaming_boost --markdown
```
