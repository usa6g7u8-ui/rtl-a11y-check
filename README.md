# RTL A11y Check

A small open-source command-line tool that scans HTML files for common
right-to-left (RTL), Persian/Arabic localization, and basic accessibility issues.

## Why this project?

Many accessibility linters focus on general HTML quality but give limited guidance
for RTL-language projects. This project starts with a narrow, useful goal:
help maintainers catch common mistakes such as:

- Persian or Arabic pages missing `dir="rtl"`
- missing document language
- images without `alt`
- form controls without labels
- unnamed links or buttons
- missing page titles

## Installation

```bash
python -m pip install .
```

For development:

```bash
python -m pip install -e ".[dev]"
```

## Usage

Scan one file:

```bash
rtl-a11y-check examples/bad-fa.html
```

Scan a directory:

```bash
rtl-a11y-check ./site
```

JSON output:

```bash
rtl-a11y-check ./site --json
```

## Example

```text
examples/bad-fa.html: ERROR RTL003 — RTL language "fa" should normally use dir="rtl" on <html>.
examples/bad-fa.html: ERROR A11Y001 — <img> is missing an alt attribute.
```

## Current rules

| Code | Severity | Description |
|---|---|---|
| RTL001 | Error | Missing `<html>` element |
| RTL002 | Warning | Missing `lang` |
| RTL003 | Error | RTL language without `dir="rtl"` |
| A11Y001 | Error | Image missing `alt` |
| A11Y002 | Error | Form control missing accessible label |
| A11Y003 | Warning | Link missing accessible name |
| A11Y004 | Error | Button missing accessible name |
| A11Y005 | Warning | Missing or empty page title |

## Roadmap

- Ignore files through a configuration file
- SARIF output for GitHub code scanning
- Better source line reporting
- Rules for mixed RTL/LTR content
- Framework support for React/Vue templates
- Persian and Arabic documentation
- Community-contributed rules

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md), open an issue,
or propose a pull request. Please keep discussions respectful and focused.

## License

MIT — see [LICENSE](LICENSE).
