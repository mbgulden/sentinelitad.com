#!/usr/bin/env python3
"""Staging pages must be noindex,nofollow and use root-absolute links.

Relative href/src under /staging/<slug>/ resolve inside the staging folder
and 404 (stylesheet, pickup buttons). Staging pages are public on
pages.dev, so every one must carry meta robots noindex,nofollow; the
/staging/* X-Robots-Tag rule in public/_headers is the second layer.
"""
import pathlib, re, sys

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(".")
REL = re.compile(r"""(?:href|src)\s*=\s*["']([^"']*)["']""")
OK = re.compile(r"(https?:|/|#|mailto:|tel:|data:|javascript:|\{)")

def check(root):
    errors = []
    for sub in ("public/staging", "staging", "dist/staging"):
        base = root / sub
        if not base.exists():
            continue
        for p in sorted(base.rglob("*.html")):
            t = p.read_text(errors="ignore")
            if "<html" not in t.lower():
                continue
            if not re.search(r'<meta[^>]+name=["\']robots["\'][^>]+noindex', t, re.I):
                errors.append(f"{p}: missing meta robots noindex")
            for m in REL.findall(t):
                if m and not OK.match(m):
                    errors.append(f"{p}: relative link {m!r} breaks under /staging/")
    # Astro staging pages: BaseLayout must auto-noindex /staging/*
    layout = root / "src/layouts/BaseLayout.astro"
    astro_staging = root / "src/pages/staging"
    if astro_staging.exists() and any(astro_staging.rglob("*.astro")):
        lt = layout.read_text(errors="ignore") if layout.exists() else ""
        if "noindex" not in lt or "/staging" not in lt:
            errors.append("src/layouts/BaseLayout.astro: no /staging/ auto-noindex")
        for p in sorted(astro_staging.rglob("*.astro")):
            for m in REL.findall(p.read_text(errors="ignore")):
                if m and not OK.match(m):
                    errors.append(f"{p}: relative link {m!r}")
    headers = root / "public/_headers"
    ht = headers.read_text(errors="ignore") if headers.exists() else ""
    if not re.search(r"^/staging/\*\s*\n\s+X-Robots-Tag:\s*noindex", ht, re.M):
        errors.append("public/_headers: missing /staging/* X-Robots-Tag noindex rule")
    return errors

if __name__ == "__main__":
    errs = check(ROOT)
    for e in errs:
        print("FAIL", e)
    print(f"check-staging-pages: {len(errs)} errors")
    sys.exit(1 if errs else 0)
