#!/usr/bin/env python3
"""Template/style gate (Dec 27, 2026): every Sentinel page matches the
canonical template. Canonical = public/style.css "Secure Current" tokens
(= src/theme/tokens.ts) + site chrome. Blind spots: visual rendering,
EmDash-served live .com copy, JS-injected styles, contrast of text over
images/gradients (token pairs only)."""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOREIGN = ["#0f172a", "#1e293b", "#38bdf8", "#087f70", "#285fbd", "font-family: Inter", "Geist"]
TOKENS = {"--bg": "#F7FAFB", "--ink": "#071A2B", "--text": "#163B52",
          "--muted": "#54708A", "--line": "#C9D8DE", "--accent": "#3CC2D3"}

def lum(hexc):
    rgb = [int(hexc[i:i+2], 16) / 255 for i in (1, 3, 5)]
    rgb = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]

def contrast(a, b):
    la, lb = lum(a), lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)

def check(root=ROOT):
    errs = []
    css = (root / "public/style.css").read_text()
    theme = (root / "src/styles/theme.css").read_text()
    tokens = (root / "src/theme/tokens.ts").read_text()
    for name, val in TOKENS.items():
        if val.lower() not in css.lower():
            errs.append(f"style.css missing token {name} {val}")
        if val.lower() not in tokens.lower():
            errs.append(f"tokens.ts missing {val}")
        if val.lower() not in theme.lower():
            errs.append(f"theme.css diverges: missing {val}")
    for f in FOREIGN:
        if f.lower() in theme.lower():
            errs.append(f"theme.css foreign token/font {f}")
    for fg, bg in [("#163B52", "#F7FAFB"), ("#54708A", "#F7FAFB"),
                   ("#F7FAFB", "#071A2B"), ("#071A2B", "#ffffff")]:
        if contrast(fg, bg) < 4.5:
            errs.append(f"contrast {fg} on {bg} = {contrast(fg,bg):.2f} < 4.5")
    # Mobile nav mechanics must exist in canonical CSS/JS (Dec 27, 2026).
    nav_js = root / "public/nav.js"
    if not nav_js.exists():
        errs.append("public/nav.js missing (mobile nav mechanics)")
    else:
        js = nav_js.read_text()
        for needle in ("nav-toggle", "nav-open", "aria-expanded", "aria-controls", "Escape"):
            if needle not in js:
                errs.append(f"public/nav.js missing {needle}")
    for label, sheet in (("style.css", css), ("theme.css", theme)):
        for needle in (".nav-toggle", ".nav-open", "2.75rem"):
            if needle not in sheet:
                errs.append(f"{label} missing mobile-nav rule {needle}")
    pages = []
    for base in ("public", "staging"):
        pages += [p for p in sorted((root / base).rglob("*.html")) if "partials" not in p.parts]
    for p in pages:
        rel = p.relative_to(root).as_posix()
        t = p.read_text(errors="ignore")
        staging = "/staging/" in "/" + rel or rel.startswith("staging/")
        if "/style.css" not in t:
            errs.append(f"{rel}: no canonical /style.css")
        if not any(k in t for k in ("site-header", "site-nav", "topbar")):
            errs.append(f"{rel}: no site header chrome")
        if "<footer" not in t and "site-footer" not in t:
            errs.append(f"{rel}: no footer chrome")
        for f in FOREIGN[:5]:
            if f in t:
                errs.append(f"{rel}: foreign palette {f}")
        for s in re.findall(r"<style[^>]*>(.*?)</style>", t, re.S):
            if len(s) > 500:
                errs.append(f"{rel}: inline style block {len(s)}B > 500")
        if 'class="nav-toggle"' not in t or 'aria-expanded' not in t or 'aria-controls="primary-nav"' not in t:
            errs.append(f"{rel}: no mobile nav toggle (button/aria-expanded/aria-controls)")
        if 'id="primary-nav"' not in t:
            errs.append(f"{rel}: no primary-nav panel id")
        if "/nav.js" not in t:
            errs.append(f"{rel}: no /nav.js mobile nav script")
        if staging and "noindex" not in t:
            errs.append(f"{rel}: staging without noindex")
    for p in sorted((root / "src/pages").rglob("*.astro")):
        t = p.read_text(errors="ignore")
        if "BaseLayout" not in t and "PageFromContent" not in t:
            errs.append(f"{p.relative_to(root)}: Astro page without BaseLayout")
    return errs, len(pages)

if __name__ == "__main__":
    errs, n = check()
    for e in errs:
        print("FAIL", e)
    print(f"check-template: {n} pages, {len(errs)} errors")
    sys.exit(1 if errs else 0)
