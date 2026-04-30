from linux_gaming_boost.checks import Check
from linux_gaming_boost.cli import run


def test_run_reports_missing_but_exits_zero(monkeypatch):
  monkeypatch.setattr("linux_gaming_boost.cli.distro_family", lambda: "debian")
  monkeypatch.setattr("linux_gaming_boost.cli.all_checks", lambda: [Check("Steam", False, "missing", "Install Steam.")])
  assert run([]) == 0


def test_strict_mode_exits_one_when_missing(monkeypatch):
  monkeypatch.setattr("linux_gaming_boost.cli.distro_family", lambda: "debian")
  monkeypatch.setattr("linux_gaming_boost.cli.all_checks", lambda: [Check("Steam", False, "missing", "Install Steam.")])
  assert run(["--strict"]) == 1
