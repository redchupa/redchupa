#!/usr/bin/env python3
"""Build the neon donation QR cards (assets/sponsors/qr-*.svg).

The QR codes come from assets/sponsors/{toss,paypal}-donation.jpg (same images
used in the other project READMEs). They are cropped to the code and embedded
as base64 on a white panel so phones can still scan them.
"""
import base64
import io
import pathlib

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "sponsors"

CARDS = [
    # slug, source, crop box (left, top, right, bottom), title, subtitle, color
    ("toss", "toss-donation.jpg", (186, 214, 718, 746), "TOSS", "KRW · 토스 앱으로 스캔", "#00f0ff"),
    ("paypal", "paypal-donation.jpg", (22, 34, 230, 242), "PAYPAL", "GLOBAL · SCAN TO DONATE", "#7cffcb"),
]


def qr_data(src, box):
    img = Image.open(ROOT / src).convert("RGB").crop(box).resize((420, 420), Image.NEAREST)
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def card(title, sub, c, data):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 380" width="300" height="380" role="img" aria-label="{title} donation QR">
  <defs>
    <linearGradient id="edge" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{c}"/><stop offset=".5" stop-color="#e6fdff" stop-opacity=".6"/><stop offset="1" stop-color="{c}"/>
      <animateTransform attributeName="gradientTransform" type="rotate" values="0 .5 .5;360 .5 .5" dur="6s" repeatCount="indefinite"/>
    </linearGradient>
    <filter id="gl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="{c}" opacity=".06"/></pattern>
    <style>
      .t{{font:800 26px 'Segoe UI','Helvetica Neue',Arial,sans-serif;letter-spacing:8px;fill:{c}}}
      .s{{font:600 11px ui-monospace,Consolas,'Malgun Gothic','Apple SD Gothic Neo',monospace;letter-spacing:2px;fill:#9fb7c4}}
      .m{{font:600 9px ui-monospace,Consolas,monospace;letter-spacing:2px;fill:{c};opacity:.6}}
      .b{{animation:bl 1.2s steps(1) infinite}}@keyframes bl{{50%{{opacity:0}}}}
    </style>
  </defs>
  <rect x="2" y="2" width="296" height="376" rx="16" fill="#02040a"/>
  <rect x="2" y="2" width="296" height="376" rx="16" fill="url(#scan)"/>
  <rect x="2" y="2" width="296" height="376" rx="16" fill="none" stroke="url(#edge)" stroke-width="2.5" filter="url(#gl)"/>
  <text x="22" y="30" class="m">PAY://{title}</text>
  <text x="278" y="30" class="m" text-anchor="end">LINK <tspan class="b">●</tspan></text>
  <!-- white panel keeps the QR scannable -->
  <rect x="40" y="44" width="220" height="220" rx="10" fill="#ffffff"/>
  <image href="{data}" x="50" y="54" width="200" height="200" style="image-rendering:pixelated"/>
  <g fill="none" stroke="{c}" stroke-width="3" filter="url(#gl)">
    <path d="M32 64V36H60M240 36H268V64M32 244V272H60M240 272H268V244"/>
  </g>
  <rect x="40" y="44" width="220" height="2" fill="{c}" opacity=".55"><animate attributeName="y" values="44;262;44" dur="3.6s" repeatCount="indefinite"/></rect>
  <text x="150" y="314" text-anchor="middle" class="t" filter="url(#gl)">{title}</text>
  <text x="150" y="342" text-anchor="middle" class="s">{sub}</text>
</svg>
'''


if __name__ == "__main__":
    for slug, src, box, title, sub, c in CARDS:
        (ROOT / f"qr-{slug}.svg").write_text(card(title, sub, c, qr_data(src, box)), encoding="utf-8")
        print("wrote", f"qr-{slug}.svg")
