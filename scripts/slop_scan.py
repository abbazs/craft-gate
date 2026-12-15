#!/usr/bin/env python3
"""
Zero-dependency deterministic scanner for craft-gate.
Checks code, UI, and copy files for common AI slop patterns and validates WCAG contrast ratios.
"""

import argparse
import os
import re
import sys
from pathlib import Path

IGNORED_DIRS = {
    ".git", "node_modules", ".next", "dist", "build", "__pycache__",
    ".venv", "venv", ".cache", "coverage", ".turbo",
}

SCAN_EXTENSIONS = {
    ".js", ".jsx", ".ts", ".tsx", ".py", ".go", ".rs", ".java", ".rb",
    ".html", ".htm", ".css", ".scss", ".md", ".mdx", ".txt", ".vue", ".svelte",
}

CODE_EXTENSIONS = {
    ".js", ".jsx", ".ts", ".tsx", ".py", ".go", ".rs", ".java", ".rb", ".vue", ".svelte",
}

UI_EXTENSIONS = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".css", ".scss"}

BANNED_COPY_RE = re.compile(
    r"\b("
    r"delve|unleash|elevate|revolutionize|supercharge|empower|"
    r"seamless(?:ly)?|game[- ]changer|cutting[- ]edge|next[- ]gen|"
    r"tapestry|in today'?s fast[- ]paced"
    r")\b",
    re.IGNORECASE,
)

ASCII_BANNER_RE = re.compile(r"(//|#|/\*)\s*([=\-*~#╔╗╚╝═─]{10,})")
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")
CLICKABLE_DIV_RE = re.compile(r"<(div|span)\b[^>]*\b(onClick|@click|onclick)\s*=", re.IGNORECASE)
PLACEBO_HREF_RE = re.compile(r"""href\s*=\s*["']#["']""", re.IGNORECASE)
OUTLINE_NONE_RE = re.compile(r"(outline\s*:\s*(none|0)\b|outline-none\b)", re.IGNORECASE)
EMPTY_CATCH_JS_RE = re.compile(r"catch\s*(\([^)]*\))?\s*\{\s*\}")
EMPTY_EXCEPT_PY_RE = re.compile(r"except\b.*:\s*pass\b")


def hex_to_rgb(hex_color: str) -> tuple[float, float, float]:
    h = hex_color.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6 or not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError(f"Invalid hex color: {hex_color}")
    return tuple(int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def relative_luminance(rgb: tuple[float, float, float]) -> float:
    def channel(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (channel(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(fg: str, bg: str) -> float:
    l1 = relative_luminance(hex_to_rgb(fg))
    l2 = relative_luminance(hex_to_rgb(bg))
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def iter_files(paths: list[str]) -> list[Path]:
    found: list[Path] = []
    for raw in paths:
        p = Path(raw)
        if not p.exists():
            print(f"[WARN] Path not found: {raw}", file=sys.stderr)
            continue
        if p.is_file():
            found.append(p)
        else:
            for root, dirs, files in os.walk(p):
                dirs[:] = [d for d in dirs if d not in IGNORED_DIRS]
                for name in sorted(files):
                    fp = Path(root) / name
                    if fp.suffix.lower() in SCAN_EXTENSIONS:
                        found.append(fp)
    return found


def scan_file(path: Path) -> list[tuple[str, int, str, str]]:
    findings: list[tuple[str, int, str, str]] = []
    ext = path.suffix.lower()
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError as exc:
        print(f"[WARN] Could not read {path}: {exc}", file=sys.stderr)
        return findings

    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped:
            continue

        if m := BANNED_COPY_RE.search(line):
            findings.append((str(path), idx, "COPY-CLICHE", f"Matched '{m.group(0)}'"))

        if ext in CODE_EXTENSIONS:
            if ASCII_BANNER_RE.search(line):
                findings.append((str(path), idx, "CODE-BANNER", "ASCII banner comment"))
            if EMOJI_RE.search(line) and (
                "//" in line or "#" in line or "/*" in line
            ):
                findings.append((str(path), idx, "CODE-EMOJI", "Emoji inside comment/code line"))
            if EMPTY_CATCH_JS_RE.search(line) or EMPTY_EXCEPT_PY_RE.search(line):
                findings.append((str(path), idx, "CODE-SWALLOW", "Empty catch/except block"))

        if ext in UI_EXTENSIONS:
            if CLICKABLE_DIV_RE.search(line):
                findings.append((str(path), idx, "A11Y-DIV-CLICK", "Clickable <div>/<span>; use <button>"))
            if PLACEBO_HREF_RE.search(line):
                findings.append((str(path), idx, "UI-PLACEBO-LINK", 'Placeholder href="#"'))
            if OUTLINE_NONE_RE.search(line) and "focus" not in line.lower():
                findings.append((str(path), idx, "A11Y-FOCUS", "outline:none without visible focus replacement"))

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic anti-slop scanner for craft-gate.")
    parser.add_argument("paths", nargs="*", help="Files or directories to scan")
    parser.add_argument(
        "--contrast",
        nargs=2,
        metavar=("FG_HEX", "BG_HEX"),
        help="Check WCAG AA/AAA contrast ratio for a hex foreground/background pair",
    )
    args = parser.parse_args()

    exit_code = 0

    if args.contrast:
        fg, bg = args.contrast
        try:
            ratio = contrast_ratio(fg, bg)
        except ValueError as exc:
            print(f"[ERROR] {exc}", file=sys.stderr)
            return 2
        aa_normal = "PASS" if ratio >= 4.5 else "FAIL"
        aa_large = "PASS" if ratio >= 3.0 else "FAIL"
        print(f"Contrast {fg} on {bg}: {ratio:.2f}:1 | AA Normal (>=4.5): {aa_normal} | AA Large/UI (>=3.0): {aa_large}")
        if ratio < 4.5:
            exit_code = 1

    if args.paths:
        files = iter_files(args.paths)
        all_findings: list[tuple[str, int, str, str]] = []
        for f in files:
            all_findings.extend(scan_file(f))

        print(f"Scanned {len(files)} file(s). Findings: {len(all_findings)}")
        for fp, line_no, rule_id, detail in all_findings:
            print(f"  {fp}:{line_no} [{rule_id}] {detail}")
        if all_findings:
            exit_code = 1

    if not args.paths and not args.contrast:
        parser.print_help()
        return 2

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
