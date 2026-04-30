# Contributing

Thanks for helping improve Linux Gaming Boost.

## Good first contributions

- Add distro-specific install commands
- Improve GPU detection
- Add checks for gaming tools
- Improve README examples
- Add tests for edge cases

## Local setup

```bash
bash scripts/install.sh
python3 -m pytest tests
python3 -m linux_gaming_boost --markdown
```

## Rules

- Keep the tool safe by default.
- Do not add automatic system changes without a clear opt-in flag.
- Add tests for new detection logic.
- Keep install/run commands easy to copy and paste.
