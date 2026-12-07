"""Renderiza os perfis estáticos, os cards e os canais dos colaboradores."""
from html import escape
import json
from pathlib import Path
from string import Template
from urllib.parse import quote

COMPONENTS = Path(__file__).resolve().parents[1] / "components/team"
MEMBERS = json.loads((COMPONENTS / "members.json").read_text(encoding="utf-8"))
PROFILE_PAGES = {f"team/{slug}/index.html": slug for slug in MEMBERS}
SOCIAL_NETWORKS = {"globe": "Portfólio", "linkedin": "LinkedIn", "github": "GitHub", "instagram": "Instagram"}
PREVIEW_NOTE = '<p class="member-preview">Perfil em preparação. Os textos biográficos são provisórios.</p>'

# O diretório e os canais usam o mesmo identificador de colaborador.
CHANNELS = {
    "leonardo": "5511991795884",
    "lucas": "5511992061423",
    "jader": "5511967619783",
}

def contact_channels(prefix):
    message = quote("Olá! Conheci a codigodalmazzo pelo site e gostaria de conversar sobre uma ideia ou projeto.")
    links = []
    for slug, number in CHANNELS.items():
        member = MEMBERS[slug]
        name, nickname, shape = (escape(member[field]) for field in ("name", "nickname", "shape"))
        identity = escape(member.get("contact_identity", member["identity"]))
        phone = f"+{number[:2]} {number[2:4]} {number[4:9]}-{number[9:]}"
        links.append(f'<a class="button button--outline contact-whatsapp" data-shape="{shape}" '
                     f'data-recipient="{nickname.lower()}" href="https://wa.me/{number}?text={message}">'
                     f'<img src="{prefix}assets/images/{shape}.svg" alt="" width="36" height="36">'
                     f'<span><strong>{nickname} · {name}</strong><small>Co-founder / {identity}</small></span>'
                     f'<span class="contact-number">{phone}</span><i aria-hidden="true"></i></a>')
    return "\n    ".join(links)


def fragment(name, prefix):
    return (COMPONENTS / (name + ".html")).read_text(encoding="utf-8").replace("{{root}}", prefix)


def render_portrait(slug, prefix):
    member = MEMBERS[slug]
    width, height = member["portrait"]
    return Template(fragment("portrait", prefix)).substitute(
        slug=slug, shape=escape(member["shape"]), portrait_alt=escape(member["portrait_alt"]),
        width=width, height=height,
    )


def render_social(slug, prefix):
    member = MEMBERS[slug]
    name = escape(member.get("short_name", member["name"]))
    links = []
    for icon, label in SOCIAL_NETWORKS.items():
        url = member["links"].get(icon)
        image = f'<img width="19" height="19" alt="" src="{prefix}components/team/{icon}.svg">'
        if url:
            links.append(f'<a href="{escape(url)}" aria-label="{label} de {name}" title="{label}" '
                         f'target="_blank" rel="noopener noreferrer">{image}</a>')
        elif not member["links"]:
            links.append(f'<span class="member-social__placeholder" aria-hidden="true">{image}</span>')
    if not member["links"]:
        links.append('<p class="member-social__status">Links pessoais em preparação.</p>')
    return Template(fragment("social", prefix)).substitute(links="\n".join(links))


def render_profile(slug, prefix):
    member = MEMBERS[slug]
    provisional = member.get("provisional", False)
    # Os perfis provisórios usam os textos de Leonardo até a revisão dos questionários.
    content = MEMBERS["leonardo"] if provisional else member
    name = escape(member["name"])
    identity = escape(member["identity"])
    if slug != "leonardo":
        identity = f'{identity} · {escape(member["nickname"])}'
    biography = Template((COMPONENTS / content["biography"]).read_text(encoding="utf-8").strip())
    description = f'Perfil de {name} na codigodalmazzo. Conteúdo biográfico provisório.' if provisional else escape(member["description"])
    return Template(fragment("profile", prefix)).substitute(
        name=name, short_name=escape(member.get("short_name", member["name"])),
        title=f"{name} — Co-founder da codigodalmazzo", description=description,
        identity=identity, preview_note=PREVIEW_NOTE if provisional else "",
        intro=escape(content["intro"]),
        biography=biography.substitute(full_name=escape(member.get("full_name", member["name"]))),
    )


def render_team(prefix):
    cards = []
    for slug, member in MEMBERS.items():
        name, identity, shape = (escape(member[field]) for field in ("name", "identity", "shape"))
        art = render_portrait(slug, prefix)
        bio = escape(member.get("card_bio", "Formação e trajetória serão compartilhadas após a revisão do perfil."))
        tags = "".join(f"<span>{escape(tag)}</span>" for tag in member.get("tags", ()))
        details = f'<div class="member-tags">{tags}</div>' if tags else ""
        if member["links"]:
            details += render_social(slug, prefix)
        action = (f'<a class="member-action" href="{prefix}team/{slug}/" '
                  f'aria-label="Ver perfil individual de {name}">Ver perfil individual ↗</a>')
        cards.append(fragment("card", prefix).format(name=name, identity=identity, shape=shape,
                     art=art, bio=bio, details=details, action=action))
    return '<div class="member-grid" data-stagger>' + "\n".join(cards) + '</div>'
