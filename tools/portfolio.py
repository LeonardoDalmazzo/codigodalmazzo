"""Renderização estática do catálogo e seleção de materiais para o ZIP público."""
import json
import re
from html import escape
from pathlib import Path
from string import Template
from textwrap import indent
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
COMPONENT = ROOT / "components/portfolio"
MEDIA = "assets/images/projects"


def projects(public=False):
    records = json.loads((COMPONENT / "projects.json").read_text(encoding="utf-8"))
    slugs = set()
    for record in records:
        slug = record["slug"]
        if slug in slugs or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
            raise ValueError(f"Identificador de projeto inválido ou repetido: {slug}")
        if not 1 <= len(record["images"]) <= 2:
            raise ValueError(f"Informe uma capa e, opcionalmente, uma segunda imagem para {slug}.")
        slugs.add(slug)
    if public:
        return [p for p in records if p["publicationStatus"] == "aprovado"]
    return records


def asset_path(project, image):
    directory = Path(MEDIA, project["slug"])
    path = directory / image["file"]
    if Path(image["file"]).name != image["file"] or not (ROOT / path).resolve().is_relative_to(
            (ROOT / directory).resolve()) or not (ROOT / path).is_file():
        raise ValueError(f"Imagem fora do catálogo ou ausente: {path}")
    return path.as_posix()


def icon(root, name):
    return f'<svg class="icon" aria-hidden="true"><use href="{root}assets/icons/lucide.svg#{name}"></use></svg>'


def render_card(project, number, root, template):
    fields = {key: escape(value) for key, value in project.items() if isinstance(value, str)}
    frames = []
    for i, image in enumerate(project["images"]):
        kind = "desktop" if i == 0 else ("phone" if image["height"] > image["width"] else "detail")
        src = escape(root + asset_path(project, image))
        frames.append(f'<div class="project-frame project-frame--{kind}"><img loading="lazy" decoding="async" '
                      f'src="{src}" width="{int(image["width"])}" height="{int(image["height"])}" '
                      f'alt="{escape(image["alt"])}"></div>')
    links = []
    for field, label in (("websiteUrl", "Visitar site"), ("caseStudyUrl", "Ler estudo de caso"),
                         ("repositoryUrl", "Ver repositório")):
        if fields.get(field):
            url = fields[field]
            parts = urlsplit(project[field])
            if field == "caseStudyUrl" and not parts.scheme and not parts.netloc:
                if parts.path.startswith("/") or ".." in Path(parts.path).parts:
                    raise ValueError(f"Caminho do estudo de caso inválido: {url}")
                url = root + url
            elif parts.scheme != "https" or not parts.hostname:
                raise ValueError(f"Link de projeto inválido: {url}")
            links.append(f'<a class="text-link" href="{url}">{label} {icon(root, "arrow-right")}</a>')
    fields.update(number=f"{number:02}", frames="\n".join(frames), links=" ".join(links),
                  status=" · " + fields["status"] if fields.get("status") else "",
                  results=f'<dt>Resultados</dt><dd>{fields["results"]}</dd>' if fields.get("results") else "")
    return "\n".join(line for line in template.substitute(fields).splitlines() if line.strip())


def render_portfolio(root="", public=False, skip_target="colaboradores"):
    records = projects(public)
    if not records:
        return ('<section class="section container stack" id="projetos"><p class="label label--rule">Portfólio</p>'
                '<h2>Projetos.</h2><p>Os estudos de caso estão em preparação para publicação.</p></section>')
    template = Template((COMPONENT / "card.html").read_text(encoding="utf-8").strip())
    cards = [render_card(p, n, root, template) for n, p in enumerate(records, 1)]
    index = "".join(f'<li><a href="#projeto-{escape(p["slug"])}">{escape(p["title"])}</a></li>' for p in records)
    options = "".join(f'<option value="{i}">{escape(p["title"])}</option>' for i, p in enumerate(records))
    section = Template((COMPONENT / "portfolio.html").read_text(encoding="utf-8"))
    return section.substitute(cards="\n" + indent("\n".join(cards), " " * 12), index=index, options=options,
                              skip_target=skip_target, total=f"{len(cards):02}", previous=icon(root,"arrow-left"), next=icon(root,"arrow-right")).strip()
