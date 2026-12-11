"""Generate Synthwave Dark & Light header banners + side avatar for pedrombz profile.

Inspired by Houria-hs's iconic retrowave banner, tailored to Pedro Davi Monteiro's
Data Science, Data Engineering & Applied AI brand in Electric Cyan & Cyber Indigo.

Usage:
  uv run --with pillow python scripts/generate_banners.py
"""

from __future__ import annotations

import base64
import math
import random
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

ROOT_DIR = Path(__file__).resolve().parent.parent
ART_DIR = ROOT_DIR / "art"
AVATAR_SRC = Path(__file__).resolve().parent / "avatar.jpg"


def find_edge() -> str:
    candidates = [
        Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    ]
    for c in candidates:
        if c.exists():
            return str(c)
    raise FileNotFoundError("Microsoft Edge not found")


def avatar_data_uri() -> str:
    data = AVATAR_SRC.read_bytes()
    b64 = base64.b64encode(data).decode("ascii")
    return f"data:image/jpeg;base64,{b64}"


def build_grid_svg(width: int, height: int, horizon_y: int, line_color: str, opacity: float) -> str:
    lines: list[str] = []
    cx = width * 0.50

    # Horizontal perspective lines (exponentially denser near horizon)
    num_h = 14
    for i in range(num_h):
        t = (i / (num_h - 1)) ** 2.15
        y = horizon_y + t * (height - horizon_y)
        op = opacity * (0.35 + 0.65 * t)
        lines.append(
            f'<line x1="0" y1="{y:.1f}" x2="{width}" y2="{y:.1f}" '
            f'stroke="{line_color}" stroke-width="1.35" opacity="{op:.2f}"/>'
        )

    # Vertical perspective rays fanning out from vanishing point on horizon
    num_v = 34
    spread = width * 2.1
    for i in range(-num_v // 2, num_v // 2 + 1):
        frac = i / (num_v // 2)
        bx = cx + frac * spread
        tx = cx + frac * (width * 0.30)
        lines.append(
            f'<line x1="{tx:.1f}" y1="{horizon_y}" x2="{bx:.1f}" y2="{height}" '
            f'stroke="{line_color}" stroke-width="1.3" opacity="{opacity * 0.85:.2f}"/>'
        )

    return "\n    ".join(lines)


def build_stars_svg(width: int, horizon_y: int) -> str:
    rng = random.Random(42)
    stars: list[str] = []
    for _ in range(95):
        x = rng.uniform(12, width - 12)
        y = rng.uniform(10, horizon_y - 12)
        r = rng.choice([0.8, 1.0, 1.2, 1.5, 1.8])
        op = rng.uniform(0.30, 0.95)
        col = rng.choice(["#FFFFFF", "#E0F2FE", "#C4B5FD", "#7DD3FC"])
        stars.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" opacity="{op:.2f}"/>')
    return "\n    ".join(stars)


def build_banner_svg(mode: str, avatar_uri: str) -> str:
    w, h = 1600, 380
    horizon_y = 228
    sun_cx, sun_cy, sun_r = 1310, 212, 126

    if mode == "dark":
        sky_stops = (
            '<stop offset="0%" stop-color="#060818"/>'
            '<stop offset="52%" stop-color="#11163A"/>'
            '<stop offset="100%" stop-color="#22144C"/>'
        )
        ground_stops = (
            '<stop offset="0%" stop-color="#140D33"/>'
            '<stop offset="35%" stop-color="#0B0F28"/>'
            '<stop offset="100%" stop-color="#060916"/>'
        )
        sun_stops = (
            '<stop offset="0%" stop-color="#67E8F9"/>'
            '<stop offset="48%" stop-color="#38BDF8"/>'
            '<stop offset="100%" stop-color="#818CF8"/>'
        )
        sun_cut_color = "#1A1344"
        horizon_color = "#22D3EE"
        grid_color = "#38BDF8"
        grid_opacity = 0.62
        title_fill = "url(#titleChrome)"
        title_glow = "url(#neonGlow)"
        subtitle_color = "#BAE6FD"
        footer_text_color = "#CBD5E1"
        bezel_grad_1, bezel_grad_2 = "#22D3EE", "#818CF8"
        frame_bg = "#0A1024"
        stars = build_stars_svg(w, horizon_y)
        horizon_glow_op = "0.55"
    else:
        sky_stops = (
            '<stop offset="0%" stop-color="#EEF2FF"/>'
            '<stop offset="55%" stop-color="#E0F2FE"/>'
            '<stop offset="100%" stop-color="#DDD6FE"/>'
        )
        ground_stops = (
            '<stop offset="0%" stop-color="#E0E7FF"/>'
            '<stop offset="45%" stop-color="#EFF6FF"/>'
            '<stop offset="100%" stop-color="#F8FAFC"/>'
        )
        sun_stops = (
            '<stop offset="0%" stop-color="#38BDF8"/>'
            '<stop offset="55%" stop-color="#6366F1"/>'
            '<stop offset="100%" stop-color="#A855F7"/>'
        )
        sun_cut_color = "#E0E7FF"
        horizon_color = "#0284C7"
        grid_color = "#6366F1"
        grid_opacity = 0.42
        title_fill = "#0F172A"
        title_glow = "url(#softShadow)"
        subtitle_color = "#1E3A5F"
        footer_text_color = "#334155"
        bezel_grad_1, bezel_grad_2 = "#0284C7", "#7C3AED"
        frame_bg = "#FFFFFF"
        stars = ""
        horizon_glow_op = "0.28"

    # Horizontal retro synthwave stripes cutting lower half of the sun
    stripe_ys = [196, 214, 232, 249, 265, 280]
    stripe_hs = [5, 7, 9, 11, 13, 15]
    sun_stripes = "\n      ".join(
        f'<rect x="{sun_cx - sun_r - 10}" y="{sy}" width="{sun_r * 2 + 20}" height="{sh}" fill="{sun_cut_color}"/>'
        for sy, sh in zip(stripe_ys, stripe_hs)
    )

    grid_svg = build_grid_svg(w, h, horizon_y, grid_color, grid_opacity)

    # Avatar square centered over the synthwave sun
    av_size = 178
    av_x = sun_cx - av_size // 2
    av_y = 92

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">{sky_stops}</linearGradient>
    <linearGradient id="ground" x1="0" y1="0" x2="0" y2="1">{ground_stops}</linearGradient>
    <linearGradient id="sunGrad" x1="0" y1="0" x2="0" y2="1">{sun_stops}</linearGradient>
    <linearGradient id="titleChrome" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="46%" stop-color="#BAE6FD"/>
      <stop offset="54%" stop-color="#38BDF8"/>
      <stop offset="100%" stop-color="#818CF8"/>
    </linearGradient>
    <linearGradient id="bezelGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{bezel_grad_1}"/>
      <stop offset="100%" stop-color="{bezel_grad_2}"/>
    </linearGradient>
    <radialGradient id="sunHalo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{horizon_color}" stop-opacity="0.48"/>
      <stop offset="100%" stop-color="{horizon_color}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="horizonGlow" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{horizon_color}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{horizon_color}" stop-opacity="{horizon_glow_op}"/>
      <stop offset="100%" stop-color="{horizon_color}" stop-opacity="0"/>
    </linearGradient>
    <filter id="neonGlow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="5" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="softShadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="2" stdDeviation="4" flood-color="#6366F1" flood-opacity="0.18"/>
    </filter>
    <filter id="frameGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="10" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="skyClip"><rect x="0" y="0" width="{w}" height="{horizon_y}"/></clipPath>
    <clipPath id="groundClip"><rect x="0" y="{horizon_y}" width="{w}" height="{h - horizon_y}"/></clipPath>
    <clipPath id="sunClip"><circle cx="{sun_cx}" cy="{sun_cy}" r="{sun_r}"/></clipPath>
    <clipPath id="avatarClip"><rect x="{av_x + 8}" y="{av_y + 8}" width="{av_size - 16}" height="{av_size - 16}" rx="18"/></clipPath>
  </defs>

  <!-- Sky -->
  <rect x="0" y="0" width="{w}" height="{horizon_y}" fill="url(#sky)"/>
  <g clip-path="url(#skyClip)">
    {stars}
    <!-- Sun Halo -->
    <circle cx="{sun_cx}" cy="{sun_cy}" r="{sun_r + 70}" fill="url(#sunHalo)"/>
    <!-- Striped Synthwave Sun -->
    <g clip-path="url(#sunClip)">
      <circle cx="{sun_cx}" cy="{sun_cy}" r="{sun_r}" fill="url(#sunGrad)"/>
      {sun_stripes}
    </g>
  </g>

  <!-- Ground + 3D Perspective Grid -->
  <rect x="0" y="{horizon_y}" width="{w}" height="{h - horizon_y}" fill="url(#ground)"/>
  <g clip-path="url(#groundClip)">
    {grid_svg}
  </g>

  <!-- Glowing Horizon Line -->
  <rect x="0" y="{horizon_y - 16}" width="{w}" height="32" fill="url(#horizonGlow)"/>
  <line x1="0" y1="{horizon_y}" x2="{w}" y2="{horizon_y}" stroke="{horizon_color}" stroke-width="2.5"/>

  <!-- Left Typography -->
  <text x="92" y="158" font-family="'Segoe UI', 'Inter', system-ui, -apple-system, sans-serif" font-size="68" font-weight="800" letter-spacing="-1.2" fill="{title_fill}" filter="{title_glow}">Pedro Monteiro</text>
  <text x="94" y="210" font-family="ui-monospace, 'Cascadia Code', 'Fira Code', Consolas, monospace" font-size="25" font-weight="600" letter-spacing="0.4" fill="{subtitle_color}">Data Science · Data Engineering · Applied AI</text>

  <!-- Framed Avatar over Sun -->
  <rect x="{av_x}" y="{av_y}" width="{av_size}" height="{av_size}" rx="24" fill="{frame_bg}" stroke="url(#bezelGrad)" stroke-width="5" filter="url(#frameGlow)"/>
  <image href="{avatar_uri}" x="{av_x + 8}" y="{av_y + 8}" width="{av_size - 16}" height="{av_size - 16}" preserveAspectRatio="xMidYMid slice" clip-path="url(#avatarClip)"/>

  <!-- Bottom Monospace Grid Labels -->
  <text x="94" y="334" font-family="ui-monospace, 'Cascadia Code', 'Fira Code', Consolas, monospace" font-size="21" font-weight="600" fill="{footer_text_color}">&#9656; pedrombz/pedrombz</text>
  <text x="1508" y="334" text-anchor="end" font-family="ui-monospace, 'Cascadia Code', 'Fira Code', Consolas, monospace" font-size="21" font-weight="600" fill="{footer_text_color}">https://github.com/pedrombz/pedrombz</text>
</svg>
"""


def generate_side_avatar(out_path: Path) -> None:
    """Create a crisp rounded squircle avatar with subtle cyan/indigo glow for About Me."""
    size = 360
    pad = 22
    inner = size - pad * 2
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))

    # Glow backdrop
    glow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(glow)
    gdraw.rounded_rectangle([pad - 4, pad - 4, size - pad + 4, size - pad + 4], radius=54, fill=(56, 189, 248, 175))
    glow = glow.filter(ImageFilter.GaussianBlur(radius=12))
    canvas.alpha_composite(glow)

    # Border ring
    bdraw = ImageDraw.Draw(canvas)
    bdraw.rounded_rectangle([pad - 3, pad - 3, size - pad + 3, size - pad + 3], radius=52, fill=(56, 189, 248, 255))

    # Cropped avatar image
    img = Image.open(AVATAR_SRC).convert("RGBA")
    side = min(img.size)
    left = (img.width - side) // 2
    top = (img.height - side) // 2
    img = img.crop((left, top, left + side, top + side)).resize((inner, inner), Image.Resampling.LANCZOS)

    mask = Image.new("L", (inner, inner), 0)
    mdraw = ImageDraw.Draw(mask)
    mdraw.rounded_rectangle([0, 0, inner, inner], radius=48, fill=255)
    canvas.paste(img, (pad, pad), mask)
    canvas.save(out_path, "PNG", optimize=True)


def render_svg_to_png(edge: str, svg_text: str, png_path: Path, tmp_html: Path, width: int, height: int) -> None:
    html = (
        f'<!doctype html><html><body style="margin:0;padding:0;overflow:hidden;background:transparent;">'
        f"{svg_text}</body></html>"
    )
    tmp_html.write_text(html, encoding="utf-8")
    subprocess.run(
        [
            edge,
            "--headless=new",
            "--disable-gpu",
            f"--window-size={width},{height}",
            f"--screenshot={png_path}",
            tmp_html.as_uri(),
        ],
        check=True,
    )


def main() -> None:
    ART_DIR.mkdir(parents=True, exist_ok=True)
    edge = find_edge()
    uri = avatar_data_uri()
    tmp_dir = Path(r"C:\Users\pedro.monteiro\.gemini\antigravity\brain\6d53d39b-27fa-4045-9fae-faf1d596fb10\scratch")
    tmp_dir.mkdir(parents=True, exist_ok=True)

    for mode in ("dark", "light"):
        svg = build_banner_svg(mode, uri)
        out_png = ART_DIR / f"header-{mode}.png"
        render_svg_to_png(edge, svg, out_png, tmp_dir / f"banner-{mode}.html", 1600, 380)
        # Ensure exact 1600x380 crisp PNG and optimize file size
        im = Image.open(out_png).crop((0, 0, 1600, 380))
        im.save(out_png, "PNG", optimize=True)
        print(f"Generated {out_png.name} ({out_png.stat().st_size / 1024:.1f} KB)")

    side_path = ART_DIR / "avatar-side.png"
    generate_side_avatar(side_path)
    print(f"Generated {side_path.name} ({side_path.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
