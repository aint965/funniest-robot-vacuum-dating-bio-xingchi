#!/usr/bin/env python3
"""Verify the Funniest Robot Vacuum Dating Bio entry against the gate.

Runs main.py twice with a temp OUTPUT_DIR and asserts:
- entry.txt exists
- decodes as UTF-8
- 1-160 characters, not only whitespace
- exactly one line
- deterministic across two runs (byte-identical)
"""

import os
import subprocess
import sys
import tempfile

REPO_DIR = os.path.dirname(os.path.abspath(__file__))


def run_once(output_dir: str) -> bytes:
    env = dict(os.environ, OUTPUT_DIR=output_dir)
    result = subprocess.run(
        [sys.executable, os.path.join(REPO_DIR, "main.py")],
        env=env,
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert result.returncode == 0, f"main.py failed: {result.stderr}"
    path = os.path.join(output_dir, "entry.txt")
    assert os.path.isfile(path), "entry.txt missing"
    with open(path, "rb") as f:
        return f.read()


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        first = run_once(os.path.join(tmp, "run1"))
        second = run_once(os.path.join(tmp, "run2"))
        assert first == second, "not deterministic: two runs differ"
        text = first.decode("utf-8")  # raises if not valid UTF-8
        assert 1 <= len(text) <= 160, f"length {len(text)} outside 1-160"
        assert text.strip(), "entry is only whitespace"
        assert text.count("\n") <= 1, "more than one line"
        assert text.strip().count("\n") == 0, "more than one line of text"
        print(f"PASS: {len(text)} chars, {len(first)} bytes, one line, deterministic")
        print(repr(text))


if __name__ == "__main__":
    main()
