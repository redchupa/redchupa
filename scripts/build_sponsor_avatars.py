#!/usr/bin/env python3
"""Generate the holographic hex sponsor avatars in assets/sponsors/.

Sponsors with a GitHub account get their avatar embedded (base64) inside the
animated frame, because SVGs shown through <img> cannot load remote images.
Re-run this script to refresh avatars after a sponsor changes their picture.
"""
import base64
import pathlib
import urllib.request

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "sponsors"
HEX = "100,22 168,61 168,139 100,178 32,139 32,61"

# (file slug, github login or None, initials, tag, primary color, secondary color)
SPONSORS = [
    ("hyp5587", "hyp5587", "HY", "@hyp5587", "#00f0ff", "#00a2ff"),
    ("derekk", "DerekK", "DK", "@DerekK", "#7cffcb", "#00f0ff"),
    ("boss", "PATHBOSS", "BS", "@PATHBOSS", "#00a2ff", "#7cffcb"),
    ("jae-hwan", None, "JH", "ID·0x4A48", "#00f0ff", "#00a2ff"),
    ("na-ru", None, "NR", "ID·0x4E52", "#7cffcb", "#00f0ff"),
]


def fetch_avatar(login: str) -> str:
    with urllib.request.urlopen(f"https://avatars.githubusercontent.com/{login}?s=280") as r:
        mime = r.headers.get_content_type() or "image/png"
        return f"data:{mime};base64," + base64.b64encode(r.read()).decode()


def render(login, initials, tag, c1, c2):
    if login:
        core = f'''<image href="{fetch_avatar(login)}" x="30" y="20" width="140" height="160" preserveAspectRatio="xMidYMid slice"/>
    <rect x="30" y="20" width="140" height="160" fill="url(#tint)"/>
    <rect x="30" y="131" width="140" height="22" fill="#02040a" opacity=".72"/>'''
    else:
        core = f'''<rect x="30" y="20" width="140" height="160" fill="url(#core)"/>
    <text x="100" y="118" text-anchor="middle" class="i" fill="url(#h)" filter="url(#gl)">{initials}</text>'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="200" height="200" role="img" aria-label="{tag}">
  <defs>
    <linearGradient id="h" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{c1}"/><stop offset=".5" stop-color="#e6fdff"/><stop offset="1" stop-color="{c2}"/>
      <animateTransform attributeName="gradientTransform" type="rotate" values="0 .5 .5;360 .5 .5" dur="6s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="tint" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{c1}" stop-opacity=".28"/><stop offset=".6" stop-color="#02040a" stop-opacity=".05"/><stop offset="1" stop-color="{c2}" stop-opacity=".35"/>
    </linearGradient>
    <radialGradient id="core" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#0b2a3a"/><stop offset="1" stop-color="#02060c"/></radialGradient>
    <filter id="gl" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <clipPath id="hex"><polygon points="{HEX}"/></clipPath>
    <style>
      .i{{font:800 54px 'Segoe UI','Helvetica Neue',Arial,sans-serif;letter-spacing:2px}}
      .c{{font:700 9px ui-monospace,Consolas,monospace;letter-spacing:1.5px;fill:{c1}}}
      .r1{{transform-origin:100px 100px;animation:sp 10s linear infinite}}
      .r2{{transform-origin:100px 100px;animation:sp 6s linear infinite reverse}}
      @keyframes sp{{to{{transform:rotate(360deg)}}}}
    </style>
  </defs>
  <rect width="200" height="200" fill="#02040a"/>
  <circle class="r1" cx="100" cy="100" r="94" fill="none" stroke="{c1}" stroke-width="2" stroke-dasharray="40 14 6 14" opacity=".85"/>
  <circle class="r2" cx="100" cy="100" r="86" fill="none" stroke="{c2}" stroke-width="1.5" stroke-dasharray="2 6" opacity=".7"/>
  <g clip-path="url(#hex)">
    {core}
    <g stroke="{c1}" stroke-opacity=".12"><path d="M30 60H170M30 80H170M30 100H170M30 120H170M30 140H170M60 20V180M80 20V180M100 20V180M120 20V180M140 20V180"/></g>
    <rect x="30" y="20" width="140" height="10" fill="{c1}" opacity=".25"><animate attributeName="y" values="20;175;20" dur="3.2s" repeatCount="indefinite"/></rect>
    <text x="100" y="146" text-anchor="middle" class="c">{tag}</text>
  </g>
  <polygon points="{HEX}" fill="none" stroke="url(#h)" stroke-width="3" filter="url(#gl)"/>
  <g fill="{c1}"><circle cx="100" cy="22" r="3"/><circle cx="168" cy="61" r="3"/><circle cx="168" cy="139" r="3"/><circle cx="100" cy="178" r="3"/><circle cx="32" cy="139" r="3"/><circle cx="32" cy="61" r="3"/></g>
</svg>
'''


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for slug, login, initials, tag, c1, c2 in SPONSORS:
        (OUT / f"avatar-{slug}.svg").write_text(render(login, initials, tag, c1, c2), encoding="utf-8")
        print("wrote", f"avatar-{slug}.svg")
