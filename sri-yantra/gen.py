#!/usr/bin/env python3
"""Generate a golden Sri Yantra (Shree Yantra) as a clean, editable SVG.

World coords: center (0,0), y UP. Convert to SVG (y down) at emit time.
Every Sri Yantra triangle is isosceles & symmetric about the vertical axis,
so each is (apex_y, base_y, half_width).
"""
import math

VIEW = 1000
R = 360.0                     # world unit -> px
CX = CY = VIEW / 2.0

# ---------------------------------------------------------------- triangles
# apex_y, base_y, half_width.  UP = apex above base; DN = apex below base.
UP = [
    ( 0.80, -0.40, 0.600),    # largest: apex at top
    ( 0.46, -0.56, 0.520),
    ( 0.20, -0.34, 0.355),
    ( 0.34, -0.10, 0.205),
]
DN = [
    (-0.80,  0.40, 0.600),    # largest: apex at bottom
    (-0.46,  0.56, 0.520),
    (-0.20,  0.34, 0.355),
    (-0.34,  0.10, 0.205),
    ( 0.00,  0.18, 0.120),    # innermost, base just above center
]


def P(x, y):
    return (CX + x * R, CY - y * R)


def fmt(p):
    return f"{p[0]:.2f},{p[1]:.2f}"


def tri(apex_y, base_y, hw):
    pts = [P(0, apex_y), P(-hw, base_y), P(hw, base_y)]
    return f'<polygon points="{fmt(pts[0])} {fmt(pts[1])} {fmt(pts[2])}"/>'


def circle(r, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<circle cx="{CX:.2f}" cy="{CY:.2f}" r="{r*R:.2f}"{c}/>'


def polar(ang_deg, rad):
    a = math.radians(ang_deg)
    return (CX + rad * R * math.cos(a), CY - rad * R * math.sin(a))


def petal(ang, ri, ro, half):
    pl = polar(ang - half, ri)
    pr = polar(ang + half, ri)
    tip = polar(ang, ro)
    cl = polar(ang - half, ro * 0.96)
    cr = polar(ang + half, ro * 0.96)
    return (f'<path d="M {pl[0]:.2f} {pl[1]:.2f} '
            f'Q {cl[0]:.2f} {cl[1]:.2f} {tip[0]:.2f} {tip[1]:.2f} '
            f'Q {cr[0]:.2f} {cr[1]:.2f} {pr[0]:.2f} {pr[1]:.2f} Z"/>')


def lotus(n, ri, ro, fill=0.86):
    step = 360.0 / n
    half = step / 2.0 * fill
    return [petal(i * step + 90, ri, ro, half) for i in range(n)]


def bhupura(inner):
    out = []
    for s in (inner, inner * 1.05, inner * 1.10):
        d = s * R
        out.append(f'<rect x="{CX-d:.2f}" y="{CY-d:.2f}" width="{2*d:.2f}" height="{2*d:.2f}"/>')
    d = inner * 1.10 * R
    depth = (inner * 1.10 - inner) * R
    g = d * 0.14
    for (x, y, w, h) in [
        (CX - g, CY - d, 2 * g, depth),
        (CX - g, CY + d - depth, 2 * g, depth),
        (CX - d, CY - g, depth, 2 * g),
        (CX + d - depth, CY - g, depth, 2 * g),
    ]:
        out.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"/>')
    return out


def yantra_core():
    parts = []
    for (a, b, h) in UP:
        parts.append(tri(a, b, h))
    for (a, b, h) in DN:
        parts.append(tri(a, b, h))
    parts.append(f'<circle cx="{CX:.2f}" cy="{CY:.2f}" r="7" fill="url(#gold)" stroke="none"/>')
    return parts


def build(style="medallion"):
    parts = []
    if style == "full":
        parts += bhupura(1.22)
        parts.append(circle(1.20))
        parts += lotus(16, 1.00, 1.17)
        parts.append(circle(0.99))
        parts += lotus(8, 0.82, 0.97, fill=0.80)
        parts.append(circle(0.81))
        parts.append(circle(0.78))
        parts += yantra_core()
    elif style == "core":  # triangles + bindu only
        parts += yantra_core()
    else:  # circular medallion (matches the Auric Bloom centerpiece)
        parts.append(circle(1.16))
        parts.append(circle(1.10))
        parts += lotus(16, 0.94, 1.08, fill=0.84)
        parts.append(circle(0.92))
        parts.append(circle(0.80))
        parts += yantra_core()

    body = "\n".join("    " + p for p in parts)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VIEW} {VIEW}" width="{VIEW}" height="{VIEW}">
  <defs>
    <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#F7E7A6"/>
      <stop offset="0.5" stop-color="#D9B44A"/>
      <stop offset="1" stop-color="#9C7A28"/>
    </linearGradient>
  </defs>
  <g fill="none" stroke="url(#gold)" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round">
{body}
  </g>
</svg>'''


if __name__ == "__main__":
    open("sri-yantra-medallion.svg", "w").write(build("medallion"))
    open("sri-yantra-full.svg", "w").write(build("full"))
    open("sri-yantra-core.svg", "w").write(build("core"))
    print("ok")
