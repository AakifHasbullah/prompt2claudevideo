#!/usr/bin/env python3
"""
Jana ilustrasi vektor ringkas untuk 6 adegan episod 091 (assets/art/s1.svg hingga s6.svg).
Watak konsisten: kuda coklat, penjaga kuning + topi hitam, tuan hijau + janggut.
Ganti dengan ilustrasi sendiri bila sedia: letak fail dengan nama yang sama.

Guna: python3 make_art.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent / "assets" / "art"
W, H = 880, 620
SKIN = "#C68642"
INK = "#1F2A44"
HORSE = "#8B5A2B"
HORSE_D = "#5C3A1B"
GROOM_SHIRT = "#FFD23F"
OWNER_SHIRT = "#18A999"
PANTS = "#2B3A55"


def horse(x, y, flip=False, head_down=False, happy=False):
    """Kuda menghadap kanan, pangkal kaki di (x, y)."""
    sx = -1 if flip else 1
    head_tf = "rotate(38 120 -10)" if head_down else ""
    eye = (f'<circle cx="150" cy="-112" r="6" fill="{INK}"/>' if not happy else
           f'<path d="M142,-112 Q150,-120 158,-112" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    return f'''
<g transform="translate({x},{y}) scale({sx},1)">
  <path d="M-120,-10 Q-170,20 -150,80" stroke="{HORSE_D}" stroke-width="16" fill="none" stroke-linecap="round"/>
  <rect x="-88" y="30" width="22" height="120" rx="8" fill="{HORSE_D}"/>
  <rect x="-40" y="30" width="22" height="120" rx="8" fill="{HORSE_D}"/>
  <rect x="34" y="30" width="22" height="120" rx="8" fill="{HORSE_D}"/>
  <rect x="82" y="30" width="22" height="120" rx="8" fill="{HORSE_D}"/>
  <ellipse cx="0" cy="0" rx="120" ry="58" fill="{HORSE}"/>
  <g transform="{head_tf}">
    <path d="M70,-10 L118,-118 L150,-112 L122,24 Z" fill="{HORSE}"/>
    <path d="M118,-118 L132,-136 L150,-112 Z" fill="{HORSE_D}"/>
    <path d="M108,-118 Q120,-150 136,-124" stroke="{HORSE_D}" stroke-width="14" fill="none" stroke-linecap="round"/>
    <ellipse cx="160" cy="-100" rx="52" ry="30" fill="{HORSE}" transform="rotate(-18 160 -100)"/>
    <ellipse cx="202" cy="-92" rx="20" ry="15" fill="{HORSE_D}"/>
    {eye}
    <path d="M118,-96 L170,-88" stroke="#2F7FD8" stroke-width="7" stroke-linecap="round"/>
  </g>
</g>'''


def person(x, y, shirt, cap=False, beard=False, smile=True, arm=None, sit=False):
    """Orang berdiri (atau duduk), kaki di (x, y)."""
    hy = y - 178
    body_top = y - 136
    parts = []
    if sit:
        parts.append(f'<rect x="{x-40}" y="{y-40}" width="80" height="40" rx="8" fill="{PANTS}"/>')
        parts.append(f'<rect x="{x-38}" y="{y-150}" width="76" height="110" rx="22" fill="{shirt}"/>')
    else:
        parts.append(f'<rect x="{x-30}" y="{y-44}" width="24" height="44" rx="6" fill="{PANTS}"/>')
        parts.append(f'<rect x="{x+6}" y="{y-44}" width="24" height="44" rx="6" fill="{PANTS}"/>')
        parts.append(f'<rect x="{x-38}" y="{body_top}" width="76" height="100" rx="22" fill="{shirt}"/>')
    parts.append(f'<circle cx="{x}" cy="{hy}" r="34" fill="{SKIN}"/>')
    if cap:
        parts.append(f'<rect x="{x-38}" y="{hy-40}" width="76" height="20" rx="8" fill="{INK}"/>')
        parts.append(f'<rect x="{x-28}" y="{hy-60}" width="56" height="28" rx="10" fill="{INK}"/>')
    parts.append(f'<circle cx="{x-12}" cy="{hy-4}" r="4.5" fill="{INK}"/>')
    parts.append(f'<circle cx="{x+12}" cy="{hy-4}" r="4.5" fill="{INK}"/>')
    if beard:
        parts.append(f'<path d="M{x-16},{hy+12} Q{x},{hy+40} {x+16},{hy+12} Q{x},{hy+22} {x-16},{hy+12} Z" fill="#3A2A1A"/>')
    if smile:
        parts.append(f'<path d="M{x-14},{hy+12} Q{x},{hy+26} {x+14},{hy+12}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    else:
        parts.append(f'<path d="M{x-12},{hy+20} Q{x},{hy+10} {x+12},{hy+20}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    if arm:
        parts.append(arm)
    return "\n".join(parts)


def bubble(x, y, text, w=150):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="64" rx="30" fill="#fff" stroke="{INK}" stroke-width="3"/>'
            f'<text x="{x+w/2}" y="{y+42}" text-anchor="middle" font-family="Inter,Arial,sans-serif" '
            f'font-weight="800" font-size="34" fill="{INK}">{text}</text>')


def sparkle(x, y, r=14, c="#FFD23F"):
    return (f'<path d="M{x},{y-r} L{x+r*0.3},{y-r*0.3} L{x+r},{y} L{x+r*0.3},{y+r*0.3} '
            f'L{x},{y+r} L{x-r*0.3},{y+r*0.3} L{x-r},{y} L{x-r*0.3},{y-r*0.3} Z" fill="{c}"/>')


def svg(body, bg_top, bg_bot, sky=True):
    sky_el = ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{bg_top}"/><stop offset="1" stop-color="{bg_bot}"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="url(#g)"/>
{body}
</svg>
'''


def barn(dirty=True):
    wall = "#B98B5E" if dirty else "#E9B98A"
    floor = "#8C6A45" if dirty else "#F3E3C3"
    roof = "#7A3E2A"
    return f'''
<rect x="0" y="0" width="{W}" height="420" fill="{wall}"/>
<polygon points="0,60 440,-10 880,60 880,110 0,110" fill="{roof}"/>
<rect x="0" y="420" width="{W}" height="200" fill="{floor}"/>
<rect x="300" y="170" width="280" height="250" fill="#5C3A1B" opacity=".35"/>
<rect x="40" y="170" width="20" height="250" fill="#5C3A1B" opacity=".4"/>
<rect x="820" y="170" width="20" height="250" fill="#5C3A1B" opacity=".4"/>'''


def trough(x, y, full=False):
    hay = "#F2C94C" if full else "#C9B27A"
    out = f'<path d="M{x-70},{y} L{x+70},{y} L{x+56},{y+60} L{x-56},{y+60} Z" fill="#7A5230"/>'
    out += f'<ellipse cx="{x}" cy="{y}" rx="70" ry="14" fill="#5C3A1B"/>'
    if full:
        out += f'<ellipse cx="{x}" cy="{y-4}" rx="56" ry="10" fill="{hay}"/>'
        for i in range(-3, 4):
            out += sparkle(x + i * 16, y - 12, r=6, c="#FFE58A")
    return out


def s1():
    body = f'''
<rect x="0" y="330" width="{W}" height="290" fill="#9BD77A"/>
<circle cx="740" cy="130" r="70" fill="#FFD23F"/>
{horse(380, 430)}
{person(720, 470, OWNER_SHIRT, beard=True)}
<path d="M90,520 L210,520" stroke="#7A5230" stroke-width="12" stroke-linecap="round"/>
<rect x="120" y="470" width="110" height="60" rx="8" fill="#C9A06A"/>
'''
    return svg(body, "#BFE6F5", "#E8F7FF")


def s2():
    body = barn(dirty=True) + f'''
<rect x="90" y="330" width="210" height="60" rx="10" fill="#7A5230"/>
{person(300, 300, GROOM_SHIRT, cap=True, sit=True)}
{horse(600, 430, flip=True)}
{trough(600, 380, full=False)}
{bubble(40, 150, "Nanti dululah...", w=300)}
<path d="M160,470 q20,-40 60,-10 t60,-6" stroke="#B8A06A" stroke-width="8" fill="none" stroke-linecap="round"/>
<path d="M640,510 q30,-20 60,6" stroke="#B8A06A" stroke-width="8" fill="none" stroke-linecap="round"/>
'''
    return svg(body, "#FFE7C2", "#F3D7A8")


def s3():
    body = barn(dirty=True) + f'''
{horse(440, 430, head_down=False)}
{trough(700, 400, full=False)}
<path d="M120,540 q30,-40 70,-10 t70,0" stroke="#5C3A1B" stroke-width="10" fill="none" stroke-linecap="round"/>
<path d="M550,560 q20,-30 50,-6" stroke="#5C3A1B" stroke-width="10" fill="none" stroke-linecap="round"/>
<text x="440" y="120" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-weight="800" font-size="36" fill="{INK}">Makanan mana?</text>
'''
    return svg(body, "#E9C9A0", "#D6AE7E")


def s4():
    body = barn(dirty=True) + f'''
{person(250, 470, GROOM_SHIRT, cap=True, smile=False)}
{person(620, 470, OWNER_SHIRT, beard=True, smile=False)}
{bubble(430, 120, "Kenapa?", w=220)}
'''
    return svg(body, "#FFD0B8", "#F2B9A0")


def s5():
    body = f'''
<rect x="0" y="0" width="{W}" height="420" fill="#FFE9B8"/>
<circle cx="760" cy="150" r="110" fill="#FFB347" opacity=".55"/>
<circle cx="760" cy="150" r="70" fill="#FF9A3D"/>
<rect x="0" y="420" width="{W}" height="200" fill="#F3E3C3"/>
<rect x="0" y="0" width="{W}" height="420" fill="#E9D3A8" opacity=".25"/>
{horse(330, 430)}
{trough(110, 410, full=True)}
{person(680, 470, GROOM_SHIRT, cap=True,
        arm='<path d="M690,380 L790,500" stroke="#7A5230" stroke-width="12" stroke-linecap="round"/>'
            '<rect x="770" y="496" width="80" height="18" rx="6" fill="#B07A3A"/>')}
{sparkle(160, 260)}{sparkle(260, 340, r=10)}{sparkle(620, 250, r=12)}{sparkle(70, 370, r=9)}
'''
    return svg(body, "#FFF1C9", "#FFE0A8")


def s6():
    body = f'''
<rect x="0" y="0" width="{W}" height="420" fill="#FFF0A8"/>
<rect x="0" y="420" width="{W}" height="200" fill="#F3E3C3"/>
<circle cx="740" cy="130" r="64" fill="#FFD23F"/>
{horse(400, 430, happy=True)}
{person(170, 470, GROOM_SHIRT, cap=True)}
{person(720, 470, OWNER_SHIRT, beard=True)}
{sparkle(300, 220, r=16)}{sparkle(520, 180, r=12)}{sparkle(820, 300, r=14)}{sparkle(120, 330, r=10)}
'''
    return svg(body, "#FFF6C8", "#FFEBA0")


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in SCENES.items():
        (OUT / f"{name}.svg").write_text(fn(), encoding="utf-8")
        print("tulis", OUT / f"{name}.svg")


if __name__ == "__main__":
    main()
