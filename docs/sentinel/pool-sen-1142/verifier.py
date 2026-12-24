#!/usr/bin/env python3
"""Named verifier for POOL-SEN-1142 (manifest mf-6ce81595eb93bb53ca255fe2).

Exit codes:
  0 = all rule checks pass
  1 = rule violation on well-formed input
  2 = malformed input / missing required file or field

Scope: draft.md only for banned claims. report.md necessarily names prohibited facts (insurance, NIST, wipe, trailer) in its prohibition review, so it is not scanned for banned claims; report.md is checked for Status and the measured word count.
"""
import hashlib
import pathlib
import re
import sys

PKG = pathlib.Path(__file__).resolve().parent
MANIFEST = "mf-6ce81595eb93bb53ca255fe2"
BANNED = [
    "insur", "soc 2", "soc2", "iso 27001", "iso27001", "pci", "pen test",
    "dpa", "nist", "wipe", "data destruction", "chain of custody",
    "certif", "trailer", "$150", "locked", "ai implementation", "beyondsaas",
    "walk-in", "walk in", "monday", "5772", "calcutta", "warehouse",
    "drop off at our facility", "licensed and insured", "guaranteed",
    "free pickup for any", "no minimum", "lithium battery recycling",
    "we recycle lithium", "recycling service",
]


def die(msg, code):
    print("FAIL:", msg)
    sys.exit(code)


def main():
    required = [
        "draft.md", "report.md", "claim-ledger.md", "discovery-ledger.md",
        "staging-preview-url.md", "exact-copy-approval-queue.md",
    ]
    for name in required:
        if not (PKG / name).is_file():
            die(f"missing required file: {name}", 2)

    draft = (PKG / "draft.md").read_text()
    if not draft.startswith(f"manifest_id: {MANIFEST}"):
        die("draft.md does not open with the manifest_id echo", 1)

    words = len(draft.split())
    if not (900 <= words <= 1300):
        die(f"draft_words {words} outside 900-1300", 1)

    low = draft.lower()
    if "placement" not in low:
        die("draft.md has no placement section", 1)
    if "link map" not in low:
        die("draft.md has no link map section", 1)
    hits = sorted({b for b in BANNED if b in low})
    if hits:
        die("banned claims in draft.md: " + ", ".join(hits), 1)

    report = (PKG / "report.md").read_text()
    if not re.search(r"(?m)^Status:\s*COMPLETE\s*$", report, re.M):
        die("report.md has no Status: COMPLETE line", 1)
    if f"draft_words {words}" not in report:
        die(f"report.md does not quote measured draft_words {words}", 1)

    ledger = (PKG / "claim-ledger.md").read_text()
    if "| # | Claim in draft.md | Source | Fact ID / discovery |" not in ledger:
        die("claim-ledger.md missing the claim table header", 1)
    if "Uncited claims: 0" not in ledger:
        die("claim-ledger.md does not report zero uncited claims", 1)

    disc = (PKG / "discovery-ledger.md").read_text()
    if "Entries: 5" not in disc:
        die("discovery-ledger.md does not report 5 entries", 1)
    if "queries=5" not in disc:
        die("discovery-ledger.md does not state the query budget", 1)

    staging = (PKG / "staging-preview-url.md").read_text()
    if "NOT MEASURED" not in staging:
        die("staging-preview-url.md has no NOT MEASURED value", 1)

    print(f"PASS: package complete")
    print(f"draft_words {words} (band 900-1300)")
    print(f"manifest echo {MANIFEST}")
    print(f"sha256 draft.md {hashlib.sha256(draft.encode()).hexdigest()}")
    print(f"banned claims scanned in draft.md only: 0 hits")
    print(f"verifier exit 0")


if __name__ == "__main__":
    main()