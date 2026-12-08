"""Sincronização opcional. O build só lê o cache disponível."""

import json
import os
import tempfile
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

from .content import ROOT, entries, repo_url

CACHE = ROOT / ".cache" / "github"


def cached(repo, directory=CACHE):
    repo_url(repo)
    try:
        value = json.loads((directory / f"{repo}.json").read_text(encoding="utf-8"))
        return value if isinstance(value, dict) and value.get("name") == repo else {}
    except (OSError, ValueError):
        return {}


def fetch(url):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "portfolio-build"}
    if token := os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    with urlopen(Request(url, headers=headers), timeout=8) as response:
        return json.load(response)


def sync(repo, directory=CACHE, request=fetch):
    url = repo_url(repo)
    endpoint = url.replace("github.com/", "api.github.com/repos/")
    temp = None
    try:
        info = request(endpoint)
        if info["private"] or info["html_url"].lower() != url.lower():
            raise ValueError("Repositório fora da seleção pública")
        data = {
            key: info.get(key)
            for key in (
                "name",
                "description",
                "html_url",
                "updated_at",
                "archived",
                "topics",
            )
        }
        data["languages"] = sorted(request(endpoint + "/languages"))
        directory.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(
            mode="w", dir=directory, delete=False, encoding="utf-8"
        ) as output:
            temp = Path(output.name)
            json.dump(data, output, ensure_ascii=False)
        temp.replace(directory / f"{repo}.json")
        return data
    except (OSError, URLError, ValueError, KeyError, TypeError):
        return cached(repo, directory)
    finally:
        if temp:
            temp.unlink(missing_ok=True)


if __name__ == "__main__":
    for project in entries("projects"):
        print(
            project["repo"],
            "metadados disponíveis" if sync(project["repo"]) else "sem cache",
        )
