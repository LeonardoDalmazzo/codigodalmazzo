"""Renderiza os cards estáticos e os fragmentos compartilhados do perfil."""
from pathlib import Path

COMPONENTS = Path(__file__).resolve().parents[1] / "components/team"
MEMBERS = (
    ("leonardo", "Leonardo Dalmazzo", "Development", "toro"),
    ("jader", "Jader", "Design", "helice"),
    ("lucas", "Lucas", "Tech", "torre"),
)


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
