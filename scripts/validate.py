#!/usr/bin/env python3
"""Validate the course's example notebooks and structure.

Usage:
    python scripts/validate.py [--timeout SECONDS]

Checks:
  1. Every lessons/*/lesson.ipynb and lessons/*/solutions.ipynb executes
     top-to-bottom, headlessly, without errors (via nbclient).
  2. Every lesson README has the "Concepts & Definitions" and
     "Theory in plain words" sections.
  3. The root GLOSSARY.md exists, is linked from the root README, and has
     a row for every **term** card in each lesson's Concepts section.

Exit status: 0 if everything passes, 1 if any check fails, 2 if the
validation dependencies are missing.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED_HEADINGS = ("Concepts & Definitions", "Theory in plain words")


def find_notebooks() -> list[Path]:
    """Return lesson notebooks plus any solutions notebooks, sorted."""
    return sorted(ROOT.glob("lessons/*/lesson.ipynb")) + sorted(
        ROOT.glob("lessons/*/solutions.ipynb")
    )


def find_lesson_readmes() -> list[Path]:
    return sorted(ROOT.glob("lessons/*/README.md"))


def execute_notebook(path: Path, timeout: int) -> tuple[bool, str]:
    """Execute a notebook headlessly. Returns (ok, message)."""
    import nbformat
    from nbclient import NotebookClient
    from nbclient.exceptions import CellExecutionError

    with path.open("r", encoding="utf-8") as fh:
        nb = nbformat.read(fh, as_version=4)
    client = NotebookClient(
        nb,
        timeout=timeout,
        kernel_name="python3",
        resources={"metadata": {"path": str(path.parent)}},
    )
    try:
        client.execute()
        return True, "executed"
    except CellExecutionError as exc:
        failed_cell = None
        for number, cell in enumerate(nb.cells, start=1):
            if any(out.get("output_type") == "error" for out in cell.get("outputs", [])):
                failed_cell = number
                break
        last_lines = [line.strip() for line in str(exc).splitlines() if line.strip()][-2:]
        where = f"cell {failed_cell}" if failed_cell else "a cell"
        return False, f"error in {where}: {' | '.join(last_lines)}"
    except Exception as exc:  # noqa: BLE001 - report any execution problem as a failure
        return False, f"{type(exc).__name__}: {exc}"


def parse_glossary_terms(glossary_text: str) -> set[str]:
    """Return the lowercased terms listed in the first column of GLOSSARY.md."""
    terms: set[str] = set()
    for line in glossary_text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) < 3:
            continue
        term = cells[0]
        if not term or set(term) <= set("-: "):
            continue  # separator row like |---|---|---|
        if term.lower() == "term":
            continue  # header row
        terms.add(term.lower())
    return terms


def concepts_terms(readme_text: str) -> list[str]:
    """Extract **term** cards from the README's 'Concepts & Definitions' section."""
    heading = re.search(r"^#{1,6}\s+Concepts & Definitions\s*$", readme_text, flags=re.M)
    if not heading:
        return []
    rest = readme_text[heading.end():]
    next_heading = re.search(r"^#{1,6}\s+", rest, flags=re.M)
    section = rest[: next_heading.start()] if next_heading else rest
    return [term.strip() for term in re.findall(r"\*\*(.+?)\*\*", section)]


def structural_checks() -> list[tuple[bool, str]]:
    """Run the README/glossary structure checks. Returns (ok, message) rows."""
    results: list[tuple[bool, str]] = []
    readme = ROOT / "README.md"
    glossary = ROOT / "GLOSSARY.md"

    glossary_terms: set[str] | None = None
    if not glossary.exists():
        results.append((False, "GLOSSARY.md is missing at the repository root"))
    else:
        glossary_terms = parse_glossary_terms(glossary.read_text(encoding="utf-8"))
        results.append((True, "GLOSSARY.md exists"))

    if not readme.exists():
        results.append((False, "README.md is missing at the repository root"))
    else:
        if "GLOSSARY.md" not in readme.read_text(encoding="utf-8"):
            results.append((False, "README.md does not link to GLOSSARY.md"))
        else:
            results.append((True, "README.md links to GLOSSARY.md"))

    for lesson_readme in find_lesson_readmes():
        rel = lesson_readme.relative_to(ROOT)
        text = lesson_readme.read_text(encoding="utf-8")
        problems: list[str] = []

        for heading_name in REQUIRED_HEADINGS:
            pattern = rf"^#{{1,6}}\s+{re.escape(heading_name)}\s*$"
            if not re.search(pattern, text, flags=re.M):
                problems.append(f"missing heading '{heading_name}'")

        terms = concepts_terms(text)
        if not terms:
            problems.append("no **term** cards found in 'Concepts & Definitions'")
        if glossary_terms is not None:
            for term in terms:
                if term.lower() not in glossary_terms:
                    problems.append(f"term '{term}' has no row in GLOSSARY.md")

        if problems:
            for problem in problems:
                results.append((False, f"{rel}: {problem}"))
        else:
            results.append(
                (True, f"{rel}: required sections present, all terms in GLOSSARY.md")
            )

    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate lesson notebooks and structure.")
    parser.add_argument(
        "--timeout",
        type=int,
        default=120,
        help="timeout per notebook cell in seconds (default: 120)",
    )
    args = parser.parse_args()

    try:
        import nbclient  # noqa: F401
        import nbformat  # noqa: F401
    except ImportError:
        print(
            "Missing validation dependencies. Run: pip install -r requirements-dev.txt",
            file=sys.stderr,
        )
        return 2

    failures = 0

    print("=== Notebooks ===")
    notebooks = find_notebooks()
    if not notebooks:
        print("FAIL no lesson notebooks found")
        failures += 1
    for path in notebooks:
        rel = path.relative_to(ROOT)
        ok, message = execute_notebook(path, args.timeout)
        print(f"{'PASS' if ok else 'FAIL'} {rel} — {message}")
        if not ok:
            failures += 1

    print("=== Structure ===")
    for ok, message in structural_checks():
        print(f"{'PASS' if ok else 'FAIL'} {message}")
        if not ok:
            failures += 1

    if failures:
        print(f"\nValidation FAILED: {failures} problem(s).")
        return 1
    print(f"\nValidation passed: {len(notebooks)} notebook(s) executed, structure OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
