#!/usr/bin/env python3
import json
import subprocess
import sys
import tempfile
import os

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check-emdash-assets-binding.py")

CASES = [
    ("known-bad keep_assets only", {"name": "x", "unsafe": {"metadata": {"keep_assets": True}}}, 1),
    ("known-bad no assets", {"name": "x"}, 1),
    ("known-good binding", {"name": "x", "assets": {"binding": "ASSETS", "directory": "../assets"}}, 0),
]

failed = 0
for label, cfg, want in CASES:
    with tempfile.NamedTemporaryFile("w", suffix=".jsonc", delete=False) as f:
        json.dump(cfg, f)
        path = f.name
    rc = subprocess.run([sys.executable, SCRIPT, path], capture_output=True, text=True).returncode
    os.unlink(path)
    status = "PASS" if rc == want else "FAIL"
    if rc != want:
        failed += 1
    print(f"{status} {label}: exit {rc}, want {want}")
sys.exit(1 if failed else 0)
