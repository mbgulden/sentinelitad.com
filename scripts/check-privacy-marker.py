#!/usr/bin/env python3
"""Deploy-time privacy marker gate for sentinelitad.com.

Fails (exit 1) if the privacy marker or any street-address-like string is
found in the scanned paths. Sentinel is a service-area business; no public
street address should ship in source or build output.

The exact marker value is never stored in this repo. Supply it via the
PRIVACY_MARKER environment variable (CI secret) or --pattern-file (a private
file outside the repo). With --require-pattern the gate fails closed
(exit 2) when no pattern is supplied.

Output lists file paths and counts only; matched text is never printed.
"""
import argparse
import os
import re
import sys

ADDRESS_RE = re.compile(
    r"\b\d{3,6}\s+[NSEW]?\s*[A-Z][a-z]+\s+"
    r"(?:Ave|Avenue|St|Street|Rd|Road|Dr|Drive|Ln|Lane|Blvd|Ct|Court)\b"
)
SKIP_DIRS = {".git", "node_modules", ".astro"}
SKIP_EXT = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".svg",
    ".woff", ".woff2", ".ttf", ".eot", ".pdf", ".zip", ".gz",
    ".mp4", ".webm", ".lock",
}


def iter_files(paths):
    for base in paths:
        if os.path.isfile(base):
            yield base
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
            for name in filenames:
                if os.path.splitext(name)[1].lower() in SKIP_EXT:
                    continue
                yield os.path.join(dirpath, name)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("paths", nargs="+", help="files/dirs to scan")
    ap.add_argument("--pattern-file", help="private file containing the marker")
    ap.add_argument("--require-pattern", action="store_true",
                    help="exit 2 if no exact pattern is supplied")
    args = ap.parse_args()

    pattern = os.environ.get("PRIVACY_MARKER", "").strip()
    if not pattern and args.pattern_file:
        try:
            with open(args.pattern_file) as fh:
                pattern = fh.read().strip()
        except OSError:
            pattern = ""
    if not pattern and args.require_pattern:
        print("privacy-gate: FAIL-CLOSED no marker pattern supplied "
              "(set PRIVACY_MARKER or --pattern-file)")
        return 2

    missing = [p for p in args.paths if not os.path.exists(p)]
    if missing:
        print("privacy-gate: FAIL missing scan path(s): " + ", ".join(missing))
        return 2

    hits = []
    scanned = 0
    for path in iter_files(args.paths):
        try:
            with open(path, errors="ignore") as fh:
                text = fh.read()
        except OSError:
            continue
        scanned += 1
        exact = text.count(pattern) if pattern else 0
        generic = len(ADDRESS_RE.findall(text))
        if exact or generic:
            hits.append((path, exact, generic))

    if hits:
        print(f"privacy-gate: FAIL {len(hits)} file(s) with marker/address hits "
              f"(scanned {scanned})")
        for path, exact, generic in hits:
            print(f"  {path}: exact={exact} address_like={generic}")
        return 1
    print(f"privacy-gate: PASS scanned {scanned} file(s), "
          f"exact_pattern={'yes' if pattern else 'no'}, hits=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
