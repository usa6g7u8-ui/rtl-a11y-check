from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from bs4 import BeautifulSoup


RTL_LANGS = {"fa", "ar", "he", "ur", "ps", "ku"}


@dataclass(frozen=True)
class Finding:
    code: str
    severity: str
    message: str
    path: str

    def as_dict(self) -> dict[str, str]:
        return {
            "code": self.code,
            "severity": self.severity,
            "message": self.message,
            "path": self.path,
        }


def _language_root(lang: str | None) -> str:
    if not lang:
        return ""
    return lang.lower().split("-")[0]


def check_html_text(html: str, path: str = "<memory>") -> list[Finding]:
    soup = BeautifulSoup(html, "html.parser")
    findings: list[Finding] = []

    html_tag = soup.find("html")
    lang = html_tag.get("lang") if html_tag else None
    direction = html_tag.get("dir") if html_tag else None

    if not html_tag:
        findings.append(
            Finding("RTL001", "error", "Document is missing an <html> element.", path)
        )
    else:
        if not lang:
            findings.append(
                Finding("RTL002", "warning", '<html> is missing a "lang" attribute.', path)
            )
        if _language_root(lang) in RTL_LANGS and direction != "rtl":
            findings.append(
                Finding(
                    "RTL003",
                    "error",
                    f'RTL language "{lang}" should normally use dir="rtl" on <html>.',
                    path,
                )
            )

    for image in soup.find_all("img"):
        if image.get("alt") is None:
            findings.append(
                Finding("A11Y001", "error", "<img> is missing an alt attribute.", path)
            )

    for index, control in enumerate(soup.find_all(["input", "select", "textarea"]), start=1):
        control_type = (control.get("type") or "").lower()
        if control_type in {"hidden", "submit", "button", "reset", "image"}:
            continue

        control_id = control.get("id")
        has_aria_label = bool(control.get("aria-label") or control.get("aria-labelledby"))
        has_wrapping_label = control.find_parent("label") is not None
        has_for_label = bool(
            control_id and soup.find("label", attrs={"for": control_id}) is not None
        )

        if not (has_aria_label or has_wrapping_label or has_for_label):
            findings.append(
                Finding(
                    "A11Y002",
                    "error",
                    f"Form control #{index} has no associated label or accessible name.",
                    path,
                )
            )

    for link in soup.find_all("a"):
        text = " ".join(link.get_text(" ", strip=True).split())
        has_accessible_name = bool(text or link.get("aria-label") or link.get("aria-labelledby"))
        if not has_accessible_name:
            findings.append(
                Finding("A11Y003", "warning", "Link has no accessible name.", path)
            )

    for button in soup.find_all("button"):
        text = " ".join(button.get_text(" ", strip=True).split())
        has_accessible_name = bool(
            text or button.get("aria-label") or button.get("aria-labelledby")
        )
        if not has_accessible_name:
            findings.append(
                Finding("A11Y004", "error", "Button has no accessible name.", path)
            )

    title = soup.find("title")
    if title is None or not title.get_text(strip=True):
        findings.append(
            Finding("A11Y005", "warning", "Document is missing a non-empty <title>.", path)
        )

    return findings


def check_file(file_path: Path) -> list[Finding]:
    return check_html_text(file_path.read_text(encoding="utf-8"), str(file_path))


def discover_html_files(paths: Iterable[str]) -> list[Path]:
    discovered: list[Path] = []
    for raw_path in paths:
        path = Path(raw_path)
        if path.is_dir():
            discovered.extend(sorted(path.rglob("*.html")))
            discovered.extend(sorted(path.rglob("*.htm")))
        elif path.is_file() and path.suffix.lower() in {".html", ".htm"}:
            discovered.append(path)

    # Preserve order while removing duplicates.
    return list(dict.fromkeys(discovered))
