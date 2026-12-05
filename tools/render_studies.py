"""Desenha os três estudos da marca em SVG, usando apenas a biblioteca padrão."""
from math import cos, pi, sin, tau
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets/images"


def torus():
    # A rotação de uma elipse excêntrica conserva a abertura central.
    for index in range(40):
        yield (f'<ellipse cx="310" cy="200" rx="92" ry="85" '
               f'transform="rotate({9 * index} 240 200)"/>')


def helix():
    for index in range(33):
        t = index / 32
        cx = 240 + 37 * sin(tau * (t - .04))
        cy = 73 + 255 * t
        rx = 103 - 22 * sin(pi * t) ** 2
        ry = 35 + 6 * cos(tau * t)
        angle = -25 + 42 * t + 8 * sin(tau * t)
        yield (f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" '
               f'transform="rotate({angle:.2f} {cx:.2f} {cy:.2f})"/>')


def tower():
    # Quatro vértices percorrem trilhas próprias, do plano superior à ponta.
    top = ((118, 77), (238, 42), (366, 80), (242, 118))
    base = ((150, 84), (253, 151), (358, 247), (264, 365))
    for index in range(27):
        t = index / 26
        points = []
        for (x, y), (end_x, end_y) in zip(top, base):
            points.append(f"{x + (end_x-x)*t:.2f},{y + (end_y-y)*t:.2f}")
        yield f'<polygon points="{" ".join(points)}"/>'


def write_svg(name, title, contours):
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 400" width="480" height="400" color="#111">',
             f'  <title>{title}</title>',
             '  <g id="lines" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round">']
    lines.extend(f"    {contour}" for contour in contours)
    lines.extend(["  </g>", "</svg>", ""])
    (OUT / f"{name}.svg").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    write_svg("toro", "Toro · integração e continuidade", torus())
    write_svg("helice", "Hélice · criatividade e movimento", helix())
    write_svg("torre", "Torre · estrutura e engenharia", tower())
