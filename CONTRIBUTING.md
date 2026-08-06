# Contributing

Thank you for helping improve RTL A11y Check.

## Development setup

```bash
git clone https://github.com/usa6g7u8-ui/rtl-a11y-check.git
cd rtl-a11y-check
python -m venv .venv
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## Before opening a pull request

1. Open or reference an issue when the change is substantial.
2. Add or update tests.
3. Keep each pull request focused on one problem.
4. Explain the user impact in the pull-request description.
5. Make sure tests and lint checks pass.

## Reporting bugs

Include:

- the HTML sample or a minimal reproduction;
- expected behavior;
- actual behavior;
- Python version and operating system.

Please remove private or confidential content before posting examples.
