#!/usr/bin/env python3
"""
Hero banners for the two November 2026 posts, in the house theme of
tools/make_hero_qra_sra.py (dark navy, faint grid, purple/white title,
amber strap, teal mono moral, purple ridge, SJP/CBL footer, four chips,
three foreground objects with mono tags).

  2026-11-04-ridgeline-goes-public        cranes again (same project), but
                                          the chips and tags read "public".
  2026-11-12-retire-the-tool-keep-the-method
                                          a tall faded dashed stack (the old
                                          app) beside a compact solid one
                                          (the rebuild).

Writes hero.svg and hero.png (1200x630) into each post's images/ folder.
PNG via cairosvg if installed, otherwise headless Edge.
"""

import os
import pathlib
import subprocess
import tempfile
import time

W, H = 1200, 630
BG, GRID = "#10121f", "#191d2c"
PURPLE, WHITE, MUTED, DIM = "#a78bfa", "#ffffff", "#8b93b8", "#6b7390"
AMBER, TEAL, PINK, INDIGO = "#fbbf24", "#2dd4bf", "#f472b6", "#818cf8"
SANS = "Liberation Sans, DejaVu Sans, Arial, sans-serif"
MONO = "Liberation Mono, DejaVu Sans Mono, Consolas, monospace"
POSTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "posts")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"


def crane(cx, ground, height, jib, cjib, colour, opacity=1.0):
    py = ground - height
    apex = py - height * 0.11
    bw, tw = height * 0.020, height * 0.008
    cab_w, cab_h, cw = height * 0.05, height * 0.032, height * 0.028
    tx, hook = cx + jib * 0.60, height * 0.28
    return (
        f'<g opacity="{opacity}">'
        f'<path d="M {cx-bw:.1f} {ground:.1f} L {cx-tw:.1f} {py:.1f} L {cx+tw:.1f} {py:.1f} '
        f'L {cx+bw:.1f} {ground:.1f} Z" fill="{colour}" opacity="0.85"/>'
        f'<rect x="{cx-bw*3.2:.1f}" y="{ground-1.6:.1f}" width="{bw*6.4:.1f}" height="3" rx="1.5" '
        f'fill="{colour}" opacity="0.45"/>'
        f'<rect x="{cx:.1f}" y="{py:.1f}" width="{cab_w:.1f}" height="{cab_h:.1f}" fill="{colour}"/>'
        f'<line x1="{cx:.1f}" y1="{py:.1f}" x2="{cx:.1f}" y2="{apex:.1f}" stroke="{colour}" stroke-width="2"/>'
        f'<line x1="{cx-cjib:.1f}" y1="{py:.1f}" x2="{cx+jib:.1f}" y2="{py:.1f}" stroke="{colour}" stroke-width="2.6"/>'
        f'<line x1="{cx:.1f}" y1="{apex:.1f}" x2="{cx+jib:.1f}" y2="{py:.1f}" stroke="{colour}" stroke-width="1.2" opacity="0.8"/>'
        f'<line x1="{cx:.1f}" y1="{apex:.1f}" x2="{cx-cjib:.1f}" y2="{py:.1f}" stroke="{colour}" stroke-width="1.2" opacity="0.8"/>'
        f'<rect x="{cx-cjib-cw/2:.1f}" y="{py:.1f}" width="{cw:.1f}" height="{cw*1.5:.1f}" fill="{colour}" opacity="0.9"/>'
        f'<line x1="{tx:.1f}" y1="{py:.1f}" x2="{tx:.1f}" y2="{py+hook:.1f}" stroke="{colour}" stroke-width="1.1" opacity="0.85"/>'
        f'<circle cx="{tx:.1f}" cy="{py+hook:.1f}" r="{height*0.016:.1f}" fill="{colour}"/>'
        f'</g>'
    )


def stack(cx, ground, blocks, bw, bh, colour, opacity=1.0, dashed=False):
    """A stack of `blocks` code blocks, each bw x bh, standing on `ground`."""
    dash = ' stroke-dasharray="4 3"' if dashed else ''
    fill = "none" if dashed else colour
    fo = "0" if dashed else "0.22"
    g = [f'<g opacity="{opacity}">']
    for i in range(blocks):
        y = ground - (i + 1) * (bh + 3)
        g.append(f'<rect x="{cx-bw/2:.1f}" y="{y:.1f}" width="{bw}" height="{bh}" rx="2" '
                 f'fill="{fill}" fill-opacity="{fo}" stroke="{colour}" stroke-width="1.3"{dash}/>')
        for j, frac in enumerate((0.55, 0.35)):
            g.append(f'<line x1="{cx-bw/2+7:.1f}" y1="{y+bh*(0.35+0.3*j):.1f}" '
                     f'x2="{cx-bw/2+7+bw*frac:.1f}" y2="{y+bh*(0.35+0.3*j):.1f}" '
                     f'stroke="{colour}" stroke-width="1.2" opacity="0.7"{dash}/>')
    g.append('</g>')
    return "".join(g)


