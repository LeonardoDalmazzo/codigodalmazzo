"""Gera as três ilustrações originais. Autoria opcional com Pillow e NumPy."""
from math import ceil, cos, floor, pi, sin, sqrt
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parents[1] / "assets/images"
TAU = 2 * pi


def turn(point, tilt, roll):
    x, y, z = point
    y, z = y * cos(tilt) - z * sin(tilt), y * sin(tilt) + z * cos(tilt)
    return x * cos(roll) - y * sin(roll), x * sin(roll) + y * cos(roll), z


def ring(t, angle):
    # Lâminas transversais de um toro com seção retangular arredondada e torção.
    def rounded(value):
        return (1 if value >= 0 else -1) * abs(value) ** .49
    a, b = .53 * rounded(cos(angle)), .68 * rounded(sin(angle))
    twist = t + .34
    radius = 1.15 + a * cos(twist) - b * sin(twist)
    return turn((radius * cos(t), radius * sin(t), a * sin(twist) + b * cos(twist)), .72, -.55)


def column(t, angle):
    height = (t / TAU - .5) * 2.45
    a = cos(angle)
    b = sin(angle)
    radius = 1.07 / max(abs(a), abs(b))
    twist = .22 + t * .24
    return turn((radius * cos(angle + twist), radius * sin(angle + twist), height), 1.03, -.16)


def wave(t, angle):
    a, b = 1.12 * cos(angle), .57 * sin(angle)
    twist = t * .73
    return turn((a * cos(twist) - b * sin(twist), (t / TAU - .5) * 3,
                 a * sin(twist) + b * cos(twist)), .29, -.49)


def normal(face):
    ax, ay, az = face[0]
    bx, by, bz = face[len(face) // 3]
    cx, cy, cz = face[2 * len(face) // 3]
    u, v, w = bx - ax, by - ay, bz - az
    i, j, k = cx - ax, cy - ay, cz - az
    nx, ny, nz = v*k-w*j, w*i-u*k, u*j-v*i
    length = max(1e-8, sqrt(nx*nx + ny*ny + nz*nz))
    return nx/length, ny/length, nz/length


def light(direction, edge):
    nx, ny, nz = direction
    sign = 1 if nz >= 0 else -1
    diffuse = max(0, sign * (-.47*nx + .68*ny + .56*nz))
    return round((68 + 176 * diffuse) if edge else (17 + 155 * diffuse))


def sculpture(name, surface, count):
    faces = []
    for index in range(count):
        t = TAU * index / count
        step = TAU * .39 / count
        front = [surface(t, TAU * s / 48) for s in range(48)]
        back = [surface(t + step, TAU * s / 48) for s in range(48)]
        faces.extend([(front, False), (back, False)])
        for s in range(48):
            faces.append(([front[s-1], front[s], back[s], back[s-1]], True))

    points = [pt for face, _ in faces for pt in face]
    xs, ys, _ = zip(*points)
    width, height = 1800, 1500
    scale = min(width * .92 / (max(xs) - min(xs)), height * .9 / (max(ys) - min(ys)))
    center_x, center_y = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    pixels = np.zeros((height, width, 4), dtype=np.uint8)
    depth = np.full((height, width), -np.inf, dtype=np.float32)
    # A ordem de visibilidade varia dentro de uma mesma lâmina inclinada.
    # Comparamos a profundidade por pixel antes de pintar cada face.
    for face, edge in faces:
        nx, ny, nz = normal(face)
        if abs(nz) < 1e-5:
            continue
        coords = [(width/2 + (x-center_x)*scale, height/2 - (y-center_y)*scale) for x,y,_ in face]
        px, py = zip(*coords)
        left, right = floor(min(px)), ceil(max(px)) + 1
        top, bottom = floor(min(py)), ceil(max(py)) + 1
        mask = Image.new("1", (right-left, bottom-top))
        ImageDraw.Draw(mask).polygon([(x-left, y-top) for x, y in coords], fill=1)
        rows, cols = np.ogrid[top:bottom, left:right]
        z = face[0][2] + ((rows-py[0])*ny - (cols-px[0])*nx) / (nz*scale)
        local_depth = depth[top:bottom, left:right]
        visible = np.asarray(mask) & (z > local_depth)
        local_depth[visible] = z[visible]
        shade = light((nx, ny, nz), edge)
        pixels[top:bottom, left:right][visible] = (shade, shade, shade, 255)
    image = Image.fromarray(pixels)
    for out_width in (480, 960):
        scaled = image.resize((out_width, out_width * 5 // 6), Image.Resampling.LANCZOS)
        scaled.save(OUT / f"{name}-{out_width}.webp", quality=89, method=6)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    sculpture("toro", ring, 110)
    sculpture("onda", wave, 78)
    sculpture("torre", column, 45)
