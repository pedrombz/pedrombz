"""Generate clean, minimal Dark & Light header banners + side photo for pedrombz.

No neon glows, no chrome gradients, no AI-slop aesthetics — crisp editorial
geometry inspired by GitHub's native palette and Houria-hs's clean composition.

Usage:
  uv run --with pillow python scripts/generate_banners.py
"""

from __future__ import annotations

import base64
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw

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

    num_h = 12
    for i in range(num_h):
        t = (i / (num_h - 1)) ** 2.1
        y = horizon_y + t * (height - horizon_y)
        op = opacity * (0.35 + 0.65 * t)
        lines.append(
            f'<line x1="0" y1="{y:.1f}" x2="{width}" y2="{y:.1f}" '
            f'stroke="{line_color}" stroke-width="1" opacity="{op:.2f}"/>'
        )

    num_v = 30
    spread = width * 2.0
    for i in range(-num_v // 2, num_v // 2 + 1):
        frac = i / (num_v // 2)
        bx = cx + frac * spread
        tx = cx + frac * (width * 0.30)
        lines.append(
            f'<line x1="{tx:.1f}" y1="{horizon_y}" x2="{bx:.1f}" y2="{height}" '
            f'stroke="{line_color}" stroke-width="1" opacity="{opacity * 0.85:.2f}"/>'
        )

    return "\n    ".join(lines)


def build_banner_svg(mode: str, avatar_uri: str) -> str:
    w, h = 1600, 360
    horizon_y = 218

    if mode == "dark":
        sky_top, sky_bot = "#0D1117", "#161B22"
        ground_top, ground_bot = "#12171E", "#0D1117"
        horizon_color = "#58A6FF"
        grid_color = "#30363D"
        grid_opacity = 0.85
        title_color = "#F0F6FC"
        subtitle_color = "#8B949E"
        footer_text_color = "#8B949E"
        frame_border = "#30363D"
        frame_bg = "#FFFFFF"
        accent_dot = "#58A6FF"
    else:
        sky_top, sky_bot = "#FFFFFF", "#F6F8FA"
        ground_top, ground_bot = "#F6F8FA", "#FFFFFF"
        horizon_color = "#0969DA"
        grid_color = "#D0D7DE"
        grid_opacity = 0.85
        title_color = "#1F2328"
        subtitle_color = "#57606A"
        footer_text_color = "#57606A"
        frame_border = "#D0D7DE"
        frame_bg = "#FFFFFF"
        accent_dot = "#0969DA"

    grid_svg = build_grid_svg(w, h, horizon_y, grid_color, grid_opacity)

    av_size = 184
    av_x = 1316
    av_y = 88

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{sky_top}"/>
      <stop offset="100%" stop-color="{sky_bot}"/>
    </linearGradient>
    <linearGradient id="ground" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{ground_top}"/>
      <stop offset="100%" stop-color="{ground_bot}"/>
    </linearGradient>
    <clipPath id="groundClip"><rect x="0" y="{horizon_y}" width="{w}" height="{h - horizon_y}"/></clipPath>
    <clipPath id="avatarClip"><rect x="{av_x + 4}" y="{av_y + 4}" width="{av_size - 8}" height="{av_size - 8}" rx="18"/></clipPath>
  </defs>

  <!-- Sky -->
  <rect x="0" y="0" width="{w}" height="{horizon_y}" fill="url(#sky)"/>

  <!-- Ground + Subtle Perspective Grid -->
  <rect x="0" y="{horizon_y}" width="{w}" height="{h - horizon_y}" fill="url(#ground)"/>
  <g clip-path="url(#groundClip)">
    {grid_svg}
  </g>

  <!-- Crisp Horizon Rule -->
  <line x1="0" y1="{horizon_y}" x2="{w}" y2="{horizon_y}" stroke="{horizon_color}" stroke-width="2"/>

  <!-- Left Typography -->
  <text x="92" y="144" font-family="'Segoe UI', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif" font-size="62" font-weight="700" letter-spacing="-1.2" fill="{title_color}">Pedro Davi Monteiro</text>
  <text x="94" y="192" font-family="ui-monospace, 'Cascadia Code', Consolas, monospace" font-size="22" font-weight="500" fill="{subtitle_color}">Data Science · Data Engineering · Analytics · BI</text>

  <!-- Clean Framed Portrait -->
  <rect x="{av_x}" y="{av_y}" width="{av_size}" height="{av_size}" rx="22" fill="{frame_bg}" stroke="{frame_border}" stroke-width="2.5"/>
  <image href="{avatar_uri}" x="{av_x + 4}" y="{av_y + 4}" width="{av_size - 8}" height="{av_size - 8}" preserveAspectRatio="xMidYMid slice" clip-path="url(#avatarClip)"/>

  <!-- Bottom Monospace Labels -->
  <circle cx="100" cy="307" r="4" fill="{accent_dot}"/>
  <text x="114" y="314" font-family="ui-monospace, 'Cascadia Code', Consolas, monospace" font-size="19" font-weight="500" fill="{footer_text_color}">pedrombz/pedrombz</text>
  <text x="1500" y="314" text-anchor="end" font-family="ui-monospace, 'Cascadia Code', Consolas, monospace" font-size="19" font-weight="500" fill="{footer_text_color}">github.com/pedrombz</text>
</svg>
"""


def generate_side_avatar(out_path: Path) -> None:
    """Create a crisp 4x supersampled rounded portrait with clean subtle border."""
    scale = 4
    size = 360 * scale
    pad = 8 * scale
    inner = size - pad * 2
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))

    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle(
        [pad - 2 * scale, pad - 2 * scale, size - pad + 2 * scale, size - pad + 2 * scale],
        radius=42 * scale,
        fill=(48, 54, 61, 255),
    )

    img = Image.open(AVATAR_SRC).convert("RGBA")
    side = min(img.size)
    left = (img.width - side) // 2
    top = (img.height - side) // 2
    img = img.crop((left, top, left + side, top + side)).resize((inner, inner), Image.Resampling.LANCZOS)

    mask = Image.new("L", (inner, inner), 0)
    mdraw = ImageDraw.Draw(mask)
    mdraw.rounded_rectangle([0, 0, inner, inner], radius=40 * scale, fill=255)
    canvas.paste(img, (pad, pad), mask)
    final = canvas.resize((360, 360), Image.Resampling.LANCZOS)
    final.save(out_path, "PNG", optimize=True)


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
        render_svg_to_png(edge, svg, out_png, tmp_dir / f"clean-banner-{mode}.html", 1600, 360)
        im = Image.open(out_png).crop((0, 0, 1600, 360))
        im.save(out_png, "PNG", optimize=True)
        print(f"Generated {out_png.name} ({out_png.stat().st_size / 1024:.1f} KB)")

    side_path = ART_DIR / "avatar-side.png"
    generate_side_avatar(side_path)
    print(f"Generated {side_path.name} ({side_path.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
