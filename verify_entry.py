#!/usr/bin/env python3
"""Script-verify the entry: determinism (two runs, byte-identical) + gate.

Gate (kit RULES.txt): /output/entry.txt is UTF-8 text of 1 to 140
characters, not only white space.
"""

import hashlib
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def run(out_dir):
    env = dict(os.environ, OUTPUT_DIR=out_dir)
    subprocess.run([sys.executable, os.path.join(HERE, "main.py")],
                   check=True, env=env)
    with open(os.path.join(out_dir, "entry.txt"), "rb") as f:
        return f.read()


def main() -> int:
    with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
        b1, b2 = run(d1), run(d2)
    assert b1 == b2, "runs differ"
    text = b1.decode("utf-8")
    checks = {
        "deterministic (byte-identical runs)": b1 == b2,
        "utf-8 decodable": True,
        "chars 1-140": 1 <= len(text) <= 140,
        "not only whitespace": bool(text.strip()),
        "single line": "\n" not in text,
    }
    print(f"entry: {text!r}")
    print(f"chars={len(text)} bytes={len(b1)} words={len(text.split())} "
          f"sha256={hashlib.sha256(b1).hexdigest()}")
    ok = True
    for name, passed in checks.items():
        print(f"[{'PASS' if passed else 'FAIL'}] {name}")
        ok = ok and passed
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
