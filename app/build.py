"""python -m app.build [--production]. O preview é o padrão."""

import argparse
import os
import re
import shutil
import tempfile
from pathlib import Path
from xml.etree import ElementTree as ET
from datetime import UTC, date, datetime
from email.utils import format_datetime

from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape

from .content import ROOT, CLASSES, entries, markdown, public_url, read, repo_url
from .github import cached

DOMAIN = "https://miguelgalvao.com.br"
LOCALE = "pt-BR"
STATIC = ROOT / "app/static"


def build(out, production=False):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    # Exclusão de páginas antigas limitada aos arquivos do manifesto gerado.
    manifest = out / ".build-files"
    previous = manifest.read_text().splitlines() if manifest.exists() else []
    profile = read("profile")
    public_url(profile["github"], "github.com")
    public_url(profile["linkedin"], "www.linkedin.com")
    if profile.get("email") and not re.fullmatch(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", profile["email"]
    ):
        raise ValueError("E-mail de contato inválido")
    skills = read("skills")
    if set(skills) != set(CLASSES) or any(
        not isinstance(values, list) for values in skills.values()
    ):
        raise ValueError("Classificação de competências inválida")
    projects = entries("projects")
    articles = [a for a in entries("articles") if a["published"] is True]
    pages = read("pages")
    beacon = os.getenv("CF_ANALYTICS_SITE_ID", "") if production else ""
    if beacon and not re.fullmatch("[0-9a-f]{32}", beacon):
        raise ValueError("Identificador público de analytics inválido")
    routes = []
    for key, title, description in pages:
        if key and (not re.fullmatch(r"[a-z0-9-]+", key) or any(r["key"] == key for r in routes)):
            raise ValueError("Rota inválida ou duplicada")
        path = "/404.html" if key == "404" else (f"/{key}/" if key else "/")
        routes.append(dict(path=path, key=key, title=title, description=description))
    for group, items, folder in (
        ("projetos", projects, "projects"),
        ("artigos", articles, "articles"),
    ):
        for item in items:
            if folder == "projects":
                repo_url(item["repo"])
            else:
                date.fromisoformat(item["date"])
            routes.append(
                dict(
                    path=f"/{group}/{item['slug']}/",
                    key=group + "-item",
                    title=item["title"],
                    description=item["description"],
                    item=item,
                    body=markdown(folder, item["slug"]),
                )
            )
    index = [r for r in routes if r["key"] != "404"]
    env = Environment(
        loader=FileSystemLoader(ROOT / "app/templates"),
        autoescape=select_autoescape(["html"]),
        undefined=StrictUndefined,
    )
    env.globals.update(
        beacon=beacon,
        profile=profile,
        education=read("education"),
        projects=projects,
        articles=articles,
        skills=skills,
        lab=read("lab"),
        index=index,
        domain=DOMAIN,
        locale=LOCALE,
        production=production,
        repo_url=repo_url,
        cached=cached,
    )
    # Preparar todo o novo conteúdo antes de substituir o build anterior.
    with tempfile.TemporaryDirectory(dir=out.parent) as stage:
        target = Path(stage)
        shutil.copytree(STATIC, target / "assets")
        for route in routes:
            dest = target / route["path"].lstrip("/")
            if route["key"] != "404":
                dest = dest / "index.html"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(env.get_template("page.html").render(**route), encoding="utf-8")
        sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
        for route in index:
            ET.SubElement(ET.SubElement(sitemap, "url"), "loc").text = DOMAIN + route["path"]
        ET.ElementTree(sitemap).write(
            target / "sitemap.xml", encoding="utf-8", xml_declaration=True
        )
        rss = ET.Element("rss", version="2.0")
        channel = ET.SubElement(rss, "channel")
        for tag, val in {
            "title": "Artigos de Miguel Galvão",
            "description": "Publicações sobre programação e dados.",
            "link": DOMAIN + "/artigos/",
            "language": LOCALE,
        }.items():
            ET.SubElement(channel, tag).text = val
        for article in sorted(articles, key=lambda a: a["date"], reverse=True):
            node = ET.SubElement(channel, "item")
            url = DOMAIN + "/artigos/" + article["slug"] + "/"
            for tag, val in {
                "pubDate": format_datetime(
                    datetime.fromisoformat(article["date"]).replace(tzinfo=UTC)
                ),
                "title": article["title"],
                "description": article["description"],
                "link": url,
                "guid": url,
            }.items():
                ET.SubElement(node, tag).text = val
        ET.ElementTree(rss).write(target / "rss.xml", encoding="utf-8", xml_declaration=True)
        (target / "robots.txt").write_text(
            "User-agent: *\n"
            + (
                "Allow: /\nSitemap: " + DOMAIN + "/sitemap.xml\n" if production else "Disallow: /\n"
            ),
            encoding="utf-8",
        )
        headers = (ROOT / "config/headers.txt").read_text(encoding="utf-8")
        if beacon:
            headers = headers.replace(
                "script-src 'self'", "script-src 'self' https://static.cloudflareinsights.com"
            )
            headers = headers.replace(
                "connect-src 'self'", "connect-src 'self' https://cloudflareinsights.com"
            )
        if not production:
            headers += "  X-Robots-Tag: noindex, nofollow\n"
        (target / "_headers").write_text(headers, encoding="utf-8")
        (target / ".nojekyll").touch()
        files = sorted(p.relative_to(target).as_posix() for p in target.rglob("*") if p.is_file())
        for name in files:
            dest = out / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            (target / name).replace(dest)
        for stale in set(previous) - set(files):
            path = (out / stale).resolve()
            if path.is_relative_to(out.resolve()) and path.is_file():
                path.unlink()
        manifest.write_text("\n".join(files), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--production", action="store_true")
    build(ROOT / "dist", parser.parse_args().production)
