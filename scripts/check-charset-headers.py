#!/usr/bin/env python3
"""GB-1-013 checker: public/_headers must declare charset=utf-8 for every
live HTML route (extensionless + .html) and the text assets, with the
correct media type. Exit 1 on any gap. --selftest proves it fails on a
known-bad fixture (missing charset / wrong media type)."""
import re, sys
from pathlib import Path

ROUTES = ["/", "/msp-feeder-bin", "/how-pickup-works", "/trailer-program",
          "/pricing", "/faq", "/we-buy-used-it-equipment",
          "/we-buy-retired-it-assets", "/we-buy-server-ram",
          "/request-pickup", "/pickup", "/terms", "/privacy", "/contact",
          "/thanks", "/*.html"]
ASSETS = {"/robots.txt": "text/plain", "/llms.txt": "text/plain",
          "/style.css": "text/css", "/sitemap.xml": "application/xml"}

def parse(text):
    rules, current = {}, None
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if not line[0].isspace():
            current = line.strip(); rules[current] = {}
        elif current and ":" in line:
            k, v = line.strip().split(":", 1)
            rules[current][k.strip().lower()] = v.strip()
    return rules

def check(text):
    rules, errors = parse(text), []
    for route in ROUTES:
        ct = rules.get(route, {}).get("content-type", "")
        if ct.lower() != "text/html; charset=utf-8":
            errors.append(f"{route}: Content-Type {ct!r} != text/html; charset=utf-8")
    for route, media in ASSETS.items():
        ct = rules.get(route, {}).get("content-type", "")
        if ct.lower() != f"{media}; charset=utf-8":
            errors.append(f"{route}: Content-Type {ct!r} != {media}; charset=utf-8")
    if "/*" in rules and "content-type" in rules["/*"]:
        errors.append("/* blanket Content-Type would break binary assets")
    return errors

if __name__ == "__main__":
    if "--selftest" in sys.argv:
        bad = "/\n  Content-Type: text/html\n/style.css\n  Content-Type: text/html; charset=utf-8\n"
        assert check(bad), "selftest: known-bad fixture must fail"
        print("selftest ok: known-bad fixture rejected")
        sys.exit(0)
    path = Path(__file__).resolve().parent.parent / "public" / "_headers"
    errors = check(path.read_text())
    if errors:
        print("\n".join(errors)); sys.exit(1)
    print(f"ok: {len(ROUTES)} HTML routes + {len(ASSETS)} text assets declare charset=utf-8")
