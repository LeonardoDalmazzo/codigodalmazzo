"""Renderiza os cards estáticos e os fragmentos compartilhados do perfil."""
from pathlib import Path
from urllib.parse import quote

COMPONENTS = Path(__file__).resolve().parents[1] / "components/team"
MEMBERS = (
    ("leonardo", "Leonardo Dalmazzo", "Development", "toro"),
    ("jader", "Jader", "Design", "helice"),
    ("lucas", "Lucas", "Tech", "torre"),
)

# O diretório e os canais usam o mesmo identificador de colaborador.
CHANNELS = {
    "leonardo": ("Leo", "5511991795884"),
    "lucas": ("Luo", "5511992061423"),
    "jader": ("Jah", "5511967619783"),
}

def contact_channels(prefix):
    message = quote("Olá! Conheci a codigodalmazzo pelo site e gostaria de conversar sobre uma ideia ou projeto.")
    members = {slug: (name, identity, shape) for slug, name, identity, shape in MEMBERS}
    links = []
    for slug, (nickname, number) in CHANNELS.items():
        name, identity, shape = members[slug]
        phone = f"+{number[:2]} {number[2:4]} {number[4:9]}-{number[9:]}"
        links.append(f'<a class="button button--outline contact-whatsapp" data-shape="{shape}" '
                     f'data-recipient="{nickname.lower()}" href="https://wa.me/{number}?text={message}">'
                     f'<img src="{prefix}assets/images/{shape}.svg" alt="" width="36" height="36">'
                     f'<span><strong>{nickname} · {name}</strong><small>Co-founder / {identity}</small></span>'
                     f'<span class="contact-number">{phone}</span><i aria-hidden="true"></i></a>')
    return "\n    ".join(links)


def fragment(name, prefix):
    return (COMPONENTS / (name + ".html")).read_text(encoding="utf-8").replace("{{root}}", prefix)


def render_team(prefix):
    cards = []
    for slug, name, identity, shape in MEMBERS:
        if slug == "leonardo":
            art = fragment("portrait", prefix)
            bio = "Desenvolvedor Full Stack e profissional de TI. Cursa MBA em Marketing Digital no Instituto Infnet."
            details = '<div class="member-tags"><span>ADS · UNIP</span><span>C# / .NET</span></div>' + fragment("social", prefix)
            action = f'<a class="member-action" href="{prefix}team/leonardo/">Ver perfil individual ↗</a>'
        else:
            art = f'<div class="member-art" data-shape="{shape}"><span class="member-silhouette" aria-hidden="true"></span></div>'
            bio = "Formação e trajetória serão compartilhadas após a revisão do perfil."
            details = ""
            action = '<span class="member-action">Perfil em preparação</span>'
        cards.append(fragment("card", prefix).format(name=name, identity=identity, shape=shape,
                     art=art, bio=bio, details=details, action=action))
    return '<div class="member-grid" data-stagger>' + "\n".join(cards) + '</div>'
