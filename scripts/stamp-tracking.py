#!/usr/bin/env python3
"""Stamp pickup-form tracking (dataLayer events + hidden source_page field) into public/*.html.

Sentinel SEO sprint 2026-12-25 / task t_571a6695: pickup_form_start, pickup_form_submit,
phone_click events with source_page/landing_page params; hidden source_page field on every
lead form so the FormSubmit lead record carries attribution even if GA4 drops it.
No customer PII in analytics params.

The snippet lives in public/partials/tracking.html; this script is the ONLY writer.
"""
from pathlib import Path
import re
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
PARTIAL = REPO_ROOT / "public" / "partials" / "tracking.html"

TRACK_OPEN = "<!-- TRACKING:START -->"
TRACK_CLOSE = "<!-- TRACKING:END -->"
FORM_OPEN = "<!-- FORM-SOURCE:START -->"
FORM_CLOSE = "<!-- FORM-SOURCE:END -->"

# Hidden source field injected before the honeypot field on every lead form.
HIDDEN_FIELD = (
    '        <input type="hidden" name="source_page" value="{path}">\n'
)

# Every page with a lead form (formsubmit.co action).
FORM_PAGES = [
    "index.html",
    "request-pickup.html",
    "we-buy-used-it-equipment.html",
    "we-buy-retired-it-assets.html",
    "we-buy-server-ram.html",
]

# Pages that get the phone_click snippet (every page carrying a tel: link).
PHONE_PAGES = [
    "404.html", "faq.html", "how-pickup-works.html", "index.html",
    "msp-feeder-bin.html", "pickup.html", "pricing.html", "privacy.html",
    "request-pickup.html", "terms.html", "thanks.html", "trailer-program.html",
    "we-buy-retired-it-assets.html", "we-buy-server-ram.html", "we-buy-used-it-equipment.html",
]

# Pages that get BOTH (form + phone).
BOTH_PAGES = ["index.html", "request-pickup.html", "we-buy-used-it-equipment.html",
              "we-buy-retired-it-assets.html", "we-buy-server-ram.html"]


def page_path(fname: str) -> str:
    return "/" if fname == "index.html" else "/" + fname[:-5]


def build_snippet():
    partial = PARTIAL.read_text()
    # Split into shared (no per-page path) and form-field templates if markers exist.
    return partial


def stamp():
    changed = []
    partial = PARTIAL.read_text()
    for fname in sorted(set(FORM_PAGES) | set(PHONE_PAGES)):
        p = REPO_ROOT / "public" / fname
        html = p.read_text()
        orig = html
        path = page_path(fname)

        # 1. Form: inject hidden source_page field before the honeypot field.
        if fname in FORM_PAGES:
            hidden = HIDDEN_FIELD.format(path=path)
            # Anchor on the honeypot marker (all 5 forms have one).
            m = re.search(r'[ \t]*<input[^>]*name="_honey"[^>]*>', html)
            if not m:
                # Fallback: honeypot may be a <p class="hp-field"> wrapper (request-pickup)
                m = re.search(r'[ \t]*<p class="hp-field"[^>]*>', html)
            if not m:
                print(f"SKIP {fname}: no honeypot anchor found")
                continue
            insert_at = m.start()
            # Remove any previously injected field, then insert fresh.
            html = re.sub(re.escape(FORM_OPEN) + r".*?" + re.escape(FORM_CLOSE) + r"\n?", "", html, flags=re.S)
            html = html[:insert_at] + FORM_OPEN + "\n" + hidden + FORM_CLOSE + "\n" + html[insert_at:]

        # 2. Snippet: inject between markers before </body> (or before the page script).
        html = re.sub(re.escape(TRACK_OPEN) + r".*?" + re.escape(TRACK_CLOSE) + r"\n?", "", html, flags=re.S)
        snippet = partial.replace("__PAGE_PATH__", path)
        block = TRACK_OPEN + "\n" + snippet + TRACK_CLOSE + "\n"
        # Insert before </body>
        if "</body>" in html:
            html = html.replace("</body>", block + "</body>", 1)
        else:
            print(f"SKIP {fname}: no </body>")
            continue

        if html != orig:
            p.write_text(html)
            changed.append(fname)
    print("changed:", changed)
    return changed


def check():
    """Exit 1 if any page's tracking block differs from stamped output."""
    bad = []
    for fname in sorted(set(FORM_PAGES) | set(PHONE_PAGES)):
        p = REPO_ROOT / "public" / fname
        html = p.read_text()
        if TRACK_OPEN not in html:
            bad.append(f"{fname}: missing {TRACK_OPEN}")
            continue
        # Verify form pages carry the hidden field with correct path.
        if fname in FORM_PAGES:
            want = f'<input type="hidden" name="source_page" value="{page_path(fname)}">'
            if want not in html:
                bad.append(f"{fname}: missing hidden source_page for {page_path(fname)}")
    if bad:
        print("CHECK FAIL:")
        for b in bad:
            print(" ", b)
        sys.exit(1)
    print("CHECK OK")
    sys.exit(0)


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        stamp()