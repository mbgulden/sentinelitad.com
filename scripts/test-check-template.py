#!/usr/bin/env python3
"""Known-bad fixture: a slate-palette page without chrome must FAIL."""
import shutil, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
with tempfile.TemporaryDirectory() as td:
    td = Path(td)
    for d in ("public/staging/bad", "src/styles", "src/theme", "src/pages", "scripts"):
        (td / d).mkdir(parents=True)
    shutil.copy(ROOT / "public/style.css", td / "public/style.css")
    shutil.copy(ROOT / "src/styles/theme.css", td / "src/styles/theme.css")
    shutil.copy(ROOT / "src/theme/tokens.ts", td / "src/theme/tokens.ts")
    shutil.copy(ROOT / "scripts/check-template.py", td / "scripts/check-template.py")
    shutil.copy(ROOT / "public/nav.js", td / "public/nav.js")
    (td / "public/staging/bad/index.html").write_text(
        '<html><head><style>:root{--bg:#0f172a}body{background:#1e293b}</style></head>'
        '<body><h1>Bad</h1></body></html>')
    r = subprocess.run([sys.executable, str(td / "scripts/check-template.py")],
                       capture_output=True, text=True)
    assert r.returncode == 1, r.stdout
    assert "foreign palette" in r.stdout and "no canonical" in r.stdout, r.stdout
    assert "no mobile nav toggle" in r.stdout, r.stdout
print("test-check-template: known-bad rejected OK")
