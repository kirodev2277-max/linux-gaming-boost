from pathlib import Path

from linux_gaming_boost.checks import distro_family, gpu_vendors_from_lspci, gpu_vendors_from_sysfs, install_commands_for


def test_distro_family_arch():
  assert distro_family("NAME=Arch Linux") == "arch"


def test_distro_family_debian():
  assert distro_family("ID=ubuntu\nID_LIKE=debian") == "debian"


def test_distro_family_fedora():
  assert distro_family("ID=fedora") == "fedora"


def test_install_commands_include_arch_steam():
  assert install_commands_for("arch")["steam"] == "sudo pacman -S steam"


def test_lspci_detects_nvidia():
  output = "01:00.0 VGA compatible controller: NVIDIA Corporation GA106 [GeForce RTX 3060]"
  assert gpu_vendors_from_lspci(output) == ["NVIDIA"]


def test_lspci_detects_amd():
  output = "03:00.0 VGA compatible controller: Advanced Micro Devices, Inc. [AMD/ATI] Navi 22"
  assert gpu_vendors_from_lspci(output) == ["AMD"]


def test_lspci_detects_intel():
  output = "00:02.0 VGA compatible controller: Intel Corporation UHD Graphics 620"
  assert gpu_vendors_from_lspci(output) == ["Intel"]


def test_sysfs_detects_amd(tmp_path: Path):
  vendor_file = tmp_path / "card0" / "device" / "vendor"
  vendor_file.parent.mkdir(parents=True)
  vendor_file.write_text("0x1002\n", encoding="utf-8")
  assert gpu_vendors_from_sysfs(tmp_path) == ["AMD"]
