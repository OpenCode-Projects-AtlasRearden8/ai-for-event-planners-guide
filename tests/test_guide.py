#!/usr/bin/env python3
"""Automated tests for AI for Event Planners guide.

Run with: python3 -m pytest tests/ -v
"""

import os
import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
DOCS_DIR = ROOT / "docs"
SITE_DIR = ROOT / "site"


def test_docs_directory_exists():
    """docs/ directory exists."""
    assert DOCS_DIR.is_dir(), "docs/ directory not found"


def test_site_directory_exists():
    """site/ directory exists."""
    assert SITE_DIR.is_dir(), "site/ directory not found"


def test_required_docs_exist():
    """All 5 required Markdown guides exist."""
    required = [
        "01-ai-schedules.md",
        "02-ai-vendor-contracts.md",
        "03-ai-guest-communications.md",
        "04-ai-social-media.md",
        "05-ai-floor-plans.md",
    ]
    for name in required:
        path = DOCS_DIR / name
        assert path.is_file(), f"Missing required doc: {name}"


def test_docs_word_count():
    """Each doc has substantial content (at least 500 words each, 3000+ total)."""
    docs = list(DOCS_DIR.glob("*.md"))
    assert len(docs) >= 5, "Expected at least 5 docs"
    
    total_words = 0
    for doc in docs:
        content = doc.read_text(encoding="utf-8")
        words = len(content.split())
        total_words += words
        assert words >= 500, f"{doc.name} has only {words} words, expected at least 500"
    
    assert total_words >= 3000, f"Total words across all docs: {total_words}, expected at least 3000"


def test_docs_have_no_todos_or_stubs():
    """No TODO, FIXME, or placeholder content in docs."""
    forbidden = [r"\bTODO\b", r"\bFIXME\b", r"\bXXX\b", r"PLACEHOLDER", r"coming soon", r"\bTBD\b"]
    for doc in DOCS_DIR.glob("*.md"):
        content = doc.read_text(encoding="utf-8")
        for pattern in forbidden:
            matches = list(re.finditer(pattern, content, re.IGNORECASE))
            assert not matches, f"{doc.name} contains forbidden pattern '{pattern}': {matches[:3]}"


def test_site_html_files_exist():
    """All required HTML files exist in site/."""
    required = [
        "index.html",
        "guide-schedules.html",
        "guide-contracts.html",
        "guide-communications.html",
        "guide-social-media.html",
        "guide-floor-plans.html",
        "style.css",
    ]
    for name in required:
        path = SITE_DIR / name
        assert path.is_file(), f"Missing required site file: {name}"


def test_site_internal_links_valid():
    """All relative links in HTML files point to existing files."""
    link_pattern = re.compile(r'href=["\']([^"\']+)["\']')
    for html_file in SITE_DIR.glob("*.html"):
        content = html_file.read_text(encoding="utf-8")
        for match in link_pattern.finditer(content):
            href = match.group(1)
            # Skip absolute URLs, mailto, anchors
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            # Resolve relative to HTML file
            target = (SITE_DIR / href).resolve()
            # Check if target exists (try with and without .html)
            assert target.exists(), f"Broken link in {html_file.name}: {href} -> {target}"


def test_readme_exists():
    """README.md exists."""
    readme = ROOT / "README.md"
    assert readme.is_file(), "README.md not found"


def test_readme_has_usage_section():
    """README.md has a Usage section with copy-paste commands."""
    readme = ROOT / "README.md"
    content = readme.read_text(encoding="utf-8")
    assert "## Usage" in content or "# Usage" in content, "README missing Usage section"
    # Check for code blocks (copy-paste commands)
    assert "```" in content, "README missing code blocks for commands"
    # Check for specific commands
    assert "python3 -m http.server" in content, "README missing Python server command"


def test_readme_credits_asdale_dynamics():
    """README.md credits Asdale Dynamics, LLC."""
    readme = ROOT / "README.md"
    content = readme.read_text(encoding="utf-8")
    assert "Asdale Dynamics, LLC" in content, "README missing Asdale Dynamics, LLC credit"


def test_license_exists():
    """LICENSE file exists."""
    license_file = ROOT / "LICENSE"
    assert license_file.is_file(), "LICENSE file not found"


def test_license_copyright_line():
    """LICENSE has exact copyright line: 'Copyright (c) 2026 Asdale Dynamics, LLC'."""
    license_file = ROOT / "LICENSE"
    content = license_file.read_text(encoding="utf-8")
    expected = "Copyright (c) 2026 Asdale Dynamics, LLC"
    assert expected in content, f"LICENSE missing exact copyright line: '{expected}'"


def test_idea_md_exists_and_has_verdict_build():
    """idea.md exists and contains VERDICT: BUILD."""
    idea = ROOT / "idea.md"
    assert idea.is_file(), "idea.md not found"
    content = idea.read_text(encoding="utf-8")
    assert "VERDICT: BUILD" in content, "idea.md missing VERDICT: BUILD"


def test_no_github_workflows():
    """No .github/workflows directory exists (as per requirements)."""
    workflows = ROOT / ".github" / "workflows"
    assert not workflows.exists(), ".github/workflows should not exist"


def test_no_secrets_or_api_keys():
    """No obvious secrets, API keys, or personal data in repo."""
    secret_patterns = [
        r"sk-[a-zA-Z0-9]{48}",  # OpenAI API key
        r"sk-ant-[a-zA-Z0-9\-_]{95}",  # Anthropic API key
        r"AIza[a-zA-Z0-9\-_]{35}",  # Google API key
        r"ghp_[a-zA-Z0-9]{36}",  # GitHub personal access token
        r"password\s*=\s*['\"][^'\"]+['\"]",  # password assignment
    ]
    
    for root, _, files in os.walk(ROOT):
        for file in files:
            if file in {"test_guide.py", "README.md", "LICENSE", "idea.md", "STATUS.md"}:
                continue  # Skip test file and docs
            path = Path(root) / file
            try:
                content = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue  # Skip binary files
            
            for pattern in secret_patterns:
                matches = list(re.finditer(pattern, content))
                assert not matches, f"Potential secret found in {path}: {matches[:1]}"


if __name__ == "__main__":
    import sys
    sys.exit(pytest.main([__file__, "-v"]))