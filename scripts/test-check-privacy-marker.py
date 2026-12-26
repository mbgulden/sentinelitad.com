#!/usr/bin/env python3
"""Known-bad / clean tests for check-privacy-marker.py.

The synthetic address is assembled by concatenation so this file itself
never contains a street-address-like string. The real marker is not used.
"""
import os
import subprocess
import sys
import tempfile

GATE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "check-privacy-marker.py")
SYNTHETIC = "123 " + "Example" + " Ave"  # known-bad fixture value


def run(args, env_extra=None):
    env = dict(os.environ)
    env.pop("PRIVACY_MARKER", None)
    if env_extra:
        env.update(env_extra)
    proc = subprocess.run([sys.executable, GATE] + args,
                          capture_output=True, text=True, env=env)
    return proc.returncode, proc.stdout + proc.stderr


def main():
    failures = []
    with tempfile.TemporaryDirectory() as tmp:
        bad = os.path.join(tmp, "bad")
        clean = os.path.join(tmp, "clean")
        os.makedirs(bad)
        os.makedirs(clean)
        with open(os.path.join(bad, "index.html"), "w") as fh:
            fh.write(f"<footer>Sentinel ITAD | {SYNTHETIC}, Meridian, Idaho</footer>\n")
        with open(os.path.join(clean, "index.html"), "w") as fh:
            fh.write("<footer>Sentinel ITAD | Meridian, Idaho</footer>\n")

        rc, out = run([bad])
        print(f"known-bad generic: exit={rc} (want 1)")
        if rc != 1 or SYNTHETIC in out:
            failures.append("known-bad generic")

        rc, out = run([clean], {"PRIVACY_MARKER": SYNTHETIC})
        print(f"clean with pattern: exit={rc} (want 0)")
        if rc != 0:
            failures.append("clean with pattern")

        rc, out = run([bad], {"PRIVACY_MARKER": SYNTHETIC})
        print(f"known-bad exact: exit={rc} (want 1)")
        if rc != 1 or SYNTHETIC in out:
            failures.append("known-bad exact")

        rc, out = run(["--require-pattern", clean])
        print(f"missing pattern fail-closed: exit={rc} (want 2)")
        if rc != 2:
            failures.append("missing pattern fail-closed")

        rc, out = run([os.path.join(tmp, "does-not-exist")])
        print(f"missing path: exit={rc} (want 2)")
        if rc != 2:
            failures.append("missing path")

    if failures:
        print("FAIL:", ", ".join(failures))
        return 1
    print("PASS: all gate tests")
    return 0


if __name__ == "__main__":
    sys.exit(main())
