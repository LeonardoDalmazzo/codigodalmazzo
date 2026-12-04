"""Atualiza as cópias estáticas dos componentes nas páginas do site."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PAGES = ("index.html", "studio/index.html", "tech/index.html", "design-system/index.html")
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

    def render(match):
        source = (ROOT / PARTS[match[3]]).read_text(encoding="utf-8")
        markup = source.strip().replace("{{root}}", prefix)
        if page == "index.html":
            markup = markup.replace('href="index.html#', 'href="#')
        lines = [match[2], *markup.splitlines(), match[4]]
        return "\n".join(match[1] + line for line in lines)

    original = path.read_text(encoding="utf-8")
    result = REGION.sub(render, original)
    if result != original:
        path.write_text(result, encoding="utf-8")


if __name__ == "__main__":
    for filename in PAGES:
        sync(filename)
