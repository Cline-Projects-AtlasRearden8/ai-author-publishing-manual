"""Automated tests for the AI Author Publishing Manual.

Verifies that all required content files exist, have sufficient word count,
and that the README includes a Usage section with copy-paste commands.
"""

import os
import re

MANUAL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARKDOWN_DIR = os.path.join(MANUAL_DIR, "markdown")
README_PATH = os.path.join(MANUAL_DIR, "README.md")
LICENSE_PATH = os.path.join(MANUAL_DIR, "LICENSE")

MIN_WORDS_PER_FILE = 200  # Minimum words per markdown chapter
TOTAL_EXPECTED_WORDS = 3000  # Minimum total across all chapters


def test_markdown_files_exist():
    """All five required markdown chapters must exist."""
    required_files = [
        "01-kdp-setup.md",
        "02-metadata-optimization.md",
        "03-cover-prompt-engineering.md",
        "04-marketing-copy-generation.md",
        "05-launch-checklist.md",
    ]
    for fname in required_files:
        fpath = os.path.join(MARKDOWN_DIR, fname)
        assert os.path.exists(fpath), f"Required markdown file missing: {fname}"


def test_minimum_word_count():
    """Each markdown chapter must have at minimum 200 words,
    and the total across all chapters must reach 3000+ words."""
    required_files = [
        "01-kdp-setup.md",
        "02-metadata-optimization.md",
        "03-cover-prompt-engineering.md",
        "04-marketing-copy-generation.md",
        "05-launch-checklist.md",
    ]
    total_words = 0
    for fname in required_files:
        fpath = os.path.join(MARKDOWN_DIR, fname)
        with open(fpath, "r") as f:
            content = f.read()
        # Remove markdown headers and code blocks for word count
        text = re.sub(r"^# +|^## +|^### +|^```|^```", "", content, flags=re.MULTILINE)
        words = len(text.split())
        total_words += words
        assert words >= MIN_WORDS_PER_FILE, (
            f"{fname} has only {words} words, expected minimum {MIN_WORDS_PER_FILE}"
        )
    assert total_words >= TOTAL_EXPECTED_WORDS, (
        f"Total words across all chapters: {total_words}, expected minimum {TOTAL_EXPECTED_WORDS}"
    )


def test_readme_has_usage_section():
    """README.md must have a Usage section with copy-paste commands."""
    with open(README_PATH, "r") as f:
        content = f.read()
    assert re.search(r"## +Usage|### +Usage", content), (
        "README.md missing 'Usage' section"
    )
    assert re.search(r"`{3}.+?```", content, re.DOTALL), (
        "README.md missing code block with copy-paste commands"
    )


def test_license_has_copyright():
    """LICENSE must contain the exact copyright line."""
    with open(LICENSE_PATH, "r") as f:
        content = f.read()
    assert re.search(
        r"Copyright \(c\) 2026 Asdale Dynamics, LLC", content
    ), "LICENSE missing exact copyright line: Copyright (c) 2026 Asdale Dynamics, LLC"