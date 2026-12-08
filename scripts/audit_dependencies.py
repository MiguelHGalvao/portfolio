"""Consulta os avisos do PyPI para as versões exatas usadas no CI."""

import json
from pathlib import Path
from urllib.request import urlopen

lock = Path(__file__).resolve().parents[1] / "requirements-dev.txt"
issues = []
for line in lock.read_text().splitlines():
    package, version = line.split("==")
    with urlopen(f"https://pypi.org/pypi/{package}/{version}/json", timeout=15) as result:
        for advisory in json.load(result).get("vulnerabilities", []):
            if not advisory.get("withdrawn"):
                issues.append(f"{package} {version} · {advisory['id']}")
if issues:
    raise SystemExit("\n".join(issues))
print("Versões verificadas no PyPI sem avisos ativos.")
