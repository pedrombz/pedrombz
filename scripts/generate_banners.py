"""Generate clean, minimal Dark & Light editorial banners, footers & side photo for pedrombz.

No neon glows, no chrome gradients, no AI-slop aesthetics — crisp editorial
geometry aligned with GitHub's native Dark and Light palettes.

Usage:
  uv run --with pillow python scripts/generate_banners.py
"""

from __future__ import annotations

import subprocess
import tempfile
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


def build_grid_svg(width: int, height: int, horizon_y: int, line_color: str, opacity: float) -> str:
    lines: list[str] = []
    cx = width * 0.50

    num_h = 9
    for i in range(num_h):
        t = (i / (num_h - 1)) ** 2.0
        y = horizon_y + t * (height - horizon_y)
        op = opacity * (0.28 + 0.65 * t)
        lines.append(
            f'<line x1="0" y1="{y:.1f}" x2="{width}" y2="{y:.1f}" '
            f'stroke="{line_color}" stroke-width="1" opacity="{op:.2f}"/>'
        )

    num_v = 28
    spread = width * 1.9
    for i in range(-num_v // 2, num_v // 2 + 1):
        frac = i / (num_v // 2)
        bx = cx + frac * spread
        tx = cx + frac * (width * 0.30)
        lines.append(
            f'<line x1="{tx:.1f}" y1="{horizon_y}" x2="{bx:.1f}" y2="{height}" '
            f'stroke="{line_color}" stroke-width="1" opacity="{opacity * 0.80:.2f}"/>'
        )

    return "\n    ".join(lines)


def build_data_motif_svg(mode: str) -> str:
    if mode == "dark":
        bar_muted = "#21262D"
        bar_mid = "#2D394B"
        bar_accent = "#58A6FF"
        line_color = "#58A6FF"
        guide_color = "#30363D"
        label_color = "#8B949E"
        node_fill = "#0D1117"
    else:
        bar_muted = "#EAEEF2"
        bar_mid = "#CFE2FC"
        bar_accent = "#0969DA"
        line_color = "#0969DA"
        guide_color = "#D0D7DE"
        label_color = "#57606A"
        node_fill = "#FFFFFF"

    x0 = 1148
    base_y = 190
    bar_w = 24
    gap = 18
    heights = [26, 38, 32, 52, 46, 66, 60, 78, 90]

    parts: list[str] = []
    # Subtle horizontal guide rules
    for gy in (94, 126, 158, 190):
        parts.append(
            f'<line x1="{x0 - 8}" y1="{gy}" x2="1512" y2="{gy}" '
            f'stroke="{guide_color}" stroke-width="1" stroke-dasharray="3 5" opacity="0.75"/>'
        )

    # Header micro-label above chart
    parts.append(
        f'<text x="1508" y="58" text-anchor="end" '
        f'font-family="ui-monospace, \'Cascadia Code\', Consolas, monospace" '
        f'font-size="13" font-weight="500" letter-spacing="1.6" fill="{label_color}">'
        f'ETL · ANALYTICS · BI · AI</text>'
    )

    pts: list[tuple[float, float]] = []
    for idx, bh in enumerate(heights):
        bx = x0 + idx * (bar_w + gap)
        by = base_y - bh
        if idx >= 7:
            fill = bar_accent
            op = "0.95" if idx == 8 else "0.65"
        elif idx >= 5:
            fill = bar_mid
            op = "0.95"
        else:
            fill = bar_muted
            op = "0.95"
        parts.append(
            f'<rect x="{bx}" y="{by}" width="{bar_w}" height="{bh}" rx="4" fill="{fill}" opacity="{op}"/>'
        )
        pts.append((bx + bar_w / 2, by - 12))

    poly_points = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    parts.append(
        f'<polyline points="{poly_points}" fill="none" stroke="{line_color}" '
        f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" opacity="0.9"/>'
    )
    for idx, (px, py) in enumerate(pts):
        if idx in (0, 3, 5, 8):
            r = "4.5" if idx == 8 else "3.5"
            parts.append(
                f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r}" fill="{node_fill}" '
                f'stroke="{line_color}" stroke-width="2"/>'
            )

    return "\n    ".join(parts)


def build_banner_svg(mode: str) -> str:
    w, h = 1600, 320
    horizon_y = 216

    if mode == "dark":
        sky_top, sky_bot = "#0D1117", "#161B22"
        ground_top, ground_bot = "#12171E", "#0D1117"
        horizon_color = "#58A6FF"
        grid_color = "#30363D"
        grid_opacity = 0.85
        title_color = "#F0F6FC"
        subtitle_color = "#8B949E"
        footer_text_color = "#8B949E"
        accent_dot = "#58A6FF"
        border_color = "#30363D"
    else:
        sky_top, sky_bot = "#FFFFFF", "#F6F8FA"
        ground_top, ground_bot = "#F6F8FA", "#FFFFFF"
        horizon_color = "#0969DA"
        grid_color = "#D0D7DE"
        grid_opacity = 0.85
        title_color = "#1F2328"
        subtitle_color = "#57606A"
        footer_text_color = "#57606A"
        accent_dot = "#0969DA"
        border_color = "#D0D7DE"

    grid_svg = build_grid_svg(w, h, horizon_y, grid_color, grid_opacity)
    motif_svg = build_data_motif_svg(mode)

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
    <clipPath id="frameClip"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14"/></clipPath>
    <clipPath id="groundClip"><rect x="0" y="{horizon_y}" width="{w}" height="{h - horizon_y}"/></clipPath>
  </defs>

  <g clip-path="url(#frameClip)">
    <!-- Sky -->
    <rect x="0" y="0" width="{w}" height="{horizon_y}" fill="url(#sky)"/>

    <!-- Ground + Perspective Grid -->
    <rect x="0" y="{horizon_y}" width="{w}" height="{h - horizon_y}" fill="url(#ground)"/>
    <g clip-path="url(#groundClip)">
      {grid_svg}
    </g>

    <!-- Crisp Horizon Rule -->
    <line x1="0" y1="{horizon_y}" x2="{w}" y2="{horizon_y}" stroke="{horizon_color}" stroke-width="2"/>

    <!-- Left Editorial Typography -->
    <circle cx="96" cy="70" r="4" fill="{accent_dot}"/>
    <text x="110" y="75" font-family="ui-monospace, 'Cascadia Code', Consolas, monospace" font-size="14" font-weight="600" letter-spacing="2" fill="{subtitle_color}">FORTALEZA, BRAZIL · DATA &amp; AI</text>
    <text x="90" y="140" font-family="'Segoe UI', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif" font-size="60" font-weight="700" letter-spacing="-1.3" fill="{title_color}">Pedro Davi Monteiro</text>
    <text x="92" y="182" font-family="ui-monospace, 'Cascadia Code', Consolas, monospace" font-size="21" font-weight="500" fill="{subtitle_color}">Data Science · Data Engineering · Analytics · BI</text>

    <!-- Right Minimal Data Telemetry Motif -->
    <g>
      {motif_svg}
    </g>

    <!-- Bottom Monospace Bar -->
    <circle cx="96" cy="272" r="4" fill="{accent_dot}"/>
    <text x="110" y="278" font-family="ui-monospace, 'Cascadia Code', Consolas, monospace" font-size="17" font-weight="500" fill="{footer_text_color}">pedrombz/pedrombz</text>
    <text x="1508" y="278" text-anchor="end" font-family="ui-monospace, 'Cascadia Code', Consolas, monospace" font-size="17" font-weight="500" fill="{footer_text_color}">github.com/pedrombz</text>
  </g>

  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="none" stroke="{border_color}" stroke-width="2"/>
</svg>
"""


def build_footer_svg(mode: str) -> str:
    w, h = 1600, 68
    if mode == "dark":
        bg_top, bg_bot = "#161B22", "#0D1117"
        accent = "#58A6FF"
        text_color = "#8B949E"
        border_color = "#30363D"
    else:
        bg_top, bg_bot = "#F6F8FA", "#FFFFFF"
        accent = "#0969DA"
        text_color = "#57606A"
        border_color = "#D0D7DE"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="fbg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{bg_top}"/>
      <stop offset="100%" stop-color="{bg_bot}"/>
    </linearGradient>
    <clipPath id="fClip"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="12"/></clipPath>
  </defs>
  <g clip-path="url(#fClip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#fbg)"/>
    <line x1="0" y1="2" x2="{w}" y2="2" stroke="{accent}" stroke-width="2.5"/>
    <circle cx="52" cy="36" r="4" fill="{accent}"/>
    <text x="66" y="42" font-family="ui-monospace, 'Cascadia Code', Consolas, monospace" font-size="16" font-weight="500" fill="{text_color}">Pedro Davi Monteiro</text>
    <text x="800" y="42" text-anchor="middle" font-family="ui-monospace, 'Cascadia Code', Consolas, monospace" font-size="15" font-weight="500" fill="{text_color}">Data Science · Data Engineering · Business Intelligence · Applied AI</text>
    <text x="1548" y="42" text-anchor="end" font-family="ui-monospace, 'Cascadia Code', Consolas, monospace" font-size="16" font-weight="500" fill="{text_color}">Fortaleza, CE · Brazil</text>
  </g>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="12" fill="none" stroke="{border_color}" stroke-width="1.5"/>
</svg>
"""


def generate_side_avatar(edge: str, tmp_dir: Path, out_path: Path) -> None:
    """Create a crisp 400x400 circular portrait with subtle editorial double ring."""
    import base64

    uri = "data:image/jpeg;base64," + base64.b64encode(AVATAR_SRC.read_bytes()).decode("ascii")
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="400" height="400" viewBox="0 0 400 400">
  <defs>
    <clipPath id="c"><circle cx="200" cy="200" r="182"/></clipPath>
    <radialGradient id="vignette" cx="50%" cy="46%" r="54%">
      <stop offset="72%" stop-color="#0D1117" stop-opacity="0"/>
      <stop offset="100%" stop-color="#0D1117" stop-opacity="0.14"/>
    </radialGradient>
  </defs>
  <circle cx="200" cy="200" r="196" fill="none" stroke="#2F81F7" stroke-width="2.5" opacity="0.72"/>
  <circle cx="200" cy="200" r="188" fill="#161B22" stroke="#30363D" stroke-width="2"/>
  <image href="{uri}" x="18" y="18" width="364" height="364" preserveAspectRatio="xMidYMid slice" clip-path="url(#c)"/>
  <circle cx="200" cy="200" r="182" fill="url(#vignette)"/>
  <circle cx="200" cy="200" r="182" fill="none" stroke="#30363D" stroke-width="1.5" opacity="0.65"/>
</svg>"""
    render_svg_to_png(edge, svg, out_path, tmp_dir / "avatar-circle.html", 400, 400)
    im = Image.open(out_path).crop((0, 0, 400, 400))
    im.save(out_path, "PNG", optimize=True)


def render_svg_to_png(edge: str, svg_text: str, png_path: Path, tmp_html: Path, width: int, height: int) -> None:
    html = (
        '<!doctype html><html><body style="margin:0;padding:0;overflow:hidden;background:transparent;">'
        f"{svg_text}</body></html>"
    )
    tmp_html.write_text(html, encoding="utf-8")
    subprocess.run(
        [
            edge,
            "--headless=new",
            "--disable-gpu",
            "--force-device-scale-factor=1",
            "--hide-scrollbars",
            f"--window-size={width},{height}",
            f"--screenshot={png_path}",
            tmp_html.as_uri(),
        ],
        check=True,
    )


def main() -> None:
    ART_DIR.mkdir(parents=True, exist_ok=True)
    edge = find_edge()

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        for mode in ("dark", "light"):
            svg = build_banner_svg(mode)
            out_png = ART_DIR / f"header-{mode}.png"
            render_svg_to_png(edge, svg, out_png, tmp_dir / f"banner-{mode}.html", 1600, 320)
            im = Image.open(out_png).crop((0, 0, 1600, 320))
            im.save(out_png, "PNG", optimize=True)
            print(f"Generated {out_png.name} ({out_png.stat().st_size / 1024:.1f} KB)")

            fsvg = build_footer_svg(mode)
            fout_png = ART_DIR / f"footer-{mode}.png"
            render_svg_to_png(edge, fsvg, fout_png, tmp_dir / f"footer-{mode}.html", 1600, 68)
            fim = Image.open(fout_png).crop((0, 0, 1600, 68))
            fim.save(fout_png, "PNG", optimize=True)
            print(f"Generated {fout_png.name} ({fout_png.stat().st_size / 1024:.1f} KB)")

        side_path = ART_DIR / "avatar-side.png"
        generate_side_avatar(edge, tmp_dir, side_path)
        print(f"Generated {side_path.name} ({side_path.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
