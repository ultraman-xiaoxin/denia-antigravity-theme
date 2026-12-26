"""Generate animated anime-style chat wallpapers for the Denia theme.

light: pastel pink→lavender→sky wash, iridescent bubbles, gold six-point stars,
       a crystal star (from the key art), silk ribbons, sparkles.
dark : void-purple night, translucent bubbles, an anime black hole
       (Breakdown Form motif) with swirling accretion ring, dark cores,
       void particles spiraling inward, sparkles.
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(parents=True, exist_ok=True)
W, H = 1600, 1000


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def star_path(cx, cy, r_out, r_in, n=6, rot=-90):
    pts = []
    for i in range(n * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180 / n)
        pts.append(f"{f(cx + r * math.cos(a))},{f(cy + r * math.sin(a))}")
    return "M" + " L".join(pts) + " Z"


def sparkle_path(cx, cy, r):
    k = r * 0.16
    return (f"M{f(cx)},{f(cy - r)} Q{f(cx + k)},{f(cy - k)} {f(cx + r)},{f(cy)} "
            f"Q{f(cx + k)},{f(cy + k)} {f(cx)},{f(cy + r)} Q{f(cx - k)},{f(cy + k)} {f(cx - r)},{f(cy)} "
            f"Q{f(cx - k)},{f(cy - k)} {f(cx)},{f(cy - r)} Z")


BASE_CSS = f"""
@keyframes rise {{ from {{ transform: translateY(0); }} to {{ transform: translateY(-{H + 420}px); }} }}
@keyframes sway {{ 0%,100% {{ transform: translateX(-16px); }} 50% {{ transform: translateX(16px); }} }}
@keyframes twinkle {{ 0%,100% {{ opacity: .1; transform: scale(.6); }} 50% {{ opacity: 1; transform: scale(1); }} }}
@keyframes drift {{ 0%,100% {{ transform: translateY(0) rotate(0deg); }} 50% {{ transform: translateY(-14px) rotate(10deg); }} }}
@keyframes spin {{ to {{ transform: rotate(360deg); }} }}
@keyframes spinr {{ to {{ transform: rotate(-360deg); }} }}
@keyframes flow {{ to {{ stroke-dashoffset: -600; }} }}
@keyframes breathe {{ 0%,100% {{ opacity: .55; }} 50% {{ opacity: 1; }} }}
@keyframes ribbon {{ 0%,100% {{ transform: translate(0,0) skewY(0deg); }} 50% {{ transform: translate(10px,-12px) skewY(-2deg); }} }}
.r {{ animation: rise linear infinite; }}
.s {{ animation: sway ease-in-out infinite; }}
.t, .d {{ transform-box: fill-box; transform-origin: center; }}
.t {{ animation: twinkle ease-in-out infinite; }}
.d {{ animation: drift ease-in-out infinite; }}
.spin {{ animation: spin linear infinite; }}
.spinr {{ animation: spinr linear infinite; }}
.flow {{ animation: flow linear infinite; }}
.br {{ animation: breathe ease-in-out infinite; }}
.rb {{ animation: ribbon 14s ease-in-out infinite; }}
"""
REDUCED = "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }"


def bubble_def(p):
    stops = "".join(
        f'<stop offset="{i / (len(p["iri"]) - 1):.2f}" stop-color="{c}"/>' for i, c in enumerate(p["iri"]))
    return (
        '<radialGradient id="bub" cx="42%" cy="38%" r="62%">'
        f'<stop offset="0" stop-color="#ffffff" stop-opacity="0"/>'
        f'<stop offset="0.66" stop-color="#ffffff" stop-opacity="0.02"/>'
        f'<stop offset="0.88" stop-color="{p["edge2"]}" stop-opacity="{p["edge_a"] * 0.55:.2f}"/>'
        f'<stop offset="1" stop-color="{p["edge"]}" stop-opacity="{p["edge_a"]:.2f}"/>'
        "</radialGradient>"
        f'<linearGradient id="iri" x1="0" y1="0" x2="1" y2="1">{stops}</linearGradient>'
        '<g id="b">'
        '<circle r="1" fill="url(#bub)"/>'
        f'<circle r="0.985" fill="none" stroke="url(#iri)" stroke-width="0.028" stroke-opacity="{p["stroke_a"]}"/>'
        f'<path d="M-0.62,-0.38 A0.72,0.72 0 0 1 -0.12,-0.74" fill="none" stroke="#fff" '
        f'stroke-opacity="{p["hi_a"]}" stroke-width="0.065" stroke-linecap="round"/>'
        f'<ellipse cx="-0.36" cy="-0.5" rx="0.085" ry="0.055" fill="#fff" fill-opacity="{p["hi_a"]}" '
        'transform="rotate(-35 -0.36 -0.5)"/>'
        f'<path d="M0.55,0.45 A0.72,0.72 0 0 1 0.2,0.7" fill="none" stroke="#fff" '
        f'stroke-opacity="{p["hi_a"] * 0.45:.2f}" stroke-width="0.03" stroke-linecap="round"/>'
        "</g>"
    )


def bubbles(rnd, p, n=24, avoid=()):
    out = [f'<g opacity="{p["bubble_op"]}">']
    for _ in range(n):
        side = rnd.random()
        x = rnd.uniform(20, 430) if side < 0.42 else rnd.uniform(1170, 1580) if side < 0.84 else rnd.uniform(450, 1150)
        big = rnd.random() < 0.25
        r = rnd.uniform(44, 88) if big else rnd.uniform(9, 36)
        if 450 < x < 1150:
            r = min(r, 22)
        dur = rnd.uniform(24, 42) * (1.25 if big else 1.0)
        sway = rnd.uniform(5, 9)
        out.append(
            f'<g class="r" style="animation-duration:{dur:.1f}s;animation-delay:-{rnd.uniform(0, dur):.1f}s">'
            f'<g class="s" style="animation-duration:{sway:.1f}s;animation-delay:-{rnd.uniform(0, sway):.1f}s">'
            f'<use href="#b" transform="translate({x:.0f} {H + 130 + r:.0f}) scale({r:.1f})"/></g></g>')
    out.append("</g>")
    return out


def sparkles(rnd, color, alpha, n=22, zones=((20, 440), (1160, 1580))):
    out = []
    for _ in range(n):
        lo, hi = rnd.choice(zones)
        x, y, r = rnd.uniform(lo, hi), rnd.uniform(30, H - 30), rnd.uniform(4, 11)
        dur = rnd.uniform(2.5, 5.5)
        out.append(
            f'<path class="t" style="animation-duration:{dur:.1f}s;animation-delay:-{rnd.uniform(0, dur):.1f}s" '
            f'd="{sparkle_path(x, y, r)}" fill="{color}" fill-opacity="{alpha}"/>')
    return out


def gold_star(rnd, x, y, ro, op=0.85):
    dur = rnd.uniform(6, 10)
    return (
        f'<g class="d" style="animation-duration:{dur:.1f}s;animation-delay:-{rnd.uniform(0, dur):.1f}s" opacity="{op}">'
        f'<path d="{star_path(x, y, ro, ro * 0.5)}" fill="url(#gold)" stroke="#fff6d8" stroke-width="1.4" stroke-linejoin="round"/>'
        f'<path d="{star_path(x - ro * 0.12, y - ro * 0.12, ro * 0.42, ro * 0.2)}" fill="#fff" fill-opacity="0.55"/>'
        "</g>")


# --------------------------------------------------------------------------- light
def build_light():
    rnd = random.Random(7)
    p = dict(iri=["#f58bc0", "#c9a2ff", "#9fd8f5", "#ffd58a", "#f58bc0"],
             edge="#ef9cc8", edge2="#b9a2f0", edge_a=0.2, stroke_a=0.42, hi_a=0.75, bubble_op=0.5)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">',
        "<defs>", f"<style>{BASE_CSS}{REDUCED}</style>", bubble_def(p),
        '<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe9a6"/>'
        '<stop offset="0.55" stop-color="#f4c25c"/><stop offset="1" stop-color="#e39a3b"/></linearGradient>',
        # key-art wash: pink (left) → lavender (center-top) → sky (top-right)
        '<radialGradient id="wPink" cx="0%" cy="45%" r="55%"><stop offset="0" stop-color="#f7a9cf" stop-opacity=".5"/><stop offset="1" stop-color="#f7a9cf" stop-opacity="0"/></radialGradient>',
        '<radialGradient id="wLav" cx="62%" cy="0%" r="55%"><stop offset="0" stop-color="#cdb5f2" stop-opacity=".42"/><stop offset="1" stop-color="#cdb5f2" stop-opacity="0"/></radialGradient>',
        '<radialGradient id="wSky" cx="100%" cy="12%" r="42%"><stop offset="0" stop-color="#b6d3f7" stop-opacity=".5"/><stop offset="1" stop-color="#b6d3f7" stop-opacity="0"/></radialGradient>',
        '<radialGradient id="wRose" cx="100%" cy="100%" r="45%"><stop offset="0" stop-color="#f4a2c6" stop-opacity=".45"/><stop offset="1" stop-color="#f4a2c6" stop-opacity="0"/></radialGradient>',
        '<linearGradient id="silk" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
        '<stop offset=".45" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#fbd3e8" stop-opacity="0"/></linearGradient>',
        '<linearGradient id="crys" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".7"/>'
        '<stop offset="1" stop-color="#f7b6d8" stop-opacity=".35"/></linearGradient>',
        "</defs>",
        f'<rect width="{W}" height="{H}" fill="url(#wPink)"/>',
        f'<rect width="{W}" height="{H}" fill="url(#wLav)"/>',
        f'<rect width="{W}" height="{H}" fill="url(#wSky)"/>',
        f'<rect width="{W}" height="{H}" fill="url(#wRose)"/>',
        # silk ribbons sweeping from the left edge (the white swoosh in the art)
        '<g class="rb" opacity=".7">'
        '<path d="M-60,620 C140,520 260,300 520,120 C600,64 660,30 720,-20" fill="none" stroke="url(#silk)" stroke-width="46" stroke-linecap="round"/>'
        '<path d="M-60,700 C170,600 300,380 560,180" fill="none" stroke="url(#silk)" stroke-width="10" stroke-linecap="round" opacity=".7"/>'
        '</g>'
        '<g class="rb" style="animation-delay:-7s" opacity=".55">'
        '<path d="M1660,860 C1480,800 1380,900 1220,1060" fill="none" stroke="url(#silk)" stroke-width="30" stroke-linecap="round"/>'
        '</g>',
    ]
    parts += bubbles(rnd, p, n=24)

    # crystal star (stellated star from the key art): hexagram + facet lines, slowly turning
    cx, cy, R = 330, 330, 62
    tri1 = " ".join(f"{f(cx + R * math.cos(math.radians(-90 + k * 120)))},{f(cy + R * math.sin(math.radians(-90 + k * 120)))}" for k in range(3))
    tri2 = " ".join(f"{f(cx + R * math.cos(math.radians(90 + k * 120)))},{f(cy + R * math.sin(math.radians(90 + k * 120)))}" for k in range(3))
    facets = "".join(
        f'<line x1="{cx}" y1="{cy}" x2="{f(cx + R * math.cos(math.radians(-90 + k * 60)))}" y2="{f(cy + R * math.sin(math.radians(-90 + k * 60)))}"/>'
        for k in range(6))
    parts.append(
        f'<g class="d" style="animation-duration:11s" opacity=".85">'
        f'<g class="spin" style="animation-duration:60s;transform-box:fill-box;transform-origin:center">'
        f'<polygon points="{tri1}" fill="url(#crys)"/><polygon points="{tri2}" fill="url(#crys)"/>'
        f'<g fill="none" stroke="#e8b25a" stroke-width="2" stroke-linejoin="round">'
        f'<polygon points="{tri1}"/><polygon points="{tri2}"/></g>'
        f'<g stroke="#e8b25a" stroke-width="1" stroke-opacity=".7">{facets}</g>'
        "</g></g>")

    for (x, y, ro, op) in [(120, 200, 40, .85), (230, 470, 22, .8), (1500, 150, 26, .75),
                           (1430, 820, 20, .7), (170, 820, 16, .7), (1550, 540, 13, .65)]:
        parts.append(gold_star(rnd, x, y, ro, op))
    parts += sparkles(rnd, "#ffffff", 0.95, n=24)
    parts += sparkles(rnd, "#f6c86a", 0.75, n=8)
    parts.append("</svg>")
    return "\n".join(parts)


# --------------------------------------------------------------------------- dark
def black_hole(cx, cy, R, uid, spin=40, tilt=-14, particles=0, rnd=None, op=1.0):
    """Anime-style black hole: glow, lensed halo, swirling accretion ring, event horizon."""
    rx, ry = R * 2.7, R * 0.62
    s = [f'<g transform="translate({cx} {cy})" opacity="{op}">']
    # outer bloom
    s.append(f'<circle r="{R * 3.6:.0f}" fill="url(#bloom)"/>')
    # faint void swirl arms being pulled in
    arms = []
    for k in range(3):
        pts = []
        for i in range(41):
            t = i / 40
            a = math.radians(k * 120 + t * 320)
            rr = R * (3.5 - 2.3 * t)
            pts.append(f"{rr * math.cos(a):.1f},{rr * math.sin(a):.1f}")
        arms.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{["#c77dff", "#ff8fc8", "#9d6bff"][k]}" '
                    f'stroke-width="{max(1.5, R * 0.07):.1f}" stroke-linecap="round" opacity=".28"/>')
    s.append(f'<g transform="rotate({tilt}) scale(1 0.55)"><g class="spinr" style="animation-duration:{spin * 2}s">'
             + "".join(arms) + "</g></g>")
    # lensed halo (the ring arcing over the top, like the halo over her head)
    s.append(f'<g class="br" style="animation-duration:6s">'
             f'<circle r="{R * 1.45:.1f}" fill="none" stroke="url(#ringGrad)" stroke-width="{R * 0.22:.1f}" filter="url(#soft)" opacity=".75"/>'
             f'<circle r="{R * 1.32:.1f}" fill="none" stroke="#ffe3f2" stroke-width="{max(1.2, R * 0.03):.1f}" opacity=".8"/></g>')
    s.append(f'<g transform="rotate({tilt})">')
    # back half of the accretion disk
    s.append(f'<ellipse rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="url(#diskGrad)" stroke-width="{R * 0.34:.1f}" filter="url(#soft)" opacity=".55"/>')
    s.append(f'<ellipse class="flow" style="animation-duration:{spin * 0.25:.0f}s" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" '
             f'stroke="#ffd6ec" stroke-width="{max(1.5, R * 0.05):.1f}" stroke-dasharray="{R * 0.9:.0f} {R * 0.5:.0f} {R * 0.2:.0f} {R * 0.4:.0f}" '
             f'stroke-linecap="round" opacity=".85"/>')
    s.append("</g>")
    # event horizon
    s.append(f'<circle r="{R:.1f}" fill="url(#hole)"/>')
    s.append(f'<circle r="{R * 1.04:.1f}" fill="none" stroke="#ff9ecf" stroke-width="{max(1.5, R * 0.06):.1f}" filter="url(#soft)"/>')
    s.append(f'<circle r="{R * 1.02:.1f}" fill="none" stroke="#fff0f8" stroke-width="{max(0.8, R * 0.018):.1f}" opacity=".9"/>')
    # front half of the disk (lower arc passes in front of the hole)
    s.append(f'<g transform="rotate({tilt})">'
             f'<path d="M{-rx:.1f},0 A{rx:.1f},{ry:.1f} 0 0 0 {rx:.1f},0" fill="none" stroke="url(#diskGrad)" stroke-width="{R * 0.3:.1f}" filter="url(#soft)" opacity=".75"/>'
             f'<path class="flow" style="animation-duration:{spin * 0.2:.0f}s" d="M{-rx:.1f},0 A{rx:.1f},{ry:.1f} 0 0 0 {rx:.1f},0" fill="none" '
             f'stroke="#fff" stroke-width="{max(1.2, R * 0.035):.1f}" stroke-dasharray="{R * 0.6:.0f} {R * 0.35:.0f}" stroke-linecap="round" opacity=".9"/>'
             "</g>")
    # orbiting motes + inward-spiraling void particles
    s.append(f'<g transform="rotate({tilt}) scale(1 0.4)"><g class="spin" style="animation-duration:{spin}s">')
    for k in range(6):
        a = math.radians(k * 60 + 15)
        rr = R * (1.9 + 0.25 * (k % 3))
        s.append(f'<circle cx="{rr * math.cos(a):.1f}" cy="{rr * math.sin(a):.1f}" r="{max(1.4, R * 0.05):.1f}" fill="#ffd1ea" opacity=".85"/>')
    s.append("</g></g>")
    if particles and rnd:
        for k in range(particles):
            dur = rnd.uniform(5, 9)
            start = rnd.uniform(0, 360)
            s.append(f'<g transform="rotate({start:.0f})"><circle class="vp" r="{rnd.uniform(1.6, 3.2):.1f}" '
                     f'fill="{rnd.choice(["#ff9ecf", "#d7a8ff", "#ffffff"])}" '
                     f'style="animation-duration:{dur:.1f}s;animation-delay:-{rnd.uniform(0, dur):.1f}s;--d:{R * rnd.uniform(3.2, 4.4):.0f}px"/></g>')
    s.append("</g>")
    return s


def dark_core(rnd, x, y, r):
    dur = rnd.uniform(7, 11)
    return (
        f'<g class="d" style="animation-duration:{dur:.1f}s;animation-delay:-{rnd.uniform(0, dur):.1f}s">'
        f'<circle cx="{x}" cy="{y}" r="{r * 2.4:.1f}" fill="url(#bloom)"/>'
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#hole)"/>'
        f'<circle cx="{x}" cy="{y}" r="{r * 1.06:.1f}" fill="none" stroke="#ff9ecf" stroke-width="1.6" opacity=".9"/>'
        f'<ellipse cx="{x}" cy="{y}" rx="{r * 1.9:.1f}" ry="{r * 0.45:.1f}" fill="none" stroke="#d7a8ff" stroke-width="1.2" '
        f'opacity=".7" transform="rotate(-18 {x} {y})"/>'
        f'<path d="{sparkle_path(x - r * 0.35, y - r * 0.35, r * 0.28)}" fill="#ffd6ec" opacity=".8"/>'
        "</g>")


def build_dark():
    rnd = random.Random(11)
    p = dict(iri=["#ff9ecf", "#d7a8ff", "#9ee6f2", "#ffd58a", "#ff9ecf"],
             edge="#f58bc0", edge2="#9d7cf0", edge_a=0.14, stroke_a=0.38, hi_a=0.55, bubble_op=0.4)
    css = BASE_CSS + """
