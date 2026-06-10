#!/usr/bin/env python3
"""Neutrality lint: normative spec text must not name products.

The credibility condition of this benchmark is that controls describe
capabilities, not vendors -- neither the initiators' product nor anyone
else's. This lint fails CI when normative files mention product names.

Scope: controls/, SCORING.md, README intro is allowed to reference the
initiators once (GOVERNANCE provenance section is exempt by design).
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Normative files: zero product mentions allowed.
NORMATIVE = sorted(Path(ROOT, "controls").glob("*.md")) + [
    ROOT / "SCORING.md",
    ROOT / "assessment" / "TEMPLATE.md",
]

# Product / vendor tokens banned from normative text (case-insensitive).
# Extend via MR -- additions are editorial, removals are RFC-light.
BANNED = [
    r"lean[-_ ]?ctx",
    r"leanctx",
    r"\bctx_[a-z_]+",          # initiators' tool-call vocabulary
    r"savings\s+ledger",       # initiators' product term
    r"\bmem0\b",
    r"\bzep\b",
    r"\bletta\b",
    r"\bllamaindex\b",
    r"\blangchain\b",
    r"\bportkey\b",
    r"\bcopilot\b",
    r"\bcursor\b",
    r"claude\s+code",
    r"\bopenai\b",
    r"\banthropic\b",
]

PATTERNS = [re.compile(p, re.IGNORECASE) for p in BANNED]


def main() -> int:
    violations = []
    for path in NORMATIVE:
        if not path.exists():
            violations.append(f"{path.relative_to(ROOT)}: missing file")
            continue
        for lineno, line in enumerate(path.read_text().splitlines(), 1):
            for pat in PATTERNS:
                m = pat.search(line)
                if m:
                    violations.append(
                        f"{path.relative_to(ROOT)}:{lineno}: banned token "
                        f"'{m.group(0)}' ({pat.pattern})"
                    )
    if violations:
        print("NEUTRALITY LINT FAILED -- normative text names products:")
        for v in violations:
            print(f"  {v}")
        return 1
    print(f"neutrality lint ok -- {len(NORMATIVE)} normative files clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
