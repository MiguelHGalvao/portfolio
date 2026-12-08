import os
import threading

import pytest
from playwright.sync_api import sync_playwright

from app.content import ROOT
from app.preview import server


@pytest.fixture(scope="module")
def browser_site(site):
    with server(site) as httpd, sync_playwright() as pw:
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        try:
            browser = pw.chromium.launch(channel=os.getenv("BROWSER_CHANNEL") or None)
            yield browser, f"http://127.0.0.1:{httpd.server_port}"
            browser.close()
        finally:
            httpd.shutdown()
            thread.join()


@pytest.mark.parametrize("width,height", [(390, 844), (768, 1024), (1440, 900)])
def test_responsive(browser_site, width, height):
    browser, url = browser_site
    page = browser.new_page(viewport={"width": width, "height": height}, color_scheme="light")
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    assert page.goto(url).ok
    page.evaluate("document.fonts.ready")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    shots = ROOT / ".cache/screenshots"
    shots.mkdir(parents=True, exist_ok=True)
    page.screenshot(path=shots / f"inicio-{width}.png")
    page.get_by_role("button", name="Alternar tema").click()
    page.reload()
    assert page.locator("html").get_attribute("data-theme") == "dark"
    if width == 1440:
        page.screenshot(path=shots / "inicio-escuro.png")
    if width <= 780:
        page.get_by_role("button", name="Menu").click()
    page.locator("#nav").get_by_text("Projetos").click()
    page.get_by_label("Área", exact=True).select_option("Análise de dados")
    assert page.locator(".card:visible").count() == 3
    page.locator("[data-query]").fill("ausente")
    assert page.get_by_role("status").first.inner_text().startswith("Nenhum")
    page.keyboard.press("Control+k")
    page.locator("#quick-query").fill("oceanic")
    page.keyboard.press("Escape")
    assert not page.locator("dialog").is_visible()
    page.keyboard.press("Control+k")
    page.locator("#quick-query").fill("oceanic")
    page.locator("dialog").get_by_role("link", name="Oceanic Clarity").click()
    assert page.get_by_role("heading", level=1).inner_text() == "Oceanic Clarity"
    assert page.goto(url + "/ausente").status == 404
    assert page.get_by_role("heading", level=1).inner_text() == "Página não encontrada"
    assert not errors
    page.close()


def test_without_javascript(browser_site):
    browser, url = browser_site
    page = browser.new_page(java_script_enabled=False, viewport={"width": 360, "height": 800})
    page.goto(url)
    page.locator("#nav").get_by_text("Projetos").click()
    assert page.locator(".card:visible").count() == 5
    page.locator(".card h3 a").first.click()
    assert page.get_by_role("link", name="Consultar material do curso").is_visible()
    page.close()


def test_small_screen_and_print(browser_site):
    browser, url = browser_site
    page = browser.new_page(
        viewport={"width": 320, "height": 740}, reduced_motion="reduce", color_scheme="dark"
    )
    page.goto(url)
    page.keyboard.press("Tab")
    assert page.locator(".skip").evaluate("el => el === document.activeElement")
    page.keyboard.press("Enter")
    assert page.locator("main").evaluate("el => el === document.activeElement")
    paths = page.locator("#quick-links a").evaluate_all("links => links.map(a => a.pathname)")
    for path in paths:
        assert page.goto(url + path).ok
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), path
    page.goto(url + "/curriculo/")
    page.emulate_media(media="print")
    assert page.locator(".resume").is_visible()
    assert not page.locator("header").is_visible()
    assert not page.locator("#print").is_visible()
    page.close()
