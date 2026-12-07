"""Atualiza as cópias estáticas dos componentes nas páginas do site."""
from pathlib import Path
import re
import json
from html import escape

if __package__:
    from .services import ServiceCatalog
    from .team import PROFILE_PAGES, contact_channels, render_portrait, render_profile, render_social, render_team
    from .portfolio import render_portfolio
else:
    from services import ServiceCatalog
    from team import PROFILE_PAGES, contact_channels, render_portrait, render_profile, render_social, render_team
    from portfolio import render_portfolio

ROOT = Path(__file__).resolve().parents[1]
PAGES = ("index.html", "services.html", "studio/index.html", "tech/index.html", "design-system/index.html", "team/index.html", *PROFILE_PAGES)
PARTS = {
    "header": "components/header/header.html",
    "footer": "components/footer/footer.html",
    "contact": "components/forms/contact.html",
    "archive": "components/cards/models.html",
}
REGION = re.compile(r"^([ \t]*)(<!-- shared:(\w+) -->).*?(<!-- /shared:\3 -->)", re.M | re.S)


def sync(page):
    path = ROOT / page
    prefix = "../" * (len(Path(page).parts) - 1)
    member = PROFILE_PAGES.get(page)
    catalog = ServiceCatalog() if page in ("index.html", "services.html") else None

    def render(match):
        if match[3] == "service_overview":
            markup = catalog.overview()
        elif match[3] == "service_map":
            markup = catalog.map_links()
        elif match[3] == "service_catalog":
            markup = catalog.catalog()
        elif match[3] == "service_products":
            markup = catalog.products()
        elif match[3] == "portfolio":
            markup = render_portfolio(prefix, skip_target="portfolio-fim" if page == "design-system/index.html" else "colaboradores")
        elif match[3] == "team":
            markup = render_team(prefix)
        elif match[3] == "portrait":
            markup = render_portrait(member, prefix)
        elif match[3] == "social":
            markup = render_social(member, prefix)
        else:
            source = (ROOT / PARTS[match[3]]).read_text(encoding="utf-8")
            markup = source.strip().replace("{{root}}", prefix)
            if match[3] == "contact":
                groups = json.loads((ROOT / "components/forms/subjects.json").read_text(encoding="utf-8"))
                options = "".join(f'<optgroup label="{escape(group)}">' + "".join(
                    f'<option value="{escape(key)}">{escape(label)}</option>' for key, label in items.items()
                ) + "</optgroup>" for group, items in groups.items())
                markup = markup.replace("{{options}}", options).replace("{{channels}}", contact_channels(prefix))
        if page == "index.html":
            markup = markup.replace('href="index.html#', 'href="#')
        elif page == "services.html" and match[3] in ("header", "footer"):
            markup = markup.replace('href="services.html"', 'href="services.html" aria-current="page"')
            markup = markup.replace('href="index.html#contato"', 'href="#contato"')
        lines = [match[2], *markup.splitlines(), match[4]]
        return "\n".join((match[1] + line).rstrip() for line in lines)

    original = path.read_text(encoding="utf-8") if path.exists() else None
    source = render_profile(member, prefix) if member else original
    result = REGION.sub(render, source)
    if result != original:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(result, encoding="utf-8")


if __name__ == "__main__":
    for filename in PAGES:
        sync(filename)
