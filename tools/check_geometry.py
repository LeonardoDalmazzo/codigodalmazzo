"""Verificações de interação dos SVGs com um navegador Playwright."""
from urllib.parse import urljoin

from playwright.sync_api import expect

COLORS = ("rgb(239, 35, 60)", "rgb(255, 0, 138)", "rgb(124, 58, 237)")


def check_heroes(page, base):
    page.set_viewport_size({"width": 1440, "height": 900})
    for theme, ink in (("light", "rgb(17, 17, 17)"), ("dark", "rgb(238, 238, 238)")):
        page.emulate_media(color_scheme=theme, reduced_motion="no-preference")
        for route, studies in (("", (0, 1, 2)), ("studio/", (1,)), ("tech/", (2,))):
            page.mouse.move(0, 0)
            page.goto(urljoin(base, route), wait_until="networkidle")
            stage = page.locator(".study__art")
            symbol = stage.locator(".geometry.is-current")
            expect(symbol).to_have_css("color", ink)
            box = stage.bounding_box()
            page.mouse.move(box["x"] + box["width"] * .75, box["y"] + box["height"] * .25)
            for n, study in enumerate(studies):
                if n:
                    page.locator('[data-step="1"]').press("Enter")
                expect(symbol).to_have_css("color", COLORS[study])
                tilt = stage.evaluate("""e => ['--tilt-x','--tilt-y'].map(k => parseFloat(e.style.getPropertyValue(k)))""")
                assert abs(tilt[0] - 3.5) < .1 and abs(tilt[1] - 5) < .1
            page.mouse.move(0, 0)
            expect(symbol).to_have_css("color", ink)
            assert stage.evaluate("e => !e.style.getPropertyValue('--tilt-x') && !e.style.getPropertyValue('--tilt-y')")
    page.emulate_media(color_scheme="light")


def seek(scene, fraction):
    scene.evaluate("""async (s, p) => {
      // O primeiro pixel inteiro dentro da cena já ativa a fixação do painel.
      const top = Math.ceil(s.getBoundingClientRect().top + scrollY + s.clientTop);
      scrollTo({top: top + p * parseFloat(getComputedStyle(s,'::after').height), behavior: 'instant'});
      await new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)));
    }""", fraction)


def check_flights(page, base):
    page.goto(base, wait_until="networkidle")
    scene = page.locator("#divisoes")
    cards = scene.locator(".division-card")
    symbols = scene.locator(".geometry")
    panel = scene.locator(".divisions__panel")
    def boxes(nodes):
        return [node.bounding_box() for node in nodes.all()]

    seek(scene, 0)
    original = boxes(cards)
    toro, helix, tower = boxes(symbols)
    assert toro["x"] > 1440 and toro["y"] + toro["height"] < 0
    assert helix["y"] > 900 and tower["x"] + tower["width"] < 0
    seek(scene, .5)
    halfway = boxes(symbols)
    assert abs(panel.bounding_box()["y"]) < 1 and boxes(cards) == original
    seek(scene, .95)
    assert boxes(symbols) == boxes(scene.locator(".division-card__art"))
    assert boxes(cards) == original and scene.locator("[data-docked]").count() == 3
    for i, card in enumerate(cards.all()):
        card.locator("h3").hover()
        expect(symbols.nth(i)).to_have_css("color", COLORS[i])
        assert scene.locator("[data-ink-hover]").count() == 1
    seek(scene, .5)
    assert boxes(symbols) == halfway
    page.wait_for_timeout(100)
    assert boxes(symbols) == halfway

    # A roda move o desenho sob o ponteiro parado. O destino vazio não ganha cor.
    travel = scene.evaluate("s => parseFloat(getComputedStyle(s,'::after').height)")
    for i, box in enumerate(halfway):
        seek(scene, 0)
        page.mouse.move(box["x"] + box["width"] * .57, box["y"] + box["height"] * .48)
        expect(scene.locator("[data-ink-hover]")).to_have_count(0)
        page.mouse.wheel(0, round(travel * .5))
        expect(symbols.nth(i)).to_have_css("color", COLORS[i])
        assert scene.locator("[data-ink-hover]").count() == 1
        seek(scene, 0)
        expect(symbols.nth(i)).to_have_css("color", "rgb(17, 17, 17)")

    seek(scene, .55)
    overlap = scene.evaluate("""s => {
      const uses = [...s.querySelectorAll('.geometry use')];
      const [a,b] = [uses[0],uses[2]].map(n=>n.getBoundingClientRect());
      for (let y=Math.max(a.top,b.top); y<Math.min(a.bottom,b.bottom); y+=5) {
        for (let x=Math.max(a.left,b.left); x<Math.min(a.right,b.right); x+=5) {
          const hits = document.elementsFromPoint(x,y).filter(n=>uses.includes(n));
          if (hits.length > 1) return [x,y,uses.indexOf(hits[0])];
        }
      }
    }""")
    assert overlap
    page.mouse.move(*overlap[:2])
    expect(symbols.nth(overlap[2])).to_have_css("color", COLORS[overlap[2]])
    assert scene.locator("[data-ink-hover]").count() == 1
    total = scene.evaluate("s => s.clientHeight - s.firstElementChild.offsetHeight")
    assert total > travel
    midpoint = (travel + total) / (2 * travel)
    for fraction in (midpoint, (total - 2) / travel, midpoint):
        seek(scene, fraction)
        assert boxes(cards) == original and boxes(symbols) == boxes(scene.locator(".division-card__art"))
        assert abs(panel.bounding_box()["y"]) < 1 and scene.locator("[data-docked]").count() == 3
        assert page.locator(".ink-layer").is_hidden()
    seek(scene, (total + 150) / travel)
    assert panel.bounding_box()["y"] < -100
    page.emulate_media(reduced_motion="reduce")
    expect(scene).not_to_have_attribute("data-pin", "")
    assert boxes(symbols) == boxes(scene.locator(".division-card__art"))
    page.emulate_media(reduced_motion="no-preference")
    for width, height, pinned in ((1440, 540, False), (360, 800, False), (1024, 768, True)):
        page.set_viewport_size({"width": width, "height": height})
        page.wait_for_function("v => document.querySelector('#divisoes').hasAttribute('data-pin') === v", arg=pinned)
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    seek(scene, .95)
    assert boxes(symbols) == boxes(scene.locator(".division-card__art"))
    cards.nth(1).get_by_role("link").press("Enter")
    assert page.url == urljoin(base, "studio/")


def check_touch(browser, base):
    context = browser.new_context(is_mobile=True, has_touch=True, viewport={"width": 390, "height": 844})
    page = context.new_page()
    page.goto(base, wait_until="networkidle")
    for target in (".study__art", "#divisoes .division-card"):
        area = page.locator(target).first
        area.tap()
        expect(area.locator(".geometry").first).to_have_css("color", "rgb(17, 17, 17)")
    assert page.locator("#divisoes").get_attribute("data-pin") is None
    context.close()
