"""Confere assinaturas conhecidas sem imprimir valores encontrados."""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATTERNS = [
    rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
    rb"gh[pousr]_[A-Za-z0-9]{32,}",
    rb"AKIA[A-Z0-9]{16}",
    rb"github_pat_[A-Za-z0-9_]{70,}",
]


def inspect():
    files = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    paths = [ROOT / name for name in files if name]
    paths.extend((ROOT / "dist").rglob("*"))
    problems = []
    for path in paths:
        if not path.is_file():
            continue
        if path.name.startswith(".env") or path.suffix.lower() in {".pem", ".key", ".pfx", ".bak"}:
            problems.append(path)
        data = path.read_bytes()
        if any(re.search(p, data) for p in PATTERNS):
            problems.append(path)
        if path.is_relative_to(ROOT / "dist") and path.suffix == ".html":
            if re.search(rb"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b|[A-Za-z]:\\Users\\", data, re.I):
                problems.append(path)
    return set(problems)


if __name__ == "__main__":
    issues = inspect()
    for path in issues:
        print("Revisar", path.relative_to(ROOT))
    sys.exit(bool(issues))
