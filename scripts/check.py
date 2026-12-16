"""Check the CDOS index and catalogs using only the Python standard library."""

import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILENAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\.md")
# Unicode letters and digits, with punctuation for names like A*, I/O and N+1.
WORD = r"[^\W_]+(?:['’/+-][^\W_]+)*\*?"
LINE = re.compile(rf"    {WORD}(?: {WORD})*")


def check():
    errors = []
    seen = {}
    files = sorted((ROOT / "catalogs").iterdir())
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    links = re.findall(r"\]\(catalogs/([^)]+)\)", readme)

    if not files:
        errors.append("catalogs/ is empty")
    for missing in sorted(set(links) - {path.name for path in files}):
        errors.append(f"README.md links to missing catalog {missing}")

    for path in files:
        if path.is_symlink() or not path.is_file() or not FILENAME.fullmatch(path.name):
            errors.append(f"Invalid catalog path: {path.name}")
            continue
        if links.count(path.name) != 1:
            errors.append(f"README.md must link to {path.name} exactly once")

        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"{path.name} must use UTF-8")
            continue
        if not text or not text.endswith("\n"):
            errors.append(f"{path.name} must contain names and end with a newline")

        previous = ""
        for number, line in enumerate(text.splitlines(), 1):
            location = f"catalogs/{path.name}:{number}"
            if not LINE.fullmatch(line):
                errors.append(f"{location}: expected four spaces and one concept name")
                continue
            name = unicodedata.normalize("NFKC", line[4:]).casefold()
            if name < previous:
                errors.append(f"{location}: out of alphabetical order")
            previous = name
            key = re.sub(r"[- '’]", "", name)
            if key in seen:
                errors.append(f"{location}: duplicate of {seen[key]}")
            else:
                seen[key] = location

    if errors:
        sys.exit("\n".join(errors))
    print(f"OK: {len(seen)} unique concepts across {len(files)} catalogs")


if __name__ == "__main__":
    check()
