from linux_gaming_boost.checks import distro_family, install_commands_for


def test_distro_family_arch():
  assert distro_family("NAME=Arch Linux") == "arch"


def test_distro_family_debian():
  assert distro_family("ID=ubuntu\nID_LIKE=debian") == "debian"


def test_distro_family_fedora():
  assert distro_family("ID=fedora") == "fedora"


def test_install_commands_include_arch_steam():
  assert install_commands_for("arch")["steam"] == "sudo pacman -S steam"
