#!/usr/bin/env python3
"""Guard: pages.dev root must serve the default-branch tree.

Root sentinel pages exist only on ned/initial-website; if an old branch
tree becomes root (hardcoded --branch deploy), they 404. Exit 1 = alert.
Marker pattern via PRIVACY_MARKER env when set (counts only, never printed).
"""
import os, re, sys, urllib.request, urllib.error

BASE = os.environ.get("PAGES_ROOT_BASE", "https://sentinelitad-com.pages.dev")
PATHS = ["/", "/staging/pool-sen-1364/", "/staging/pool-sen-1366/"]

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")

def check(fetch_fn, marker=None):
    bad = []
    rx = re.compile(marker, re.I) if marker else None
    for p in PATHS:
        code, body = fetch_fn(BASE + p)
        hits = len(rx.findall(body)) if rx else 0
        print(BASE + p, code, len(body), "marker", hits)
        if code != 200 or hits:
            bad.append(p)
    return bad

def self_test():
    clean = lambda u: (200, "<html>Treasure Valley</html>")
    assert check(clean, r"SECRETSTREET") == []
    old_root = lambda u: (404, "not found") if "1364" in u or "1366" in u else (200, "x")
    assert len(check(old_root)) == 2
    marked = lambda u: (200, "SECRETSTREET")
    assert len(check(marked, r"SECRETSTREET")) == 3
    print("self-test PASS (clean ok, old-root 404 caught, marker caught)")
    return 0

if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    bad = check(fetch, os.environ.get("PRIVACY_MARKER") or None)
    if bad:
        print("ALERT root tree wrong or marker present:", bad)
        sys.exit(1)
    print("pages root guard PASS")