def chip(x, y, w, h, label, sub, colour):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="none" stroke="{colour}" '
        f'stroke-width="1.4" opacity="0.9"/>'
        f'<text x="{x+w/2}" y="{y+24}" font-family="{MONO}" font-size="14.5" font-weight="bold" '
        f'fill="{colour}" text-anchor="middle" letter-spacing="1.4">{label}</text>'
        f'<text x="{x+w/2}" y="{y+40}" font-family="{MONO}" font-size="10.5" fill="{MUTED}" '
        f'text-anchor="middle">{sub}</text>'
    )


def tag(cx, y, text, colour):
    w = len(text) * 6.6 + 20
    return (
        f'<rect x="{cx-w/2:.1f}" y="{y}" width="{w:.1f}" height="19" rx="3.5" fill="{BG}" '
        f'stroke="{colour}" stroke-width="1.1" opacity="0.95"/>'
        f'<text x="{cx:.1f}" y="{y+13.5}" font-family="{MONO}" font-size="10.5" fill="{colour}" '
        f'text-anchor="middle">{text}</text>'
    )


def frame(t1, t2, strap, body1, body2, moral, chips, scene):
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         '<defs><linearGradient id="rule" x1="0" y1="0" x2="1" y2="0">'
         f'<stop offset="0%" stop-color="{PURPLE}"/><stop offset="55%" stop-color="#c084fc"/>'
         f'<stop offset="100%" stop-color="{PINK}"/></linearGradient>'
         '<linearGradient id="glow" x1="0" y1="0" x2="0" y2="1">'
         '<stop offset="0%" stop-color="#1b1533" stop-opacity="0"/>'
         '<stop offset="100%" stop-color="#241a3d" stop-opacity="0.85"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    p += [f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{GRID}" stroke-width="1"/>' for x in range(0, W + 1, 60)]
    p += [f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{GRID}" stroke-width="1"/>' for y in range(0, H + 1, 60)]
    p += [f'<rect x="0" y="380" width="{W}" height="250" fill="url(#glow)"/>',
          '<path d="M 0 588 L 210 578 L 400 586 L 560 566 L 700 556 L 800 543 L 900 553 L 985 541 '
          'L 1080 546 L 1200 533 L 1200 630 L 0 630 Z" fill="#2e2149" opacity="0.85"/>',
          '<path d="M 0 610 L 260 600 L 520 608 L 700 592 L 880 601 L 1040 588 L 1200 596 '
          'L 1200 630 L 0 630 Z" fill="#1b1530" opacity="0.95"/>',
          f'<path d="M 34 52 L 34 22 L 64 22" fill="none" stroke="{PURPLE}" stroke-width="1.6" opacity="0.75"/>',
          '<line x1="80" y1="101" x2="1120" y2="101" stroke="url(#rule)" stroke-width="1.8"/>',
          f'<circle cx="243" cy="74" r="3.4" fill="{TEAL}"/>',
          f'<circle cx="544" cy="91" r="3.4" fill="{PINK}"/>',
          f'<circle cx="1082" cy="76" r="3.0" fill="{MUTED}" opacity="0.8"/>',
          f'<circle cx="578" cy="482" r="3.2" fill="{AMBER}"/>']
    X = 88
    p += [f'<text x="{X}" y="165" font-family="{SANS}" font-size="15" font-weight="bold" fill="{MUTED}" letter-spacing="5.2">VIBE ANALYTICS</text>',
          f'<text x="{X}" y="255" font-family="{SANS}" font-size="60" font-weight="bold" fill="{PURPLE}">{t1}</text>',
          f'<text x="{X}" y="328" font-family="{SANS}" font-size="60" font-weight="bold" fill="{WHITE}">{t2}</text>',
          f'<text x="{X}" y="390" font-family="{SANS}" font-size="22" font-weight="bold" fill="{AMBER}">{strap}</text>',
          f'<text x="{X}" y="432" font-family="{SANS}" font-size="17" fill="#c4cad8">{body1}</text>',
          f'<text x="{X}" y="457" font-family="{SANS}" font-size="17" fill="#c4cad8">{body2}</text>',
          f'<text x="{X}" y="507" font-family="{MONO}" font-size="15" fill="{TEAL}">{moral}</text>',
          f'<text x="{X}" y="599" font-family="{SANS}" font-size="14" font-weight="bold" fill="{AMBER}">SJP Consulting</text>',
          f'<text x="{X+123}" y="599" font-family="{SANS}" font-size="14" fill="{DIM}">&#183;  CBL Analytics</text>']
    cw, ch, gap, cx0, cy0 = 88, 50, 12, 700, 240
    for i, (lab, sub, col) in enumerate(chips):
        p.append(chip(cx0 + i * (cw + gap), cy0, cw, ch, lab, sub, col))
    p.append(f'<line x1="{cx0}" y1="{cy0+ch+14}" x2="{cx0+4*cw+3*gap}" y2="{cy0+ch+14}" stroke="{MUTED}" stroke-width="1" opacity="0.35"/>')
    for i in range(4):
        x = cx0 + i * (cw + gap) + cw / 2
        p.append(f'<line x1="{x}" y1="{cy0+ch}" x2="{x}" y2="{cy0+ch+14}" stroke="{MUTED}" stroke-width="1" opacity="0.35"/>')
    p += scene
    p.append('</svg>')
    return "".join(p)


def ridgeline():
    return frame(
        "Ridgeline", "Now Public",
        "Cost and schedule risk, source available",
        "The engine that prices a project's risk register, open",
        "to read on GitHub, with a live dashboard to try.",
        "moral: show(every_number) == trust(contingency)",
        [("ENGINE", "python", TEAL), ("GITHUB", "public", INDIGO),
         ("LICENCE", "BSL 1.1", PINK), ("DEMO", "live", AMBER)],
        [crane(1088, 545, 74, 40, 16, AMBER, opacity=0.55),
         crane(958, 550, 100, 54, 20, INDIGO, opacity=0.85),
         crane(800, 544, 132, 70, 26, TEAL, opacity=1.0),
         tag(800, 566, "repo: public", TEAL),
         tag(963, 566, "licence: BSL", INDIGO),
         tag(1113, 566, "demo: live", AMBER)])


def retire():
    arrow = (f'<g opacity="0.8"><line x1="868" y1="470" x2="930" y2="470" stroke="{MUTED}" '
             f'stroke-width="1.4" stroke-dasharray="5 4"/>'
             f'<path d="M 930 464 L 941 470 L 930 476 Z" fill="{MUTED}"/></g>')
    return frame(
        "Retire the Tool,", "Keep the Method",
        "SEC research, rebuilt in a day with Claude",
        "A 95,000-line app gives way to a small core and a skill.",
        "Same tie-outs, same Monte Carlo, newer tools.",
        "moral: rebuild(method, tools_now) &gt; archive(tool)",
        [("SCAN", "what moved", TEAL), ("ASSESS", "keep/drop", INDIGO),
         ("PROVE", "baseline", PINK), ("SWITCH", "one gate", AMBER)],
        [stack(800, 544, 7, 92, 17, INDIGO, opacity=0.6, dashed=True),
         arrow,
         stack(1010, 548, 2, 92, 17, TEAL, opacity=1.0),
         stack(1010, 548 - 2 * 20, 1, 92, 17, PINK, opacity=1.0),
         tag(800, 566, "app: retired", INDIGO),
         tag(1010, 566, "method: kept", TEAL)])


def render(svg, folder):
    os.makedirs(folder, exist_ok=True)
    svg_path, png_path = os.path.join(folder, "hero.svg"), os.path.join(folder, "hero.png")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg)
    try:
        import cairosvg
        cairosvg.svg2png(bytestring=svg.encode(), write_to=png_path, output_width=W, output_height=H)
        return png_path
    except (ImportError, OSError):  # OSError: cairosvg installed but no libcairo DLL
        pass
    html = ('<!doctype html><html><head><style>html,body{margin:0;padding:0;overflow:hidden;'
            f'background:{BG}}}</style></head><body>{svg}</body></html>')
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as td:
        page = os.path.join(td, "hero.html")
        with open(page, "w", encoding="utf-8") as f:
            f.write(html)
        subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        f"--user-data-dir={os.path.join(td, 'prof')}",
                        f"--window-size={W},{H}", f"--screenshot={png_path}",
                        pathlib.Path(page).as_uri()],
                       check=True, capture_output=True, timeout=60)
        for _ in range(40):  # msedge.exe can return before its headless child writes the file
            if os.path.exists(png_path) and os.path.getsize(png_path) > 0:
                break
            time.sleep(0.5)
        else:
            raise RuntimeError(f"Edge did not write {png_path}")
    return png_path


if __name__ == "__main__":
    for svg, post in ((ridgeline(), "2026-11-04-ridgeline-goes-public"),
                      (retire(), "2026-11-12-retire-the-tool-keep-the-method")):
        print("wrote", render(svg, os.path.join(POSTS, post, "images")))
