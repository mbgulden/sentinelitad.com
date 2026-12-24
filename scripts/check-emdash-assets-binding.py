#!/usr/bin/env python3
"""Guard: EmDash worker wrangler config must declare the ASSETS binding.

Root cause 2026-12-24: sentinelitad-emdash{,-staging} were redeployed with
`unsafe.metadata.keep_assets: true` but no `assets.binding`. The EmDash
handler's fallbackToAssets() reads env.ASSETS.fetch, so every unmatched
route (e.g. bare /_emdash/api/) threw TypeError -> Cloudflare error 1101,
while matched API routes still returned 401.

Usage: check-emdash-assets-binding.py <wrangler.jsonc> [...]
Exit 1 if any config lacks assets.binding == "ASSETS".
"""
import json
import re
import sys


def load_jsonc(path):
    text = open(path).read()
    text = re.sub(r"//[^\n]*", "", text)
    text = re.sub(r",(\s*[}\]])", r"\1", text)
    return json.loads(text)


def check(path):
    cfg = load_jsonc(path)
    assets = cfg.get("assets") or {}
    if assets.get("binding") != "ASSETS":
        print(f"FAIL {path}: assets.binding is {assets.get('binding')!r}, must be 'ASSETS' "
              "(keep_assets alone drops env.ASSETS and 500s unmatched routes)")
        return False
    print(f"OK {path}: assets.binding=ASSETS")
    return True


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(0 if all(check(p) for p in sys.argv[1:]) else 1)
