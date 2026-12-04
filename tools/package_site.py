"""Empacota apenas os arquivos públicos. Não faz upload."""
from argparse import ArgumentParser, ArgumentTypeError
from html import escape
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
from urllib.parse import urlsplit
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
ROUTES = {"index.html": "", "studio/index.html": "studio/", "tech/index.html": "tech/"}
# A lista explícita evita que uma pasta nova ou um arquivo de trabalho entre no ZIP.
ASSETS = {
    "assets/fonts": "dm-sans-latin.woff2 OFL.txt",
    "assets/icons": "fontawesome.svg site.svg LICENSE.txt",
    "assets/images": "toro-480.webp toro-960.webp onda-480.webp onda-960.webp torre-480.webp torre-960.webp",
    "styles": "main.css reset.css variaveis.css themes.css typography.css base.css layout.css utilities.css animations.css",
    "pages": "home.css division.css gallery.js",
    "scripts": "main.js",
    "scripts/core": "theme-initial.js theme.js",
    "scripts/animations": "reveal.js scroll.js",
    "components/header": "header.css menu.js",
    "components/footer": "footer.css",
    "components/buttons": "buttons.css",
    "components/cards": "cards.css",
    "components/forms": "forms.css brief.js",
    "components/accordion": "accordion.css",
    "components/kinetic": "kinetic.css",
    "components/marquee": "marquee.css marquee.js",
    "components/study": "study.css",
}


def site_url(value):
    parts = urlsplit(value)
    if (parts.scheme not in ("http", "https") or not parts.hostname or parts.query
            or parts.fragment or parts.username or parts.password):
        raise ArgumentTypeError("Informe a URL HTTP(S) pública, incluindo o subdiretório se houver.")
    return value.rstrip("/") + "/"


def pack(base_url=None):
    destination = ROOT / "publicacao"
    destination.mkdir(exist_ok=True)
    target = destination / "codigodalmazzo.zip"
    with NamedTemporaryFile(dir=destination, suffix=".tmp", delete=False) as temporary:
        temp = Path(temporary.name)
    try:
        with ZipFile(temp, "w", compression=ZIP_DEFLATED) as archive:
            for folder, names in ASSETS.items():
                for name in names.split():
                    relative = f"{folder}/{name}"
                    archive.write(ROOT / relative, relative)
            for path, route in ROUTES.items():
                html = (ROOT / path).read_text(encoding="utf-8")
                html = re.sub(r"^[ \t]*<!-- /?shared:\w+ -->\n", "", html, flags=re.M)
                if base_url:
                    url = escape(base_url + route, quote=True)
                    tags = f'  <link rel="canonical" href="{url}">\n  <meta property="og:url" content="{url}">\n'
                    html = html.replace("</head>", tags + "</head>", 1)
                archive.writestr(path, html)
            robots = "User-agent: *\nAllow: /\n"
            if base_url:
                locations = [f"  <url><loc>{escape(base_url + route)}</loc></url>" for route in ROUTES.values()]
                sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
                           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">', *locations, '</urlset>']
                archive.writestr("sitemap.xml", "\n".join(sitemap) + "\n")
                robots += "Sitemap: " + base_url + "sitemap.xml\n"
            archive.writestr("robots.txt", robots)
        temp.replace(target)
    finally:
        temp.unlink(missing_ok=True)
    return target


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", type=site_url, help="Domínio e caminho confirmados de produção.")
    print(pack(parser.parse_args().base_url))
