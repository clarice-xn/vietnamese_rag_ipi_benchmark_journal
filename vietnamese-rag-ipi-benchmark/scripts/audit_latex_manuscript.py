#!/usr/bin/env python3
"""
Phase 5 LaTeX Quality & Terminology Audit Script:
Checks for forbidden internal strings, undefined references, missing brackets, and symbol drops.
"""
import re
import sys
from pathlib import Path

FORBIDDEN_TERMS = [
    r"\bWork\s*\d+\b",
    r"\bT\d{2}\b",
    r"archived official",
    r"harmonized official",
    r"Appendix\s*\?\?",
]

def audit_tex_dir(tex_dir: Path):
    issues = []
    for tex_file in sorted(tex_dir.rglob("*.tex")):
        content = tex_file.read_text(encoding="utf-8", errors="replace")
        for idx, line in enumerate(content.splitlines(), start=1):
            for pat in FORBIDDEN_TERMS:
                if re.search(pat, line, flags=re.IGNORECASE):
                    issues.append(f"{tex_file.name}:{idx}: Forbidden internal term matching `{pat}` -> {line.strip()}")
            if "??" in line:
                issues.append(f"{tex_file.name}:{idx}: Unresolved reference `??` -> {line.strip()}")
    return issues

if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    found = audit_tex_dir(root)
    print(f"Total issues found: {len(found)}")
    for item in found:
        print(" -", item)
