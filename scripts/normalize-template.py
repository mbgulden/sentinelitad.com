#!/usr/bin/env python3
"""Normalize every Sentinel page onto the canonical template (Dec 27, 2026).

Canonical = public/style.css ("Secure Current") + public/partials chrome.
Body copy is never touched: only <head> style/font links, foreign inline
<style> blocks, missing header/footer chrome, and the staging body class.
Idempotent.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700;800'
         '&family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@500;700&display=swap" rel="stylesheet">')
HEADER = """<header class="site-header">
  <a class="brand" href="/" aria-label="Sentinel ITAD home"><img class="brand-logo" src="/assets/logo.svg" alt="" width="32" height="32"><span>Sentinel ITAD</span></a>
  <button class="nav-toggle" type="button" aria-label="Menu" aria-expanded="false" aria-controls="primary-nav"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  <nav id="primary-nav" aria-label="Primary navigation">
    <a href="/#services">Services</a>
    <a href="/msp-feeder-bin.html">MSP bins</a>
    <a href="/how-pickup-works.html">Pickup process</a>
    <a href="/we-buy-used-it-equipment.html">We buy gear</a>
    <a href="/faq.html">FAQ</a>
    <a href="/#contact">Contact</a>
  </nav>
  <a class="nav-cta" href="/request-pickup">Request pickup</a>
</header>"""
NAV_BUTTON = '<button class="nav-toggle" type="button" aria-label="Menu" aria-expanded="false" aria-controls="primary-nav"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>'
NAV_LINKS = """<nav id="primary-nav" aria-label="Primary navigation">
    <a href="/#services">Services</a>
    <a href="/msp-feeder-bin.html">MSP bins</a>
    <a href="/how-pickup-works.html">Pickup process</a>
    <a href="/we-buy-used-it-equipment.html">We buy gear</a>
    <a href="/faq.html">FAQ</a>
    <a href="/#contact">Contact</a>
  </nav>"""
FOOTER = """<footer>
  <p>© 2026 Sentinel IT Asset Disposal and Logistics · Meridian, Idaho</p>
  <p><a href="/terms">Terms</a> · <a href="/privacy">Privacy</a> · <a href="mailto:team@sentinelitad.com">team@sentinelitad.com</a> · <a href="tel:+18084981125">808-498-1125</a></p>
