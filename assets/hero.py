"""Build the profile hero + buttons as self-contained SVGs (text outlined to paths).

Text is shaped with HarfBuzz and written as <path> outlines, so the SVGs look the
same whatever fonts the viewer has. Fonts (all SIL OFL), from github.com/google/fonts:
  ofl/playfairdisplay/PlayfairDisplay-Italic[wght].ttf
  ofl/inter/Inter[opsz,wght].ttf
  ofl/ibmplexmono/IBMPlexMono-Regular.ttf, IBMPlexMono-Medium.ttf
  ofl/notoserifsc/NotoSerifSC[wght].ttf

usage:
  pip install fonttools uharfbuzz
  python -I assets/hero.py <fonts_dir> assets [seed]   # seed shapes the ring waves (default 3)
"""
import math
import random
import sys
from pathlib import Path

import uharfbuzz as hb

FONTS = Path(sys.argv[1])
OUT = Path(sys.argv[2])
SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 3

THEMES = {
    "light": dict(
        ink="#16181d", text="#3d4148", gray="#5f646c", muted="#8b9098", rule="#d9d6cf",
        pill_fill="#eceef2", pill_stroke="#c7cbd3", blue="#1d5fd6", red="#e0472a",
        ring="#dcd8d0", rim="#4a4c50", tick="#b9b5ad", cap_fill="#f4f3ef", cap_stroke="#c9c6bf",
        blue_fill=("#1d5fd6", 0.16), red_fill=("#e0472a", 0.15), label="#22252a", page="#ffffff",
    ),
    "dark": dict(
        ink="#e9e7e2", text="#c9ccd1", gray="#a2a7ae", muted="#7f858d", rule="#30363d",
        pill_fill="#161b22", pill_stroke="#363d46", blue="#5b8eff", red="#ff6b4b",
        ring="#2a3038", rim="#9aa1a9", tick="#4a515a", cap_fill="#141920", cap_stroke="#363d46",
        blue_fill=("#5b8eff", 0.18), red_fill=("#ff6b4b", 0.16), label="#dfe2e6", page="#0d1117",
    ),
}


class Face:
    def __init__(self, key, file, wght=None):
        self.key = key
        face = hb.Face(hb.Blob.from_file_path(str(FONTS / file)))
        self.upem = face.upem
        self.font = hb.Font(face)
        if wght is not None:
            self.font.set_variations({"wght": wght})

    def shape(self, text):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.font, buf, {"kern": True, "liga": True})
        return [(i.codepoint, p.x_advance, p.x_offset, p.y_offset)
                for i, p in zip(buf.glyph_infos, buf.glyph_positions)]

    def outline(self, gid):
        d = []
        fmt = lambda *v: " ".join(str(round(x)) for x in v)
        self.font.draw_glyph_with_pen(gid, _Pen(d, fmt))
        return "".join(d)


class _Pen:
    def __init__(self, d, fmt):
        self.d, self.f = d, fmt

    def moveTo(self, p): self.d.append("M" + self.f(*p))
    def lineTo(self, p): self.d.append("L" + self.f(*p))
    def qCurveTo(self, *ps):  # TrueType quadratic spline, implied on-curve points
        *offs, end = ps
        for i, c in enumerate(offs):
            nxt = end if i == len(offs) - 1 else ((c[0] + offs[i + 1][0]) / 2, (c[1] + offs[i + 1][1]) / 2)
            self.d.append("Q" + self.f(*c, *nxt))
    def curveTo(self, a, b, c): self.d.append("C" + self.f(*a, *b, *c))
    def closePath(self): self.d.append("Z")
    def endPath(self): pass


FACES = {
    "display": Face("pd", "PlayfairDisplay-Italic[wght].ttf", 800),
    "sans_b": Face("ib", "Inter[opsz,wght].ttf", 760),
    "sans_m": Face("im", "Inter[opsz,wght].ttf", 520),
    "sans": Face("ir", "Inter[opsz,wght].ttf", 420),
    "mono": Face("mr", "IBMPlexMono-Regular.ttf"),
    "mono_m": Face("mm", "IBMPlexMono-Medium.ttf"),
    "serif_sc": Face("ns", "NotoSerifSC[wght].ttf", 420),
}


