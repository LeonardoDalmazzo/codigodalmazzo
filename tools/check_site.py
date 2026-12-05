"""Testes de navegador. Usa o Playwright e um Chromium já disponíveis na máquina."""
from argparse import ArgumentParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from playwright.sync_api import sync_playwright

PUBLIC = ("", "studio/", "tech/")
VIEWPORTS = ((320, 640), (360, 800), (768, 1024), (1024, 768), (1440, 900), (2560, 1080))


def check_layout(page, base, routes, screenshots):
    titles = set()
    checked = set()
    for route in routes:
        page.goto(urljoin(base, route), wait_until="networkidle")
        titles.add(page.title())
        assert page.locator("h1").count() == 1
        assert page.locator('html[lang="pt-BR"] meta[name="description"]').count() == 1
        assert page.locator('meta[property="og:title"]').count() == 1
        assert page.locator('meta[name="robots"][content*="noindex"]').count() == int(route == "design-system/")
        ids = page.locator("[id]").evaluate_all("nodes => nodes.map(node => node.id)")
        assert len(set(ids)) == len(ids), ("IDs repetidos", route)
        assert page.evaluate("document.fonts.check('500 16px \"DM Sans\"')")
        for href in page.locator("a[href]").evaluate_all("nodes => nodes.map(node => node.href)"):
            if href in checked:
                continue
            checked.add(href)
            target = urlsplit(href)
            assert href.startswith(base), href
            response = page.request.get(href.split("#")[0])
            assert response.ok, href
            if target.fragment:
                assert f'id="{target.fragment}"' in response.text(), href
        for width, height in VIEWPORTS:
            page.set_viewport_size({"width": width, "height": height})
            page.evaluate("window.scrollTo({top:0,behavior:'instant'})")
            page.wait_for_function("document.documentElement.scrollWidth <= window.innerWidth", timeout=2000)
            if screenshots and width in (360, 768, 1440):
                page.screenshot(path=screenshots / f"{route.strip('/') or 'home'}-{width}.png")
    assert len(titles) == len(routes)
    print(f"{len(routes)} rotas, {len(checked)} destinos de links e {len(VIEWPORTS)} larguras verificadas.")


def check_motion(page, base, width, height):
    page.set_viewport_size({"width": width, "height": height})
    page.goto(base, wait_until="networkidle")
    scene = page.locator("[data-kinetic]")
    # Instante de leitura após o frame agendado pelo evento de scroll.
    def state(progress):
        return scene.evaluate("""async (node, p) => {
          const panel = node.firstElementChild;
          const top = node.offsetTop + (node.offsetHeight - panel.offsetHeight) * p;
          window.scrollTo({top, behavior:'instant'});
          await new Promise(ok => requestAnimationFrame(() => requestAnimationFrame(ok)));
          const style = getComputedStyle(node);
          return [Number(style.getPropertyValue('--spread')), panel.getBoundingClientRect().top,
            Number(document.querySelector('.page-progress').style.getPropertyValue('--reading-progress'))];
        }""", progress)
    start, middle, end, back = [state(p) for p in (0, .5, 1, .5)]
    assert start[0] > .95 and abs(middle[0]) < .01 and end[0] < -.95
    assert abs(middle[1]) < 2 and abs(back[0]) < .01 and start[2] < end[2]
    page.emulate_media(reduced_motion="reduce")
    assert scene.locator(".kinetic__panel").evaluate("e => getComputedStyle(e).position") == "static"
    assert page.locator(".marquee__toggle").is_hidden()
    page.emulate_media(reduced_motion="no-preference")