@keyframes spiral { 0% { transform: rotate(0deg) translateX(var(--d)) scale(1); opacity: 0; }
  15% { opacity: 1; } 85% { opacity: .9; }
  100% { transform: rotate(420deg) translateX(0px) scale(.15); opacity: 0; } }
.vp { animation: spiral linear infinite; }
"""
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">',
        "<defs>", f"<style>{css}{REDUCED}</style>", bubble_def(p),
        '<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>',
        '<radialGradient id="hole" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#05020a"/>'
        '<stop offset=".78" stop-color="#0b0414"/><stop offset=".95" stop-color="#2a0f3a"/><stop offset="1" stop-color="#5a1f5e"/></radialGradient>',
        '<radialGradient id="bloom" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#c25fd8" stop-opacity=".35"/>'
        '<stop offset=".45" stop-color="#8a3fc4" stop-opacity=".14"/><stop offset="1" stop-color="#3a1a6a" stop-opacity="0"/></radialGradient>',
        '<linearGradient id="diskGrad" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9d6bff"/>'
        '<stop offset=".35" stop-color="#ff8fc8"/><stop offset=".55" stop-color="#ffe0f0"/><stop offset=".75" stop-color="#ff8fc8"/>'
        '<stop offset="1" stop-color="#9d6bff"/></linearGradient>',
        '<linearGradient id="ringGrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd1ea"/>'
        '<stop offset=".5" stop-color="#d07cf0"/><stop offset="1" stop-color="#6b3fc4" stop-opacity=".3"/></linearGradient>',
        '<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe9a6"/>'
        '<stop offset="1" stop-color="#e39a3b"/></linearGradient>',
        '<radialGradient id="w1" cx="92%" cy="10%" r="55%"><stop offset="0" stop-color="#7a2a8a" stop-opacity=".38"/><stop offset="1" stop-color="#7a2a8a" stop-opacity="0"/></radialGradient>',
        '<radialGradient id="w2" cx="4%" cy="96%" r="55%"><stop offset="0" stop-color="#4a2a9a" stop-opacity=".34"/><stop offset="1" stop-color="#4a2a9a" stop-opacity="0"/></radialGradient>',
        '<radialGradient id="w3" cx="8%" cy="12%" r="38%"><stop offset="0" stop-color="#c2307a" stop-opacity=".16"/><stop offset="1" stop-color="#c2307a" stop-opacity="0"/></radialGradient>',
        "</defs>",
        f'<rect width="{W}" height="{H}" fill="url(#w1)"/>',
        f'<rect width="{W}" height="{H}" fill="url(#w2)"/>',
        f'<rect width="{W}" height="{H}" fill="url(#w3)"/>',
    ]
    # distant starfield dots
    for _ in range(70):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        if 470 < x < 1130:
            continue
        parts.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(.6, 1.6):.1f}" fill="#f3dcff" opacity="{rnd.uniform(.25, .7):.2f}"/>')

    parts += black_hole(1395, 200, 62, "main", spin=36, tilt=-14, particles=16, rnd=rnd)
    parts += black_hole(215, 835, 24, "far", spin=24, tilt=12, particles=6, rnd=rnd, op=0.8)
    parts += bubbles(rnd, p, n=22)
    for (x, y, r) in [(140, 260, 13), (330, 560, 8), (1470, 640, 10), (1260, 880, 7)]:
        parts.append(dark_core(rnd, x, y, r))
    for (x, y, ro, op) in [(1540, 430, 12, .5), (90, 470, 14, .5)]:
        parts.append(gold_star(rnd, x, y, ro, op))
    parts += sparkles(rnd, "#ffe6f4", 0.85, n=22)
    parts.append("</svg>")
    return "\n".join(parts)


for mode, fn in (("light", build_light), ("dark", build_dark)):
    path = OUT / f"bubbles-{mode}.svg"
    path.write_text(fn(), encoding="utf-8")
    print(path, path.stat().st_size)