class SVG:
    def __init__(self, w, h, title, desc):
        self.w, self.h, self.title, self.desc = w, h, title, desc
        self.defs, self.body = {}, []
        self.halo = None

    def add(self, s):
        self.body.append(s)

    def text(self, x, y, s, face, size, fill, tracking=0.0, anchor="start", opacity=None):
        """Draw `s` with its baseline at y. tracking is in em. Returns advance width."""
        f = FACES[face]
        k = size / f.upem
        glyphs = f.shape(s)
        width = sum(a for _, a, _, _ in glyphs) * k + tracking * size * max(len(glyphs) - 1, 0)
        if anchor == "middle":
            x -= width / 2
        elif anchor == "end":
            x -= width
        op = f' opacity="{opacity}"' if opacity is not None else ""
        parts, cx = [], x
        for gid, adv, xo, yo in glyphs:
            gidk = f"{f.key}{gid}"
            if gidk not in self.defs:
                d = f.outline(gid)
                self.defs[gidk] = d
            if self.defs[gidk]:
                gx, gy = cx + xo * k, y - yo * k
                parts.append(f'<use href="#{gidk}" transform="translate({gx:.2f} {gy:.2f}) scale({k:.5f} {-k:.5f})"/>')
            cx += adv * k + tracking * size
        if self.halo:
            self.add(f'<g fill="{self.halo}" stroke="{self.halo}" stroke-width="{size * 0.35 / k:.0f}" stroke-linejoin="round">' + "".join(parts) + "</g>")
        self.add(f'<g fill="{fill}"{op}>' + "".join(parts) + "</g>")
        return width

    def measure(self, s, face, size, tracking=0.0):
        f = FACES[face]
        g = f.shape(s)
        return sum(a for _, a, _, _ in g) * size / f.upem + tracking * size * max(len(g) - 1, 0)

    def render(self):
        defs = "".join(f'<path id="{k}" d="{d}"/>' for k, d in self.defs.items() if d)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
                f'width="{self.w}" height="{self.h}" role="img" aria-labelledby="t d">'
                f'<title id="t">{self.title}</title><desc id="d">{self.desc}</desc>'
                f"<defs>{defs}</defs>" + "\n".join(self.body) + "</svg>\n")


def rgba(c):
    return f'fill="{c[0]}" fill-opacity="{c[1]}"'


# ---------------------------------------------------------------- hero

# Two layouts. "wide" puts the ring beside the text; "compact" stacks it under the text,
# for narrow screens where the wide one shrinks to an unreadable strip.
LAYOUTS = {
    "wide": dict(w=1280, h=440, ring=(990, 244), legend_y=418),
    "compact": dict(w=640, h=812, ring=(320, 626), legend_y=790),
}
X0 = 2  # the README's own left edge: the buttons under the hero start there too


def left_column(s, t):
    # tag pill
    tag = "LLM MEMORY · RSI · AGENT SWARM · LLM × GRAPH"
    tw = s.measure(tag, "mono_m", 15.5, 0.09)
    s.add(f'<rect x="{X0}" y="34" width="{tw + 92:.1f}" height="44" rx="22" fill="{t["pill_fill"]}" stroke="{t["pill_stroke"]}" stroke-width="1.5"/>')
    s.add(f'<circle cx="{X0 + 26}" cy="56" r="6" fill="{t["blue"]}"/><circle cx="{X0 + 44}" cy="56" r="6" fill="{t["red"]}"/>')
    s.text(X0 + 66, 61.5, tag, "mono_m", 15.5, t["ink"], tracking=0.09)

    # title
    w1 = s.text(X0 + 4, 192, "Appointat", "display", 106, t["ink"], tracking=-0.01)
    s.text(X0 + 4 + w1 + 2, 192, ":", "display", 106, t["muted"])
    x = X0
    size, tr = 74, -0.035
    for seg, col in (("G", t["blue"]), ("enerate ≠ ", t["ink"]), ("V", t["red"]), ("erify", t["ink"])):
        x += s.text(x, 290, seg, "sans_b", size, col, tracking=tr) + tr * size

    # subtitle
    s.text(X0, 355, "LLM 记忆系统、RSI（自进化），", "serif_sc", 31, t["text"])
    s.text(X0, 403, "以及 LLM × Graph 的探索与实现", "serif_sc", 31, t["text"])


