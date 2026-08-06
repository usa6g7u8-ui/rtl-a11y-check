from __future__ import annotations

import argparse
import json
import sys

from .checker import check_file, discover_html_files


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="rtl-a11y-check",
        description="Check HTML files for common RTL and accessibility problems.",
    )
    parser.add_argument("paths", nargs="+", help="HTML files or directories to scan")
    parser.add_argument("--json", action="store_true", help="Print findings as JSON")
    parser.add_argument(
        "--fail-on",
        choices=["error", "warning", "never"],
        default="error",
        help="Exit with status 1 when this severity (or higher) is found",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    files = discover_html_files(args.paths)

    if not files:
        print("No HTML files found.", file=sys.stderr)
        raise SystemExit(2)

    findings = [finding for file_path in files for finding in check_file(file_path)]

    if args.json:
        print(json.dumps([finding.as_dict() for finding in findings], ensure_ascii=False, indent=2))
    else:
        for finding in findings:
            print(
                f"{finding.path}: {finding.severity.upper()} "
                f"{finding.code} — {finding.message}"
            )
        print(f"\nScanned {len(files)} file(s); found {len(findings)} issue(s).")

    severities = {finding.severity for finding in findings}
    should_fail = (
        args.fail_on == "warning" and bool(findings)
        or args.fail_on == "error" and "error" in severities
    )
    raise SystemExit(1 if should_fail else 0)


if __name__ == "__main__":
    main()
