import json
import re
from pathlib import Path
from urllib.parse import urlsplit

from markdown_it import MarkdownIt
from markupsafe import Markup

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
CLASSES = (
    "Conhecimento prático",
    "Em aprendizado",
    "Formação acadêmica ou profissional",
    "Experiência em projetos",
    "Interesse futuro",
)


def read(name):
    return json.loads((CONTENT / f"{name}.json").read_text(encoding="utf-8"))


def entries(name):
    items = read(name)
    seen = set()
    for item in items:
        slug = item["slug"]
        if not SLUG.fullmatch(slug) or slug in seen:
            raise ValueError(f"Slug inválido ou repetido: {slug}")
        seen.add(slug)
    return items


def markdown(name, slug):
    if name not in {"projects", "articles"} or not SLUG.fullmatch(slug):
        raise ValueError("Caminho inválido")
    source = (CONTENT / name / f"{slug}.md").read_text(encoding="utf-8")
    parser = MarkdownIt("commonmark", {"html": False})
    # Apenas texto formatado e estrutura. Links oficiais vêm dos dados validados.
    parser.disable(["image", "link", "autolink", "linkify"])
    return Markup(parser.render(source))


def repo_url(name):
    if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
        raise ValueError("Repositório inválido")
    return f"https://github.com/MiguelHGalvao/{name}"


def public_url(value, host):
    url = urlsplit(value)
    if url.scheme != "https" or url.netloc != host or not url.path.startswith("/"):
        raise ValueError(f"URL inválida para {host}")
    return value