</footer>"""
FOREIGN = re.compile(r'#0f172a|#1e293b|#38bdf8|#087f70|#285fbd|:root\s*\{|body\s*\{|font-family:\s*system-ui', re.I)

def pages():
    out = []
    for base in ("public", "staging"):
        for p in sorted((ROOT / base).rglob("*.html")):
            if "partials" in p.parts:
                continue
            out.append(p)
    return out

def normalize(p: Path) -> bool:
    t = orig = p.read_text(errors="ignore")
    rel = p.relative_to(ROOT).as_posix()
    staging = "/staging/" in "/" + rel or rel.startswith("staging/")
    # 1. Drop foreign inline style blocks (own palette / body / :root rules).
    t = re.sub(r'<style[^>]*>(.*?)</style>',
               lambda m: "" if FOREIGN.search(m.group(1)) or len(m.group(1)) > 500 else m.group(0),
               t, flags=re.S)
    # 1b. Strip inline style attributes carrying the foreign palette.
    t = re.sub(r'\sstyle="[^"]*(?:#0f172a|#1e293b|#38bdf8)[^"]*"', "", t, flags=re.I)
    # 2. Canonical fonts: replace any Google Fonts link, else insert.
    if "fonts.googleapis.com/css2" in t:
        t = re.sub(r'<link[^>]+fonts\.googleapis\.com/css2[^>]*>', FONTS, t)
    elif "</head>" in t:
        t = t.replace("</head>", FONTS + "\n</head>", 1)
    # 3. Canonical stylesheet, root-absolute.
    t = re.sub(r'<link[^>]+href="(?:\./|\.\./)*style\.css"[^>]*>', '<link rel="stylesheet" href="/style.css">', t)
    if "/style.css" not in t and "</head>" in t:
        t = t.replace("</head>", '<link rel="stylesheet" href="/style.css">\n</head>', 1)
    # 4. Staging: noindex + staging-page body class (scopes staging CSS).
    if staging:
        if "noindex" not in t and "</head>" in t:
            t = t.replace("</head>", '<meta name="robots" content="noindex,nofollow">\n</head>', 1)
        t = re.sub(r'<body(?![^>]*class=)([^>]*)>', r'<body class="staging-page"\1>', t, count=1)
        t = re.sub(r'<body([^>]*class=")(?![^"]*staging-page)', r'<body\1staging-page ', t, count=1)
    # 5. Chrome: canonical header/footer where missing or foreign plain header/nav.
    has_header = any(k in t for k in ("site-header", "site-nav", "topbar"))
    if not has_header:
        t = re.sub(r'<header[^>]*>.*?</header>', HEADER, t, count=1, flags=re.S) \
            if "<header" in t else re.sub(r'(<body[^>]*>)', r'\1\n' + HEADER, t, count=1)
    if "<footer" not in t and "site-footer" not in t:
        t = t.replace("</body>", FOOTER + "\n</body>", 1) if "</body>" in t else t + FOOTER
    # 6. Chrome belongs to the page, not inside a narrow content container.
    m = re.search(r'<header class="site-header">.*?</header>', t, re.S)
    if m and re.search(r'<div class="(?:container|wrap)"[^>]*>\s*$', t[:m.start()]):
        header = m.group(0)
        t = t[:m.start()] + t[m.end():]
        t = re.sub(r'(<body[^>]*>(?:\s*<div class="staging-banner">.*?</div>)?)',
                   lambda mm: mm.group(1) + "\n" + header, t, count=1, flags=re.S)

    # 7. Mobile nav on every page (Dec 27, 2026): static 44px toggle button
    #    + primary-nav panel id + canonical /nav.js mechanics. Pages whose
    #    header has no nav links get the canonical nav; a header with no
    #    nav at all gets the canonical header below its topbar.
    if not re.search(r'<nav[^>]*>\s*(?:<button[^>]*>.*?</button>\s*)?<a ', t, re.S) and "nav-links" not in t:
        if 'class="site-header"' in t:
            t = t.replace('<a class="nav-cta"', NAV_BUTTON + "\n  " + NAV_LINKS + '\n  <a class="nav-cta"', 1)
        else:
            t = re.sub(r'(<body[^>]*>)', r'\1\n' + HEADER, t, count=1)
    # Panel id: nav-links div wins, else first nav in the header region.
    if 'id="primary-nav"' not in t:
        if 'class="nav-links"' in t:
            t = t.replace('class="nav-links"', 'class="nav-links" id="primary-nav"', 1)
        else:
            t = re.sub(r'<nav(?![^>]*\bid=)([^>]*)>', r'<nav id="primary-nav"\1>', t, count=1)
    # Toggle button: wire an existing dialect button, else insert before panel.
    if 'class="nav-toggle"' in t:
        def wire(m):
            tag = m.group(0)
            if 'type=' not in tag: tag = tag.replace('<button', '<button type="button"', 1)
            if 'aria-expanded' not in tag: tag = tag[:-1] + ' aria-expanded="false">'
            if 'aria-controls' not in tag: tag = tag[:-1] + ' aria-controls="primary-nav">'
            if 'aria-label' not in tag: tag = tag[:-1] + ' aria-label="Menu">'
            return tag
        t = re.sub(r'<button[^>]*class="nav-toggle"[^>]*>', wire, t, count=1)
    elif 'id="primary-nav"' in t:
        t = re.sub(r'(<(?:nav|div)[^>]*id="primary-nav")', NAV_BUTTON + r'\n  \1', t, count=1)
    if '/nav.js' not in t:
        t = t.replace('</body>', '<script src="/nav.js" defer></script>\n</body>', 1) if '</body>' in t else t + '<script src="/nav.js" defer></script>'
    if t != orig:
        p.write_text(t)
        return True
    return False

if __name__ == "__main__":
    changed = [p.relative_to(ROOT).as_posix() for p in pages() if normalize(p)]
    print(f"normalized {len(changed)} pages")
    for c in changed:
        print(" ", c)
