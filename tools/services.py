"""Compõe o índice, o catálogo e o resumo da Home no HTML de cada página."""
import json
from html import escape
from pathlib import Path
from string import Template
from textwrap import indent

if __package__:
    from .portfolio import icon, projects
else:
    from portfolio import icon, projects

COMPONENT = Path(__file__).resolve().parents[1] / "components/services"


class ServiceCatalog:
    def __init__(self):
        self.divisions = json.loads((COMPONENT / "catalog.json").read_text(encoding="utf-8"))
        self.projects = {project["slug"]: project for project in projects()}

    def product_link(self, product):
        return (f'<a class="text-link product-link" href="{escape(product["websiteUrl"])}">'
                f'Conhecer {escape(product["title"])}</a>')

    def overview(self):
        rows = []
        for division in self.divisions:
            for item in division["specialties"]:
                links = [self.product_link(self.projects[slug]) for slug in item.get("products", [])]
                products = f'<div class="cluster service-products">{" ".join(links)}</div>' if links else ""
                opened = " open" if not rows else ""
                rows.append(
                    f'<details name="competencias" data-shape="{escape(division["shape"])}"{opened}>\n'
                    f'  <summary>{escape(item["title"])}{icon("", "chevron-down")}</summary>\n'
                    f'  <div><p>{escape(item["summary"])}</p>{products}</div>\n'
                    f'</details>'
                )
        return "\n".join(rows)

    def map_links(self):
        links = []
        for division in self.divisions:
            shape = escape(division["shape"])
            links.append(
                f'<a href="#{escape(division["id"])}" data-shape="{shape}">\n'
                f'  <svg class="geometry" data-shape="{shape}" viewBox="0 0 480 400" width="480" height="400" '
                f'aria-hidden="true"><use href="assets/images/{shape}.svg#lines"></use></svg>\n'
                f'  <span>{escape(division["area"])} {icon("", "arrow-down")}</span>\n</a>'
            )
        return "\n".join(links)

    def catalog(self):
        division_template = Template((COMPONENT / "division.html").read_text(encoding="utf-8"))
        sections = []
        for division in self.divisions:
            specialties = []
            for item in division["specialties"]:
                services = "".join(f'<li>{escape(service)}</li>' for service in item["services"])
                specialties.append(
                    f'<section class="specialty"><h4>{escape(item["title"])}</h4>\n'
                    f'  <p>{escape(item["detail"])}</p>\n  <ul>{services}</ul>\n</section>'
                )
            fields = {key: escape(value) for key, value in division.items() if isinstance(value, str)}
            sections.append(division_template.substitute(fields, specialties=indent("\n".join(specialties), "    "),
                                                         arrow=icon("", "arrow-right")).strip())
        return "\n".join(sections)

    def products(self):
        entries = []
        for division in self.divisions:
            for item in division["specialties"]:
                for slug in item.get("products", []):
                    product = self.projects[slug]
                    entries.append(
                        f'<article class="service-product stack">\n'
                        f'  <p class="label">{escape(product["status"])}</p>\n'
                        f'  <h3>{escape(product["title"])}</h3>\n'
                        f'  <p>{escape(product["description"])}</p>\n'
                        f'  {self.product_link(product)}\n</article>'
                    )
        return "\n".join(entries)