def ring(s, t, cx, cy, legend_y):
    R, k = 250, 0.40
    N = 12
    rng = random.Random(SEED)
    rings = []
    for i in range(N):
        f = i / (N - 1)
        r = R * (0.36 + 0.64 * f)
        bumps = []
        def ang():  # keep crests off the left/right extremes, where they collapse into vertical spikes
            a = rng.uniform(0.45, math.pi - 0.45)
            return a + math.pi if rng.random() < 0.6 else a
        n_blue = (f > 0.2 and rng.random() < 0.8) + (f > 0.6 and rng.random() < 0.55)
        for _ in range(n_blue):  # blue crests: generation, taller outward
            bumps.append((ang(), rng.uniform(0.13, 0.22), (26 + 62 * f) * rng.uniform(0.6, 1.0)))
        if 0.1 < f < 0.95 and rng.random() < 0.6:  # red troughs: verification, long shallow ribbons
            depth = 9 + 14 * (1 - abs(f - 0.5) * 2)
            bumps.append((ang(), rng.uniform(0.45, 0.9), -depth * rng.uniform(0.75, 1.0)))
        rings.append((r, bumps))

    def z(bumps, th):
        v = 0.0
        for c, w, a in bumps:
            dth = (th - c + math.pi) % (2 * math.pi) - math.pi
            v += a * math.exp(-(dth / w) ** 2)
        return v

    def P(r, th, zz=0.0):
        return cx + r * math.cos(th), cy + k * r * math.sin(th) - zz

    # disk floor + rim
    Ro = R * 1.06
    s.add(f'<ellipse cx="{cx}" cy="{cy + 9}" rx="{Ro}" ry="{k * Ro}" fill="none" stroke="{t["rim"]}" stroke-width="2.2"/>')
    s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{Ro}" ry="{k * Ro}" fill="none" stroke="{t["tick"]}" stroke-width="1.2"/>')
    ticks = []
    for d in range(0, 360, 6):
        th = math.radians(d)
        a, b = P(Ro, th), P(Ro * (1.035 if d % 30 else 1.06), th)
        ticks.append(f"M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}")
    s.add(f'<path d="{"".join(ticks)}" stroke="{t["tick"]}" stroke-width="1.1" fill="none"/>')

    for r, _ in rings:
        s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{r:.1f}" ry="{k * r:.1f}" fill="none" stroke="{t["ring"]}" stroke-width="1.1"/>')

    # wave runs, painter-sorted back to front
    STEPS = 480
    runs = []
    for r, bumps in rings:
        vals = [(2 * math.pi * j / STEPS, z(bumps, 2 * math.pi * j / STEPS)) for j in range(STEPS)]
        start = next((j for j, (_, v) in enumerate(vals) if abs(v) < 0.4), 0)
        seq = vals[start:] + vals[:start + 1]
        cur, sign = [], 0
        for th, v in seq:
            sg = 1 if v > 0.4 else -1 if v < -0.4 else 0
            if sg != sign and cur:
                if sign:
                    runs.append((r, sign, cur))
                cur = []
            sign = sg
            if sg:
                cur.append((th, v))
        if cur and sign:
            runs.append((r, sign, cur))

    def depth(run):
        r, _, pts = run
        return sum(r * math.sin(th) for th, _ in pts) / len(pts)

    for r, sign, pts in sorted(runs, key=depth):
        if len(pts) < 3:
            continue
        top = [P(r, th, v) for th, v in pts]
        base = [P(r, th) for th, _ in reversed(pts)]
        dtop = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in top)
        dfill = dtop + "L" + "L".join(f"{x:.1f} {y:.1f}" for x, y in base) + "Z"
        fillc = t["blue_fill"] if sign > 0 else t["red_fill"]
        stroke = t["blue"] if sign > 0 else t["red"]
        s.add(f'<path d="{dfill}" {rgba(fillc)}/>')
        s.add(f'<path d="{dtop}" fill="none" stroke="{stroke}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')

    # ring labels (upper-left, like layer labels)
    for idx, lab in ((11, "loop 12"), (7, "8"), (3, "4")):
        r = rings[idx][0]
        x, y = P(r, math.radians(-128))
        face = "mono_m" if idx == 11 else "mono"
        s.halo = t["page"]
        s.text(x + 6, y + 5, lab, face, 15, t["label"], anchor="start")
        s.halo = None

    # centre badge
    s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="88" ry="46" fill="{t["cap_fill"]}" fill-opacity="0.85" stroke="{t["muted"]}" stroke-width="1.2" stroke-dasharray="3 4"/>')
    s.text(cx, cy + 6, "RSI", "sans_b", 34, t["ink"], tracking=0.01, anchor="middle")
    s.text(cx, cy + 27, "1 RING = 1 LOOP", "mono", 12, t["text"], tracking=0.06, anchor="middle")

    # legend: says what the two colours mean, so the figure reads without the text beside it
    items = (("GENERATE", t["blue"]), ("VERIFY", t["red"]))
    size, tr, sw, gap, sep = 15, 0.08, 26, 10, 34
    widths = [s.measure(lab, "mono_m", size, tr) for lab, _ in items]
    x = cx - (sum(widths) + len(items) * (sw + gap) + sep * (len(items) - 1)) / 2
    for (lab, col), w in zip(items, widths):
        s.add(f'<line x1="{x:.1f}" y1="{legend_y - 5}" x2="{x + sw:.1f}" y2="{legend_y - 5}" stroke="{col}" stroke-width="3" stroke-linecap="round"/>')
        s.text(x + sw + gap, legend_y, lab, "mono_m", size, t["text"], tracking=tr)
        x += sw + gap + w + sep


