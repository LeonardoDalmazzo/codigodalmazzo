"""Testes de navegador. Usa o Playwright e um Chromium já disponíveis na máquina."""
from argparse import ArgumentParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from playwright.sync_api import sync_playwright

if __package__:
    from .check_geometry import check_flights, check_heroes, check_touch
    from .team import MEMBERS, SOCIAL_NETWORKS
else:
    from check_geometry import check_flights, check_heroes, check_touch
    from team import MEMBERS, SOCIAL_NETWORKS

PUBLIC = ("", "services.html", "studio/", "tech/", "team/", *(f"team/{slug}/" for slug in MEMBERS))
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
        assert page.locator('meta[name="robots"][content*="noindex"]').count() == int(route == "design-system/" or route.startswith("team/"))
        ids = page.locator("[id]").evaluate_all("nodes => nodes.map(node => node.id)")
        assert len(set(ids)) == len(ids), ("IDs repetidos", route)
        assert page.evaluate("document.fonts.check('500 16px \"DM Sans\"')")
        for href in page.locator("a[href]").evaluate_all("nodes => nodes.map(node => node.href)"):
            if href in checked:
                continue
            checked.add(href)
            target = urlsplit(href)
            if target.netloc != urlsplit(base).netloc:
                assert target.scheme == "https" and page.locator(".project-card a, .product-link, .member-social a, .contact-whatsapp").evaluate_all(
                    "(links, url) => links.some(link => link.href === url)", href), href
                continue  # Disponibilidade de terceiros é verificada à parte.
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
                page.screenshot(path=screenshots / f"{route.strip('/').replace('/', '-') or 'home'}-{width}.png")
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
          const travel = node.hasAttribute('data-ink-ready') ? panel.offsetHeight * .75 : node.offsetHeight - panel.offsetHeight;
          const top = node.offsetTop + travel * p;
          window.scrollTo({top, behavior:'instant'});
          await new Promise(ok => requestAnimationFrame(() => requestAnimationFrame(ok)));
          const style = getComputedStyle(node);
          return [Number(style.getPropertyValue('--spread')), panel.getBoundingClientRect().top,
            Number(document.querySelector('.page-progress').style.getPropertyValue('--reading-progress'))];
        }""", progress)
    start, middle, end, back = [state(p) for p in (0, .5, 1, .5)]
    assert start[0] > .95 and abs(middle[0]) < .01 and end[0] < -.95
    assert abs(middle[1]) < 2 and abs(back[0]) < .01 and start[2] < end[2]
    if scene.get_attribute("data-ink-ready") is not None:
        masks = scene.locator(".ink-fill")
        paint, hold = scene.evaluate("""s => {
          const spacer = getComputedStyle(s,'::after'), approach = parseFloat(spacer.paddingTop);
          const length = parseFloat(spacer.height), rest = parseFloat(spacer.paddingBottom);
          const travel = s.firstElementChild.offsetHeight * .75;
          return [(approach + length / 2) / travel, (approach + length + rest / 2) / travel];
        }""")
        state(paint)
        halfway = masks.evaluate_all("nodes => nodes.map(e => e.style.clipPath)")
        assert len(halfway) == 3 and all(mask.startswith("polygon(") for mask in halfway)
        assert abs(state(hold)[1]) < 2
        assert masks.evaluate_all("nodes => nodes.every(e => e.style.clipPath === 'none')")
        state(paint)
        assert halfway == masks.evaluate_all("nodes => nodes.map(e => e.style.clipPath)")
    page.emulate_media(reduced_motion="reduce")
    assert scene.locator(".kinetic__panel").evaluate("e => getComputedStyle(e).position") == "static"
    assert page.locator(".marquee__track").evaluate("e => getComputedStyle(e).animationName") == "none"
    page.emulate_media(reduced_motion="no-preference")


def check_portfolio(page, base):
    page.set_viewport_size({"width": 1440, "height": 900})
    page.goto(base, wait_until="networkidle")
    section = page.locator("[data-portfolio]")
    cards = section.locator(".project-card")
    count = cards.count()
    if count < 2:  # O pacote pode ter apenas um trabalho autorizado ou nenhum.
        return
    track = section.locator(".portfolio__track")
    controls = section.locator(".portfolio__controls")
    controls.wait_for()
    paths = section.locator(".portfolio__paths")
    assert paths.is_hidden()
    assert controls.locator("option").count() == count
    bounds = track.evaluate("""node => {
      const scene = node.closest('.portfolio__scene');
      return [scene.getBoundingClientRect().top + scrollY, node.scrollWidth - node.parentNode.clientWidth];
    }""")
    start, distance = bounds
    for progress in (0, .36, 1, .36, 0):
        page.evaluate("y => scrollTo({top:y, behavior:'instant'})", start + distance * progress)
        page.wait_for_function("""x => Math.abs(parseFloat(document.querySelector('.portfolio__track')
          .style.getPropertyValue('--portfolio-x')) + x) <= 2""", arg=distance * progress)
        assert abs(section.locator(".portfolio__panel").bounding_box()["y"]) <= 2
        header = page.locator(".site-header").bounding_box()
        assert controls.bounding_box()["y"] >= header["y"] + header["height"] + 16
        fraction = controls.evaluate("e => Number(e.style.getPropertyValue('--portfolio-progress'))")
        assert abs(fraction - (1 + progress * (count - 1)) / count) < .002
    controls.locator('[data-project-step="1"]').press("Enter")
    assert controls.locator("select").input_value() == "1"
    controls.locator('[data-project-step="-1"]').press("Space")
    assert controls.locator("select").input_value() == "0"
    controls.locator("select").select_option(str(count - 1))
    assert controls.locator("output").inner_text() == f"{count:02} / {count:02}"
    assert controls.locator('[data-project-step="1"]').get_attribute("aria-disabled") == "true"
    assert abs(cards.last.bounding_box()["x"] - track.locator("..").bounding_box()["x"]) <= 2
    page.evaluate("y => scrollTo({top:y, behavior:'instant'})", start + distance + 100)
    assert section.locator(".portfolio__panel").bounding_box()["y"] < -95
    controls.locator(".portfolio__skip").press("Enter")
    page.wait_for_function("document.activeElement.id === 'colaboradores'")
    page.emulate_media(reduced_motion="reduce")
    controls.wait_for(state="hidden")
    assert section.get_attribute("data-pinned") is None
    assert paths.is_visible()
    assert cards.last.bounding_box()["y"] > cards.first.bounding_box()["y"]
    assert not track.locator('a[tabindex="-1"]').count()
    page.set_viewport_size({"width": 390, "height": 780})
    controls.wait_for(state="hidden")
    assert paths.is_visible()
    paths.locator("summary").press("Enter")
    paths.locator("ol a").nth(1).press("Enter")
    assert urlsplit(page.url).fragment == cards.nth(1).get_attribute("id")
    paths.locator(":scope > a").press("Enter")
    page.wait_for_function("document.activeElement.id === 'colaboradores'")
    page.emulate_media(reduced_motion="no-preference")
    controls.wait_for()
    assert paths.is_hidden()
    start = section.locator(".portfolio__scene").evaluate("e => e.getBoundingClientRect().top + scrollY")
    for i, card in enumerate(cards.all()):
        offset = card.evaluate("e => e.offsetLeft")
        page.evaluate("y => scrollTo({top:y, behavior:'instant'})", start + offset)
        page.wait_for_function("i => document.querySelector('.portfolio__controls select').selectedIndex === i", arg=i)
        assert abs(section.locator(".portfolio__panel").bounding_box()["y"]) <= 2
        assert abs(card.bounding_box()["x"] - track.locator("..").bounding_box()["x"]) < 2
    cards.last.locator(".project-card__details").click()
    dialog = section.locator("dialog")
    assert dialog.is_visible() and dialog.locator("h3").inner_text() == cards.last.locator("h3").inner_text()
    dialog.locator("button").click()
    controls.locator(".portfolio__skip").click()
    page.wait_for_function("document.activeElement.id === 'colaboradores'")
    print(f"Portfólio com {count} fichas: navegação horizontal, controles, detalhes e saída para a equipe verificados.")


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
    page.wait_for_function("document.querySelector('.marquee__track').getAnimations().some(a => a.playState === 'running')")
    page.emulate_media(reduced_motion="reduce")
    form = page.locator("[data-contact-form]")
    form.locator("button").click()
    assert form.locator("[name=name]").get_attribute("aria-invalid") == "true"
    assert not form.locator("textarea").evaluate("e => e.validity.valid")
    assert page.locator(".contact-whatsapp").count() == 3
    if internal:
        page.goto(urljoin(base, "design-system/"))
        opener = page.locator("[data-show-dialog]")
        opener.click()
        assert page.locator(".demo-dialog").is_visible()
        page.keyboard.press("Escape")
        assert opener.evaluate("e => e === document.activeElement")


def check_services(page, base):
    page.emulate_media(reduced_motion="reduce")
    page.goto(urljoin(base, "index.html#servicos"))
    rows = page.locator("#servicos details")
    assert rows.count() == 6
    titles = rows.locator("summary").all_text_contents()
    products = rows.locator(".product-link").evaluate_all("links => links.map(a => a.href)")
    for row in rows.all():
        summary = row.locator("summary")
        if not row.evaluate("e => e.open"):
            summary.press("Enter")
        assert row.locator("p").is_visible() and page.locator("#servicos details[open]").count() == 1
        summary.press("Space")
        assert not row.evaluate("e => e.open")
    page.locator('#servicos a[href="services.html"]').press("Enter")
    assert page.locator(".specialty h4").all_text_contents() == titles
    assert page.locator("#produtos .product-link").evaluate_all("links => links.map(a => a.href)") == products
    for link in page.locator(".service-map a").all():
        link.press("Enter")
        assert page.url.endswith(link.get_attribute("href"))
    page.locator('.service-hero a[href="#contato"]').press("Enter")
    assert page.url.endswith("#contato") and page.locator(".contact-whatsapp").count() == 3
    print("Serviços: seis accordions, catálogo, mapa de especialidades, produtos e contato verificados.")


def check_profiles(page, base):
    page.set_viewport_size({"width": 1440, "height": 900})
    page.emulate_media(reduced_motion="reduce")
    page.goto(urljoin(base, "team/"))
    for slug, member in MEMBERS.items():
        route = f"team/{slug}/"
        page.locator(f'.member-action[href$="{route}"]').click()
        assert page.url == urljoin(base, route)
        hero = page.locator(".member-hero")
        assert hero.locator("h1").inner_text() == f'{member["name"]}.'
        art = hero.locator(".member-art")
        assert art.get_attribute("data-shape") == member["shape"]
        assert f'/{member["shape"]}.svg' in art.evaluate("e => getComputedStyle(e, '::before').maskImage")
        assert hero.locator(".member-preview").count() == int(member.get("provisional", False))
        assert hero.locator(".member-social a").count() == len(member["links"])
        if not member["links"]:
            assert hero.locator(".member-social__placeholder").count() == len(SOCIAL_NETWORKS)
        assert page.locator("main h2").all_text_contents() == [
            "Quem constrói.", "Formação e trajetória.", "Tecnologia e stack.", "Além do código."
        ]
        for image in art.locator("img").all():
            assert image.evaluate("async e => { await e.decode(); return [e.naturalWidth, e.naturalHeight]; }") == member["portrait"]
        photo = art.locator(".member-photo")
        switch = art.locator("input")
        page.mouse.move(0, 0)
        assert photo.evaluate("e => getComputedStyle(e).opacity") == "0"
        art.hover()
        assert photo.evaluate("e => getComputedStyle(e).opacity") == "1"
        page.mouse.move(0, 0)
        switch.press("Space")
        assert switch.is_checked() and photo.evaluate("e => getComputedStyle(e).opacity") == "1"
        switch.press("Space")
        assert photo.evaluate("e => getComputedStyle(e).opacity") == "0"
        theme = page.locator("[data-theme-toggle]")
        for width in (1440, 360):
            page.set_viewport_size({"width": width, "height": 900})
            backgrounds = set()
            for _ in range(2):
                theme.click()
                backgrounds.add(art.evaluate("e => getComputedStyle(e).backgroundColor"))
                assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
            assert len(backgrounds) == 2
        page.locator('nav[aria-label="Caminho"] a').click()
        assert page.url == urljoin(base, "team/")
        page.set_viewport_size({"width": 1440, "height": 900})
    page.emulate_media(reduced_motion="no-preference")
    print("Perfis: navegação, retratos, máscaras, temas, alternância e conteúdo provisório verificados.")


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
        check_heroes(page, base)
        check_flights(page, base)
        check_touch(browser, base)
        print("Geometrias: inclinação, cores por tema, trajetórias, sobreposição, cursor parado, toque e encaixe verificados.")
        check_portfolio(page, base)
        for width, height in ((360, 800), (1440, 900)):
            check_motion(page, base, width, height)
        check_controls(page, base, internal)
        check_services(page, base)
        check_profiles(page, base)
        static = browser.new_context(java_script_enabled=False, color_scheme="dark")
        static_page = static.new_page()
        for route in routes:
            static_page.goto(urljoin(base, route))
            assert static_page.locator("h1").is_visible()
            assert static_page.locator("footer nav a").first.is_visible()
            if not route:
                assert static_page.locator("#divisoes").get_attribute("data-pin") is None
                uses = static_page.locator("#divisoes .geometry use")
                assert uses.count() == 3 and uses.evaluate_all("nodes => nodes.every(e => e.getBBox().width > 0)")
            articles = static_page.locator(".project-card")
            if articles.count():
                assert static_page.locator(".portfolio__controls").is_hidden()
                assert articles.count() == static_page.locator(".portfolio__paths ol a").count()
                for article in articles.all():
                    assert article.locator("h3").is_visible()
                    for image in article.locator("img").all():
                        assert image.get_attribute("alt")
                        image.scroll_into_view_if_needed()
                        image.evaluate("e => e.decode()")
            assert static_page.locator("body").evaluate("e => getComputedStyle(e).backgroundColor") == "rgb(11, 11, 11)"
            static_page.locator(".site-menu summary").click()
            assert static_page.locator(".site-menu__panel a").first.is_visible()
        browser.close()
    assert not issues, issues
    print("Tema, teclado, galeria, formulário, movimento, navegação sem JS e console verificados.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("base", help="URL do servidor HTTP local.")
    parser.add_argument("--channel", default="chrome")
    parser.add_argument("--public", action="store_true", help="Testa as rotas do pacote público.")
    parser.add_argument("--screenshots", action="store_true")
    args = parser.parse_args()
    output = Path(__file__).resolve().parents[1] / ".verificacao" if args.screenshots else None
    if output:
        output.mkdir(exist_ok=True)
    run(args.base.rstrip("/") + "/", args.channel, not args.public, output)
