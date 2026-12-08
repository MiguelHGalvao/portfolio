import json
from html.parser import HTMLParser
from xml.etree import ElementTree as ET
from urllib.parse import urlsplit

import pytest

from app import build as generator, content
from app.github import sync, cached


class Elements(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.tags = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    def find(self, tag):
        return [attrs for name, attrs in self.tags if name == tag]


def test_pages(site):
    pages = list(site.rglob("*.html"))
    assert len(pages) >= 15
    for page in pages:
        tags = Elements(page.read_text("utf8"))
        assert len(tags.find("main")) == len(tags.find("h1")) == len(tags.find("title")) == 1
        assert all("alt" in img for img in tags.find("img"))
        assert tags.find("html")[0]["lang"] == "pt-BR"
        canonical = next(link["href"] for link in tags.find("link") if link["rel"] == "canonical")
        path = "/" + page.relative_to(site).as_posix().removesuffix("index.html")
        assert canonical == generator.DOMAIN + path
        assert any(m.get("name") == "description" and m["content"] for m in tags.find("meta"))
        assert any(
            m.get("name") == "robots" and "noindex" in m["content"] for m in tags.find("meta")
        )
        for _, attrs in tags.tags:
            for key in ("href", "src"):
                if key not in attrs:
                    continue
                url = urlsplit(attrs[key])
                if url.scheme:
                    assert url.scheme in ("https", "mailto")
                elif url.path:
                    target = site / url.path.lstrip("/")
                    assert (target / "index.html" if target.is_dir() else target).is_file(), attrs
                elif url.fragment:
                    assert any(a.get("id") == url.fragment for _, a in tags.tags)


def test_xml_and_production(tmp_path):
    generator.build(tmp_path, production=True)
    locs = [e.text for e in ET.parse(tmp_path / "sitemap.xml").iterfind(".//{*}loc")]
    assert len(locs) == len(set(locs)) == len(list(tmp_path.rglob("*.html"))) - 1
    assert generator.DOMAIN + "/404.html" not in locs
    assert "Allow: /" in (tmp_path / "robots.txt").read_text()
    assert 'name="robots"' not in (tmp_path / "index.html").read_text("utf8")
    assert ET.parse(tmp_path / "rss.xml").find("channel/title") is not None


def test_article_lifecycle(tmp_path, monkeypatch):
    articles = [
        {
            "slug": "ensaio",
            "title": "Teste",
            "date": "2026-11-01",
            "description": "Teste de renderização",
            "category": "Estudos",
            "published": True,
        }
    ]
    original = generator.entries
    monkeypatch.setattr(
        generator, "entries", lambda name: articles if name == "articles" else original(name)
    )
    monkeypatch.setattr(generator, "markdown", lambda *args: "Teste")
    generator.build(tmp_path)
    assert (tmp_path / "artigos/ensaio/index.html").is_file()
    assert ET.parse(tmp_path / "rss.xml").findtext("channel/item/title") == "Teste"
    articles[0]["published"] = False
    generator.build(tmp_path)
    assert not (tmp_path / "artigos/ensaio/index.html").exists()
    assert not ET.parse(tmp_path / "rss.xml").findall("channel/item")


def test_content_and_slugs(monkeypatch):
    assert tuple(content.read("skills")) == content.CLASSES
    for p in content.entries("projects"):
        assert p["role"] and p["credit"] and p["tech"] and p["period"]
        assert content.repo_url(p["repo"]).endswith("/" + p["repo"])
    monkeypatch.setattr(content, "read", lambda name: [{"slug": "a"}, {"slug": "a"}])
    with pytest.raises(ValueError):
        content.entries("projects")
    with pytest.raises(ValueError):
        content.repo_url("../private")


def test_markdown(tmp_path, monkeypatch):
    monkeypatch.setattr(content, "CONTENT", tmp_path)
    (tmp_path / "articles").mkdir()
    (tmp_path / "articles/test.md").write_text(
        "## Texto\n\n**Forte** <img src=x> [a](javascript:test)", encoding="utf8"
    )
    result = content.markdown("articles", "test")
    assert "<h2>Texto</h2>" in result and "<strong>Forte</strong>" in result
    assert "<img" not in result and "<a " not in result


def test_github_fallback(tmp_path):
    def good(url):
        if url.endswith("/languages"):
            return {"Python": 100}
        return {"private": False, "html_url": content.repo_url("chatte"), "name": "chatte"}

    def down(url):
        raise TimeoutError

    assert sync("chatte", tmp_path, down) == {}
    first = sync("chatte", tmp_path, good)
    assert first["languages"] == ["Python"]
    assert sync("chatte", tmp_path, down) == first
    (tmp_path / "chatte.json").write_text("bad")
    assert cached("chatte", tmp_path) == {}
    assert json.dumps(first)


def test_analytics_opt_in(tmp_path, monkeypatch):
    monkeypatch.setenv("CF_ANALYTICS_SITE_ID", "a" * 32)
    generator.build(tmp_path)
    assert "beacon.min.js" not in (tmp_path / "index.html").read_text("utf8")
    generator.build(tmp_path, production=True)
    assert "beacon.min.js" in (tmp_path / "index.html").read_text("utf8")
    assert "Cloudflare Web Analytics" in (tmp_path / "privacidade/index.html").read_text("utf8")
    assert "static.cloudflareinsights.com" in (tmp_path / "_headers").read_text("utf8")