def hero(theme, layout="wide"):
    t, lay = THEMES[theme], LAYOUTS[layout]
    s = SVG(lay["w"], lay["h"], "Appointat: Generate ≠ Verify",
            "LLM memory systems, RSI (recursive self-improvement) and LLM x Graph at Ant Group. "
            "Ring figure: each ring is one RSI loop; blue crests are generation, red troughs are verification.")
    left_column(s, t)
    ring(s, t, *lay["ring"], lay["legend_y"])
    return s.render()


# ---------------------------------------------------------------- buttons

ICON_DOC = "M5 2.5h6.5L15 6v11.5H5z M11.5 2.5V6H15 M7.5 9.5h5 M7.5 12h5 M7.5 14.5h3"
ICON_CODE = "M7 5.5L2.5 10L7 14.5 M13 5.5L17.5 10L13 14.5"
ICON_BOOK = "M10 5.6C8 4.1 5 3.9 2.5 4.6v10.6c2.5-.7 5.5-.5 7.5 1c2-1.5 5-1.7 7.5-1V4.6C15 3.9 12 4.1 10 5.6z M10 5.6v10.6"
ICON_GLOBE = "M10 2.5a7.5 7.5 0 1 0 0 15a7.5 7.5 0 0 0 0-15z M2.5 10h15 M10 2.5c-3 2.4-3 12.6 0 15 M10 2.5c3 2.4 3 12.6 0 15"


def button(theme, icon, label, sub):
    t = THEMES[theme]
    s = SVG(10, 44, f"{label} · {sub}", f"{label} · {sub}")
    lw = s.measure(label, "sans_m", 17)
    subf = "mono" if sub.isascii() else "serif_sc"
    sw = s.measure(sub, subf, 15)
    w = 18 + 20 + 10 + lw + 12 + 1 + 12 + sw + 20
    s.w = round(w)
    s.add(f'<rect x="1" y="1" width="{w - 2:.1f}" height="42" rx="21" fill="{t["pill_fill"]}" stroke="{t["pill_stroke"]}" stroke-width="1.5"/>')
    s.add(f'<g transform="translate(18 12)"><path d="{icon}" fill="none" stroke="{t["ink"]}" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/></g>')
    x = 48
    x += s.text(x, 28, label, "sans_m", 17, t["ink"]) + 12
    s.add(f'<line x1="{x:.1f}" y1="12" x2="{x:.1f}" y2="32" stroke="{t["pill_stroke"]}" stroke-width="1.2"/>')
    s.text(x + 12, 27.5, sub, subf, 15, t["gray"])
    return s.render()


OUT.mkdir(parents=True, exist_ok=True)
for th in THEMES:
    (OUT / f"hero-{th}.svg").write_text(hero(th), encoding="utf-8")
    (OUT / f"hero-compact-{th}.svg").write_text(hero(th, "compact"), encoding="utf-8")
    (OUT / f"btn-site-{th}.svg").write_text(button(th, ICON_GLOBE, "Site", "github.io"), encoding="utf-8")
    (OUT / f"btn-essays-{th}.svg").write_text(button(th, ICON_DOC, "Essays", "公众号"), encoding="utf-8")
    (OUT / f"btn-code-{th}.svg").write_text(button(th, ICON_CODE, "Code", "Camel.AI"), encoding="utf-8")
    (OUT / f"btn-paper-{th}.svg").write_text(button(th, ICON_BOOK, "Paper", "CAMEL"), encoding="utf-8")
print("ok", sorted(p.name for p in OUT.iterdir()))
