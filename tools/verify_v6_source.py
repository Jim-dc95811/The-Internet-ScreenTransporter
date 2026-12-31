"""Verify the exact V6 source snapshot: integrity and syntax checks."""
import argparse
import ast
import hashlib
from pathlib import Path
import sys
import tempfile
from email.message import Message

ROOT = Path(__file__).resolve().parents[1] / "source" / "v6-broadcaster"

def verify():
    count = 0
    python_count = 0
    for line in (ROOT / "SOURCE-SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        expected, relative = line.split("  ", 1)
        target = ROOT / relative
        data = target.read_bytes()
        if hashlib.sha256(data).hexdigest() != expected:
            raise SystemExit(f"SHA-256 mismatch: {relative}")
        count += 1
        if target.suffix == ".py":
            ast.parse(data, filename=relative)
            python_count += 1
    if count != 27 or python_count != 17:
        raise SystemExit(f"Unexpected snapshot file count: {count}/{python_count}")
    print(f"Verified {count} source/notice/asset hashes; parsed {python_count} Python files.")

if __name__ == "__main__":
    verify()