def check_controls(page, base, internal):
    page.set_viewport_size({"width": 360, "height": 800})
    page.emulate_media(color_scheme="light", reduced_motion="reduce")
    page.goto(base, wait_until="networkidle")
    page.keyboard.press("Tab")
    assert page.locator(".skip-link").evaluate("e => e === document.activeElement")
    page.keyboard.press("Enter")
    assert page.locator("main").evaluate("e => e === document.activeElement")
    menu = page.locator(".site-menu summary")
    menu.focus()
    page.keyboard.press("Enter")
    page.keyboard.press("Tab")
    page.keyboard.press("Escape")
    assert menu.evaluate("e => e === document.activeElement && !e.parentElement.open")
    menu.press("Enter")
    page.locator('.site-menu a[href="#sobre"]').press("Enter")
    assert page.url.endswith("#sobre") and not menu.evaluate("e => e.parentElement.open")
    theme = page.locator("[data-theme-toggle]")
    theme.click()
    assert theme.get_attribute("aria-pressed") == "true"
    page.goto(urljoin(base, "studio/"), wait_until="networkidle")
    assert theme.get_attribute("aria-pressed") == "true"
    page.reload()
    assert page.locator("html").get_attribute("data-theme") == "dark"
    page.locator('.accordion details').last.locator('summary').press('Enter')
    assert page.locator('.accordion details').last.evaluate('e => e.open')
    page.goto(base, wait_until="networkidle")
    page.locator('[data-step="1"]').click()
    page.locator("[data-study-name]").filter(has_text="Hélice · criatividade e movimento").wait_for()
    page.locator('[data-step="-1"]').click()
    page.locator('[data-step="-1"]').click()
    page.locator("[data-study-name]").filter(has_text="Torre · estrutura e engenharia").wait_for()
    page.emulate_media(reduced_motion="no-preference")
    pause = page.locator(".marquee__toggle")
    pause.click()
    assert pause.get_attribute("aria-pressed") == "true"
    assert page.locator(".marquee__track").evaluate("e => getComputedStyle(e).animationPlayState") == "paused"
    pause.click()
    page.emulate_media(reduced_motion="reduce")
    form = page.locator("[data-brief-form]")
    form.locator('button').click()
    assert not form.locator("textarea").evaluate("e => e.validity.valid")
    form.locator("textarea").fill("Briefing de verificação local.")
    with page.expect_download() as download:
        form.locator("button").click()
    assert download.value.suggested_filename == "briefing-codigodalmazzo.txt"
    assert "Briefing de verificação local." in download.value.path().read_text(encoding="utf-8")
    if internal:
        page.goto(urljoin(base, "design-system/"))
        opener = page.locator("[data-show-dialog]")
        opener.click()
        assert page.locator("dialog").is_visible()
        page.keyboard.press("Escape")
        assert opener.evaluate("e => e === document.activeElement")


def run(base, channel, internal, screenshots=None):
    issues = []
    routes = PUBLIC + (("design-system/",) if internal else ())
    with sync_playwright() as driver:
        browser = driver.chromium.launch(channel=channel)
        context = browser.new_context(color_scheme="light")
        page = context.new_page()
        page.on("pageerror", lambda error: issues.append(str(error)))
        page.on("console", lambda msg: issues.append(msg.text) if msg.type == "error" else None)
        page.on("response", lambda res: issues.append(f"{res.status} {res.url}") if res.status >= 400 else None)
        check_layout(page, base, routes, screenshots)
        for width, height in ((360, 800), (1440, 900)):
            check_motion(page, base, width, height)
        check_controls(page, base, internal)
        static = browser.new_context(java_script_enabled=False, color_scheme="dark")
        static_page = static.new_page()
        for route in routes:
            static_page.goto(urljoin(base, route))
            assert static_page.locator("h1").is_visible()
            assert static_page.locator("footer nav a").first.is_visible()
            assert static_page.locator("body").evaluate("e => getComputedStyle(e).backgroundColor") == "rgb(11, 11, 11)"
            static_page.locator(".site-menu summary").click()
            assert static_page.locator(".site-menu__panel a").first.is_visible()
        browser.close()
    assert not issues, issues
    print("Tema, teclado, galeria, download, movimento, navegação sem JS e console verificados.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("base", help="URL do servidor HTTP local.")
    parser.add_argument("--channel", default="chrome")
    parser.add_argument("--public", action="store_true", help="Testa as três rotas do pacote público.")
    parser.add_argument("--screenshots", action="store_true")
    args = parser.parse_args()
    output = Path(__file__).resolve().parents[1] / ".verificacao" if args.screenshots else None
    if output:
        output.mkdir(exist_ok=True)
    run(args.base.rstrip("/") + "/", args.channel, not args.public, output)
