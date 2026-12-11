"""Generate animated WevcastDEV-inspired Dark & Light SVGs for pedrombz GitHub Profile.

Produces:
  - dark.svg / light.svg (1180x610 macOS terminal hero with holographic VISUAL.MAP
    portrait generated from Pedro's avatar + animated SYSTEM.INFO readout)
  - assets/project-{slug}-{dark|light}.svg (cohesive clickable featured project cards)

Run with:
  uv run --with pillow python scripts/generate_assets.py
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from html import escape
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter

ROOT_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT_DIR / "assets"
AVATAR_PATH = Path(__file__).resolve().parent / "avatar.jpg"

FONT_MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
FONT_SANS = "'Inter','Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif"


@dataclass(frozen=True)
class Theme:
    name: str
    outer_bg: str
    panel_top: str
    panel_bot: str
    titlebar_bg: str
    titlebar_line: str
    map_bg: str
    map_stroke: str
    cyan: str
    violet: str
    emerald: str
    amber: str
    text_primary: str
    text_secondary: str
    text_muted: str
    dots_color: str
    badge_bg: str
    badge_text: str
    card_bg: str
    card_border: str
    chip_bg: str
    chip_border: str
    chip_text: str
    cyan_soft: str
    cyan_border: str
    violet_soft: str
    violet_border: str
    emerald_soft: str
    emerald_border: str
    amber_soft: str
    amber_border: str
    glow_opacity: str


DARK = Theme(
    name="dark",
    outer_bg="#070B16",
    panel_top="#0A101F",
    panel_bot="#0C1426",
    titlebar_bg="#0B1222",
    titlebar_line="rgba(255,255,255,0.10)",
    map_bg="#080D1A",
    map_stroke="rgba(34,211,238,0.35)",
    cyan="#22D3EE",
    violet="#A78BFA",
    emerald="#10B981",
    amber="#FBBF24",
    text_primary="#F8FAFC",
    text_secondary="#94A3B8",
    text_muted="#64748B",
    dots_color="rgba(148,163,184,0.34)",
    badge_bg="rgba(124,58,237,0.22)",
    badge_text="#C4B5FD",
    card_bg="#0A101F",
    card_border="#1E293B",
    chip_bg="#111A2E",
    chip_border="#23324D",
    chip_text="#CBD5E1",
    cyan_soft="rgba(34,211,238,0.12)",
    cyan_border="rgba(34,211,238,0.32)",
    violet_soft="rgba(167,139,250,0.13)",
    violet_border="rgba(167,139,250,0.34)",
    emerald_soft="rgba(16,185,129,0.13)",
    emerald_border="rgba(16,185,129,0.34)",
    amber_soft="rgba(251,191,36,0.12)",
    amber_border="rgba(251,191,36,0.32)",
    glow_opacity="0.18",
)

LIGHT = Theme(
    name="light",
    outer_bg="#E2E8F0",
    panel_top="#FFFFFF",
    panel_bot="#F8FAFC",
    titlebar_bg="#F1F5F9",
    titlebar_line="rgba(15,23,42,0.10)",
    map_bg="#FFFFFF",
    map_stroke="rgba(8,145,178,0.35)",
    cyan="#0891B2",
    violet="#7C3AED",
    emerald="#059669",
    amber="#D97706",
    text_primary="#0F172A",
    text_secondary="#475569",
    text_muted="#64748B",
    dots_color="rgba(15,23,42,0.24)",
    badge_bg="#EDE9FE",
    badge_text="#5B21B6",
    card_bg="#FFFFFF",
    card_border="#DCE4EE",
    chip_bg="#F8FAFC",
    chip_border="#CBD5E1",
    chip_text="#334155",
    cyan_soft="rgba(8,145,178,0.09)",
    cyan_border="rgba(8,145,178,0.28)",
    violet_soft="rgba(124,58,237,0.09)",
    violet_border="rgba(124,58,237,0.28)",
    emerald_soft="rgba(5,150,105,0.10)",
    emerald_border="rgba(5,150,105,0.28)",
    amber_soft="rgba(217,119,6,0.10)",
    amber_border="rgba(217,119,6,0.28)",
    glow_opacity="0.10",
)


# ---------------------------------------------------------------------------
# HOLOGRAPHIC DOT-MATRIX / SCANLINE PORTRAIT GENERATOR (FROM AVATAR)
# ---------------------------------------------------------------------------
BAYER_4X4 = (
    (0, 8, 2, 10),
    (12, 4, 14, 6),
    (3, 11, 1, 9),
    (15, 7, 13, 5),
)


def extract_portrait_paths(
    avatar_path: Path, grid_w: int = 152, grid_h: int = 152
) -> tuple[list[str], list[str], str]:
    """Convert avatar photo into multi-layer scanline/dot-matrix vector paths.

    Returns:
      - 8 staggered shimmer groups (violet base halftone)
      - 4 staggered shimmer groups (cyan high-contrast edges & glasses highlights)
      - bright accent highlights path (emerald micro-sparkles)
    """
    img = Image.open(avatar_path).convert("RGB")
    w0, h0 = img.size
    # Gentle crop centered slightly toward the hamster + glasses + laptop corner
    side = min(w0, h0)
    left = (w0 - side) // 2
    top = (h0 - side) // 2
    img = img.crop((left, top, left + side, top + side))
    img = img.resize((grid_w, grid_h), Image.Resampling.LANCZOS)

    gray = img.convert("L")
    gray = ImageEnhance.Contrast(gray).enhance(1.38)
    smooth = gray.filter(ImageFilter.GaussianBlur(radius=0.6))

    px = smooth.load()
    rgb_px = img.load()

    # Compute Sobel gradient magnitude for crisp edges (glasses, ears, eyes, laptop)
    edges = [[0.0] * grid_w for _ in range(grid_h)]
    for y in range(1, grid_h - 1):
        for x in range(1, grid_w - 1):
            gx = (
                -px[x - 1, y - 1]
                + px[x + 1, y - 1]
                - 2 * px[x - 1, y]
                + 2 * px[x + 1, y]
                - px[x - 1, y + 1]
                + px[x + 1, y + 1]
            )
            gy = (
                -px[x - 1, y - 1]
                - 2 * px[x, y - 1]
                - px[x + 1, y - 1]
                + px[x - 1, y + 1]
                + 2 * px[x, y + 1]
                + px[x + 1, y + 1]
            )
            edges[y][x] = min(255.0, math.hypot(gx, gy) * 0.55)

    violet_groups: list[list[str]] = [[] for _ in range(8)]
    cyan_groups: list[list[str]] = [[] for _ in range(4)]
    emerald_runs: list[str] = []

    cx, cy = grid_w * 0.50, grid_h * 0.50

    for y in range(grid_h):
        # Scanline cadence: keep every row for edges, subtle scanline spacing for base
        v_run_start: int | None = None
        c_run_start: int | None = None
        e_run_start: int | None = None

        for x in range(grid_w + 1):
            is_v = False
            is_c = False
            is_e = False

            if x < grid_w:
                # Soft radial mask so corners fade cleanly into the HUD frame
                dx = (x - cx) / (grid_w * 0.52)
                dy = (y - cy) / (grid_h * 0.52)
                dist = math.hypot(dx, dy)
                vignette = max(0.0, min(1.0, 1.18 - dist * 0.65))

                lum = px[x, y] / 255.0
                r, g, b = rgb_px[x, y]
                edge = edges[y][x] / 255.0
                bayer = (BAYER_4X4[y & 3][x & 3] + 0.5) / 16.0

                # Blue reflection in the glasses!
                blue_screen_glow = (b - max(r, g)) / 255.0

                # Crisp cyan edge layer (glasses frame, eyes, ears, laptop contour, blue reflection)
                if (edge > 0.25 and vignette > 0.25) or (blue_screen_glow > 0.14 and lum > 0.25):
                    is_c = True
                # Emerald pinpoint sparkles on strongest glass reflection / peak highlights
                elif blue_screen_glow > 0.08 and lum > 0.45 and (x + y) % 2 == 0:
                    is_e = True
                # Violet halftone body (ordered dithered scanlines for unmistakable silhouette)
                elif y % 2 == 0:
                    # Emphasize dark glasses + midtone fur while keeping bright wall airy
                    ink = (1.0 - lum) * 0.72 + edge * 0.55
                    # Boost hamster center slightly so fur texture is rich and readable
                    if 0.18 < lum < 0.78 and dist < 0.85:
                        ink = max(ink, 0.34 + (0.78 - lum) * 0.55)
                    ink *= vignette
                    if ink > 0.22 and ink > bayer * 0.92:
                        is_v = True

            # Flush / extend violet run
            if is_v and v_run_start is None:
                v_run_start = x
            elif not is_v and v_run_start is not None:
                w_run = x - v_run_start
                grp = (y // 2 + v_run_start // 19) % 8
                violet_groups[grp].append(f"M{v_run_start} {y}h{w_run}v1h-{w_run}z")
                v_run_start = None

            # Flush / extend cyan run
            if is_c and c_run_start is None:
                c_run_start = x
            elif not is_c and c_run_start is not None:
                w_run = x - c_run_start
                grp = (y // 3 + c_run_start // 24) % 4
                cyan_groups[grp].append(f"M{c_run_start} {y}h{w_run}v1h-{w_run}z")
                c_run_start = None

            # Flush / extend emerald run
            if is_e and e_run_start is None:
                e_run_start = x
            elif not is_e and e_run_start is not None:
                w_run = x - e_run_start
                emerald_runs.append(f"M{e_run_start} {y}h{w_run}v1h-{w_run}z")
                e_run_start = None

    return (
        ["".join(g) for g in violet_groups],
        ["".join(g) for g in cyan_groups],
        "".join(emerald_runs),
    )


# ---------------------------------------------------------------------------
# TERMINAL SYSTEM.INFO LINES (100% VERIFIED FROM RESUME + GITHUB)
# ---------------------------------------------------------------------------
INFO_ROWS: tuple[tuple[str, str] | tuple[str, None], ...] = (
    ("Subject", "Pedro Davi Monteiro"),
    ("Role", "Data Intelligence Intern @ TV Jangadeiro"),
    ("Origin", "Fortaleza, CE — Brasil"),
    ("Education", "Ciência de Dados (Estácio) · IA (IFCE)"),
    ("Experience", "TV Jangadeiro · B&Q Energia · Enel Brasil"),
    ("Languages", "PT-BR (Native) · EN (B1) · ES (B1)"),
    ("Core.Lang", "Python, SQL, R, DAX, M, JavaScript, Java"),
    ("Core.BI", "Power BI, Tableau, Looker Studio, Excel"),
    ("Core.DataEng", "ETL, Apache Airflow, Pentaho, SQLite WAL"),
    ("Core.AI_Auto", "Gemini, LangGraph, n8n, FastAPI, Streamlit"),
    ("Core.DB_ERP", "PostgreSQL, MySQL, SQL Server, SAP, TOTVS"),
    ("Core.Quality", "Git, Docker, GitHub Actions, Pytest, LGPD"),
    ("- Contact", None),
    ("Grid.Mail", "pedrombz07@gmail.com"),
    ("Grid.LinkedIn", "linkedin.com/in/pedrodavimbzz"),
    ("Grid.GitHub", "@pedrombz"),
    ("Grid.WhatsApp", "(85) 99710-1691"),
)

LINE_CHARS = 78


def build_terminal_svg(
    t: Theme,
    violet_groups: list[str],
    cyan_groups: list[str],
    emerald_path: str,
) -> str:
    # Build staggered portrait reveal layers
    portrait_layers: list[str] = []
    for idx, d in enumerate(violet_groups):
        if not d:
            continue
        begin = 0.12 + idx * 0.11
        portrait_layers.append(
            f'<g opacity="0"><animate attributeName="opacity" values="0;0.88" dur="0.7s" '
            f'begin="{begin:.2f}s" fill="freeze" calcMode="spline" keyTimes="0;1" '
            f'keySplines=".4 0 .2 1"/><path d="{d}"/></g>'
        )

    cyan_layers: list[str] = []
    for idx, d in enumerate(cyan_groups):
        if not d:
            continue
        begin = 0.35 + idx * 0.14
        cyan_layers.append(
            f'<g opacity="0"><animate attributeName="opacity" values="0;0.95" dur="0.65s" '
            f'begin="{begin:.2f}s" fill="freeze" calcMode="spline" keyTimes="0;1" '
            f'keySplines=".4 0 .2 1"/><path d="{d}"/></g>'
        )

    emerald_layer = (
        f'<g opacity="0"><animate attributeName="opacity" values="0;1" dur="0.8s" '
        f'begin="0.95s" fill="freeze"/><path d="{emerald_path}"/></g>'
        if emerald_path
        else ""
    )

    # Ambient holographic particles inside VISUAL.MAP
    particles_data = [
        (68, 128, 3.8, 0.2, t.cyan),
        (398, 146, 4.4, 0.9, t.violet),
        (82, 396, 5.1, 1.4, t.emerald),
        (388, 372, 4.2, 0.6, t.cyan),
        (114, 212, 4.8, 1.8, t.violet),
        (366, 250, 3.9, 1.1, t.emerald),
        (76, 444, 4.6, 2.2, t.cyan),
        (404, 430, 4.1, 0.4, t.violet),
    ]
    particles_svg = "\n".join(
        f'<circle cx="{px}" cy="{py}" r="1.8" fill="{col}" opacity="0">'
        f'<animate attributeName="opacity" values="0;0.85;0" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/>'
        f'<animateTransform attributeName="transform" type="translate" values="0 6;0 -14" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/>'
        f"</circle>"
        for px, py, dur, beg, col in particles_data
    )

    # Build SYSTEM.INFO staggered monospace lines
    info_lines_svg: list[str] = []
    start_y = 158
    row_h = 23
    for idx, (key, val) in enumerate(INFO_ROWS):
        y = start_y + idx * row_h
        begin = 0.55 + idx * 0.08
        if val is None:
            dashes = "-" * (LINE_CHARS - len(key) - 1)
            text_content = (
                f'<tspan fill="{t.text_secondary}">{escape(key)} </tspan>'
                f'<tspan fill="{t.dots_color}">{dashes}</tspan>'
            )
        else:
            dot_count = max(3, LINE_CHARS - len(key) - len(val) - 2)
            dots = "." * dot_count
            text_content = (
                f'<tspan fill="{t.cyan}">{escape(key)} </tspan>'
                f'<tspan fill="{t.dots_color}">{dots}</tspan>'
                f'<tspan fill="{t.text_primary}" font-weight="600"> {escape(val)}</tspan>'
            )

        info_lines_svg.append(
            f'<g opacity="0">'
            f'<animate attributeName="opacity" from="0" to="1" dur="0.38s" begin="{begin:.2f}s" fill="freeze"/>'
            f'<animateTransform attributeName="transform" type="translate" values="-8 0;0 0" dur="0.38s" begin="{begin:.2f}s" fill="freeze"/>'
            f'<text x="470" y="{y}" font-size="13.8" textLength="655" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{text_content}</text>'
            f"</g>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="610" viewBox="0 0 1180 610" font-family="{FONT_MONO}" role="img" aria-label="Pedro Davi Monteiro — profile.sh --live">
<defs>
  <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#7C3AED"><animate attributeName="stop-color" values="#7C3AED;#22D3EE;#10B981;#7C3AED" dur="10s" repeatCount="indefinite"/></stop>
    <stop offset="0.5" stop-color="#22D3EE"><animate attributeName="stop-color" values="#22D3EE;#10B981;#7C3AED;#22D3EE" dur="10s" repeatCount="indefinite"/></stop>
    <stop offset="1" stop-color="#10B981"><animate attributeName="stop-color" values="#10B981;#7C3AED;#22D3EE;#10B981" dur="10s" repeatCount="indefinite"/></stop>
  </linearGradient>
  <linearGradient id="panelGrad" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{t.panel_top}"/>
    <stop offset="1" stop-color="{t.panel_bot}"/>
  </linearGradient>
  <linearGradient id="scanBeam" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{t.cyan}" stop-opacity="0"/>
    <stop offset="50%" stop-color="{t.cyan}" stop-opacity="0.24"/>
    <stop offset="100%" stop-color="{t.cyan}" stop-opacity="0"/>
  </linearGradient>
  <filter id="glow8" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="7"/></filter>
  <filter id="glow3" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3"/></filter>
  <filter id="txtGlow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="0.9" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <clipPath id="winClip"><rect x="2" y="2" width="1176" height="606" rx="18"/></clipPath>
  <clipPath id="mapClip"><rect x="37" y="85" width="398" height="490" rx="9"/></clipPath>
</defs>

<rect x="2" y="2" width="1176" height="606" rx="18" fill="{t.outer_bg}"/>
<g clip-path="url(#winClip)">
  <rect x="2" y="2" width="1176" height="606" fill="url(#panelGrad)"/>

  <!-- macOS Terminal Title Bar -->
  <rect x="2" y="2" width="1176" height="46" fill="{t.titlebar_bg}"/>
  <line x1="2" y1="48" x2="1178" y2="48" stroke="{t.titlebar_line}"/>
  <circle cx="30" cy="25" r="5.5" fill="#ff5f56"/>
  <circle cx="50" cy="25" r="5.5" fill="#ffbd2e"/>
  <circle cx="70" cy="25" r="5.5" fill="#27c93f"/>
  <text x="590" y="29" text-anchor="middle" font-size="12" fill="{t.text_secondary}">pedrombz07@gmail.com — % ./profile.sh --live</text>

  <!-- LEFT PANEL: VISUAL.MAP -->
  <text x="38" y="74" font-size="10" letter-spacing="3" fill="{t.text_secondary}">VISUAL.MAP</text>
  <text x="434" y="74" text-anchor="end" font-size="9.5" letter-spacing="1.5" fill="{t.cyan}">HOLOMATRIX // 152x152</text>

  <rect x="36" y="84" width="400" height="492" rx="10" fill="none" stroke="{t.cyan}" stroke-width="2" opacity="0.42" filter="url(#glow3)"/>
  <rect x="36" y="84" width="400" height="492" rx="10" fill="{t.map_bg}" stroke="{t.map_stroke}"/>

  <!-- Corner Brackets -->
  <path d="M 36 100 L 36 84 L 52 84" fill="none" stroke="{t.cyan}" stroke-width="2" opacity="0.85"/>
  <path d="M 420 84 L 436 84 L 436 100" fill="none" stroke="{t.cyan}" stroke-width="2" opacity="0.85"/>
  <path d="M 36 560 L 36 576 L 52 576" fill="none" stroke="{t.cyan}" stroke-width="2" opacity="0.85"/>
  <path d="M 420 576 L 436 576 L 436 560" fill="none" stroke="{t.cyan}" stroke-width="2" opacity="0.85"/>

  <g clip-path="url(#mapClip)">
    <!-- Holographic Dot-Matrix Portrait (Avatar) -->
    <g transform="translate(51, 98) scale(2.434, 2.434)" fill="{t.violet}" shape-rendering="crispEdges">
      {"".join(portrait_layers)}
    </g>
    <g transform="translate(51, 98) scale(2.434, 2.434)" fill="{t.cyan}" shape-rendering="crispEdges">
      {"".join(cyan_layers)}
    </g>
    <g transform="translate(51, 98) scale(2.434, 2.434)" fill="{t.emerald}" shape-rendering="crispEdges">
      {emerald_layer}
    </g>

    <!-- Looping Holographic Scanline Beam -->
    <rect x="38" y="84" width="396" height="36" fill="url(#scanBeam)">
      <animateTransform attributeName="transform" type="translate" values="0 -40;0 420" dur="5.8s" repeatCount="indefinite"/>
    </rect>

    <!-- Ambient Telemetry Particles -->
    {particles_svg}

    <!-- Bottom HUD Strip inside VISUAL.MAP -->
    <line x1="52" y1="482" x2="420" y2="482" stroke="{t.titlebar_line}" stroke-width="1"/>

    <!-- Mini Animated Data Telemetry Bars -->
    <rect x="54" y="510" width="5" height="16" rx="1.5" fill="{t.violet}">
      <animate attributeName="height" values="12;24;10;20;12" dur="2.6s" repeatCount="indefinite"/>
      <animate attributeName="y" values="514;502;516;506;514" dur="2.6s" repeatCount="indefinite"/>
    </rect>
    <rect x="63" y="504" width="5" height="22" rx="1.5" fill="{t.cyan}">
      <animate attributeName="height" values="22;12;26;14;22" dur="2.2s" repeatCount="indefinite"/>
      <animate attributeName="y" values="504;514;500;512;504" dur="2.2s" repeatCount="indefinite"/>
    </rect>
    <rect x="72" y="508" width="5" height="18" rx="1.5" fill="{t.emerald}">
      <animate attributeName="height" values="16;26;12;22;16" dur="2.9s" repeatCount="indefinite"/>
      <animate attributeName="y" values="510;500;514;504;510" dur="2.9s" repeatCount="indefinite"/>
    </rect>
    <rect x="81" y="512" width="5" height="14" rx="1.5" fill="{t.cyan}">
      <animate attributeName="height" values="10;20;14;24;10" dur="2.4s" repeatCount="indefinite"/>
      <animate attributeName="y" values="516;506;512;502;516" dur="2.4s" repeatCount="indefinite"/>
    </rect>

    <text x="100" y="507" font-size="10.5" font-weight="700" fill="{t.text_primary}">PEDRO DAVI MONTEIRO</text>
    <text x="100" y="523" font-size="9.5" fill="{t.cyan}">DATA · BI · ETL · APPLIED AI</text>

    <text x="54" y="548" font-size="9.5" fill="{t.text_muted}">NODE // FORTALEZA-CE</text>
    <circle cx="352" cy="544.5" r="3" fill="{t.emerald}">
      <animate attributeName="opacity" values="1;0.25;1" dur="1.8s" repeatCount="indefinite"/>
    </circle>
    <text x="361" y="548" font-size="9.5" font-weight="600" fill="{t.emerald}">ONLINE</text>
  </g>

  <!-- RIGHT PANEL: SYSTEM.INFO -->
  <text x="470" y="104" font-size="13" font-weight="700" letter-spacing="2.2" fill="{t.cyan}" filter="url(#txtGlow)">SYSTEM.INFO</text>
  <line x1="594" y1="100" x2="1072" y2="100" stroke="{t.titlebar_line}"/>
  <circle cx="1088" cy="100" r="3.5" fill="{t.emerald}">
    <animate attributeName="opacity" values="1;0.25;1" dur="1.6s" repeatCount="indefinite"/>
  </circle>
  <text x="1098" y="104" font-size="10.5" font-weight="700" letter-spacing="1.4" fill="{t.emerald}">LIVE</text>

  <!-- Identity Highlight Pill -->
  <g opacity="0">
    <animate attributeName="opacity" from="0" to="1" dur="0.45s" begin="0.35s" fill="freeze"/>
    <rect x="470" y="118" width="184" height="22" rx="5" fill="{t.badge_bg}"/>
    <text x="480" y="133" font-size="12.5" font-weight="700" fill="{t.badge_text}">pedrombz07@gmail.com</text>
    <line x1="664" y1="129" x2="1125" y2="129" stroke="{t.titlebar_line}"/>
  </g>

  <!-- Staggered Terminal Lines -->
  {chr(10).join("  " + line for line in info_lines_svg)}

  <!-- Bottom Prompt -->
  <g opacity="0">
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="2.05s" fill="freeze"/>
    <text x="470" y="566" font-size="13.5" fill="{t.text_secondary}">&#9656; Stats, contribution snake &amp; featured projects below &#8595; <tspan fill="{t.cyan}">&#9608;<animate attributeName="fill-opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></tspan></text>
  </g>
</g>

<!-- Animated Neon Border Frame -->
<rect x="3" y="3" width="1174" height="604" rx="17" fill="none" stroke="url(#accent)" stroke-width="3" opacity="0.52" filter="url(#glow8)"/>
<rect x="3" y="3" width="1174" height="604" rx="17" fill="none" stroke="url(#accent)" stroke-width="1.6"/>
</svg>
"""


# ---------------------------------------------------------------------------
# FEATURED PROJECT CARDS (RE-THEMED TO EXACT WEVCASTDEV PALETTE)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class ProjectSpec:
    slug: str
    index: str
    category: str
    color: str
    title: str
    subtitle: str
    desc_lines: tuple[str, ...]
    highlight: str
    tags: tuple[str, ...]
    icon: str


PROJECTS: tuple[ProjectSpec, ...] = (
    ProjectSpec(
        slug="maestro",
        index="01",
        category="ETL ORCHESTRATOR & AI",
        color="cyan",
        title="Maestro",
        subtitle="Orquestrador ETL + Painel Streamlit + Agente Gemini",
        desc_lines=(
            "Orquestrador leve de pipelines em Python com observabilidade",
            "em tempo real, persistência SQLite WAL e agente multiestágio",
            "para classificação automatizada de retrancas de telejornal.",
        ),
        highlight="Subprocessos isolados · Hot-reload · 6 gatilhos · Alertas",
        tags=("Python", "Streamlit", "SQLite WAL", "Gemini", "APScheduler"),
        icon="maestro",
    ),
    ProjectSpec(
        slug="radar-vagas",
        index="02",
        category="AUTONOMOUS DATA RADAR",
        color="violet",
        title="RadarVagasDados",
        subtitle="Coleta assíncrona em APIs oficiais + Mini-CRM Telegram",
        desc_lines=(
            "Bot autônomo que monitora ~4.000+ vagas em APIs públicas",
            "(Greenhouse, Lever, Ashby, Remotive, GitHub BR), deduplica",
            "em <1s via SHA-256 e envia resumos ranqueados via Gemini.",
        ),
        highlight="Async httpx · Proteção SSRF · Rate limiting · Pydantic v2",
        tags=("Python", "Async httpx", "Telegram", "SQLite WAL", "Gemini"),
        icon="radar",
    ),
    ProjectSpec(
        slug="inscricoes-ifce",
        index="03",
        category="DATA PIPELINE & LGPD",
        color="emerald",
        title="Análise de Inscrições — IFCE",
        subtitle="Extração de PDFs públicos + Validação sem PII",
        desc_lines=(
            "Pipeline modular que extrai editais em PDF via PyMuPDF,",
            "valida integridade estrutural em conformidade com a LGPD e",
            "gera indicadores estatísticos e gráficos reproduzíveis.",
        ),
        highlight="743 registros · 6 polos · PDF sintético · Anti-Injection",
        tags=("Python", "PyMuPDF", "Pandas", "Matplotlib", "Pytest"),
        icon="ifce",
    ),
    ProjectSpec(
        slug="vendas-powerbi",
        index="04",
        category="COMMERCIAL BI & ETL",
        color="amber",
        title="Análise de Vendas — Power BI",
        subtitle="ETL em Python/Pandas + Dashboard Executivo de 3 páginas",
        desc_lines=(
            "Fluxo ponta a ponta de análise comercial: validação de schema",
            "e cálculo financeiro em Python alimentando modelagem analítica",
            "com Power Query e medidas DAX para tomada de decisão.",
        ),
        highlight="Receita, lucro, margem & ticket médio · Anti-Injection",
        tags=("Python", "Pandas", "Power BI", "DAX", "Power Query"),
        icon="powerbi",
    ),
)


def accent_tokens(t: Theme, color: str) -> tuple[str, str, str]:
    mapping = {
        "cyan": (t.cyan, t.cyan_soft, t.cyan_border),
        "violet": (t.violet, t.violet_soft, t.violet_border),
        "emerald": (t.emerald, t.emerald_soft, t.emerald_border),
        "amber": (t.amber, t.amber_soft, t.amber_border),
    }
    return mapping[color]


def est_mono_width(text: str, font_size: float) -> float:
    return len(text) * font_size * 0.62


def project_icon_svg(kind: str, color: str) -> str:
    if kind == "maestro":
        return (
            f'<rect x="9" y="10" width="8" height="8" rx="2" fill="none" stroke="{color}" stroke-width="1.7"/>'
            f'<rect x="25" y="10" width="8" height="8" rx="2" fill="none" stroke="{color}" stroke-width="1.7"/>'
            f'<rect x="17" y="25" width="8" height="8" rx="2" fill="{color}" opacity="0.25" stroke="{color}" stroke-width="1.7"/>'
            f'<path d="M17 14h8M13 18v3a4 4 0 0 0 4 4M29 18v3a4 4 0 0 1-4 4" fill="none" stroke="{color}" stroke-width="1.5" stroke-linecap="round"/>'
        )
    if kind == "radar":
        return (
            f'<circle cx="21" cy="21" r="11" fill="none" stroke="{color}" stroke-width="1.4" opacity="0.45"/>'
            f'<circle cx="21" cy="21" r="6.5" fill="none" stroke="{color}" stroke-width="1.5" opacity="0.8"/>'
            f'<line x1="21" y1="21" x2="29" y2="13" stroke="{color}" stroke-width="1.8" stroke-linecap="round"/>'
            f'<circle cx="21" cy="21" r="2.3" fill="{color}"/>'
        )
    if kind == "ifce":
        return (
            f'<path d="M13 10h11l5 5v17a2 2 0 0 1-2 2H13a2 2 0 0 1-2-2V12a2 2 0 0 1 2-2Z" fill="none" stroke="{color}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<path d="M24 10v5h5" fill="none" stroke="{color}" stroke-width="1.5" stroke-linejoin="round"/>'
            f'<line x1="15" y1="22" x2="25" y2="22" stroke="{color}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<line x1="15" y1="26.5" x2="21.5" y2="26.5" stroke="{color}" stroke-width="1.6" stroke-linecap="round"/>'
        )
    return (
        f'<rect x="10" y="23" width="4.5" height="9" rx="1.2" fill="{color}" opacity="0.55"/>'
        f'<rect x="17" y="18" width="4.5" height="14" rx="1.2" fill="{color}" opacity="0.8"/>'
        f'<rect x="24" y="12" width="4.5" height="20" rx="1.2" fill="{color}"/>'
        f'<path d="M11 17l7-4.5 6-2.5 5-3" fill="none" stroke="{color}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def build_project_card(t: Theme, p: ProjectSpec) -> str:
    accent, soft, border = accent_tokens(t, p.color)
    cat_label = f"{p.index} · {p.category}"
    cat_w = round(est_mono_width(cat_label, 10) + 18)

    desc_svg = "\n    ".join(
        f'<text x="24" y="{144 + i * 19}" font-family="{FONT_SANS}" font-size="13.2" fill="{t.text_secondary}">{escape(line)}</text>'
        for i, line in enumerate(p.desc_lines)
    )

    chips: list[str] = []
    cx = 24.0
    for tag in p.tags:
        w = round(est_mono_width(tag, 10.5) + 20)
        chips.append(
            f'<rect x="{cx:.1f}" y="228" width="{w}" height="25" rx="6" fill="{t.chip_bg}" stroke="{t.chip_border}" stroke-width="1"/>'
            f'<text x="{cx + 10:.1f}" y="244.2" font-family="{FONT_MONO}" font-size="10.5" font-weight="500" fill="{t.chip_text}">{escape(tag)}</text>'
        )
        cx += w + 7

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="560" height="274" viewBox="0 0 560 274" role="img" aria-label="{escape(p.title)} — {escape(p.subtitle)}">
  <defs>
    <clipPath id="card-{p.slug}">
      <rect x="0.5" y="0.5" width="559" height="273" rx="14"/>
    </clipPath>
    <radialGradient id="glow-{p.slug}" cx="92%" cy="8%" r="55%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="{t.glow_opacity}"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <g clip-path="url(#card-{p.slug})">
    <rect width="560" height="274" fill="{t.card_bg}"/>
    <rect width="560" height="274" fill="url(#glow-{p.slug})"/>
    <rect x="0" y="0" width="560" height="2.5" fill="{accent}" opacity="0.88"/>

    <rect x="24" y="20" width="{cat_w}" height="22" rx="6" fill="{soft}" stroke="{border}" stroke-width="1"/>
    <text x="34" y="34.5" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.4" fill="{accent}">{escape(cat_label)}</text>

    <rect x="384" y="20" width="120" height="22" rx="6" fill="{t.emerald_soft}" stroke="{t.emerald_border}" stroke-width="1"/>
    <circle cx="395" cy="31" r="3" fill="{t.emerald}"/>
    <text x="403" y="34.5" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" fill="{t.emerald}">CI · SECURITY.md</text>

    <rect x="512" y="20" width="24" height="22" rx="6" fill="{t.chip_bg}" stroke="{t.card_border}" stroke-width="1"/>
    <path d="M521 34l6-6m0 0h-4.5m4.5 0v4.5" fill="none" stroke="{t.text_secondary}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>

    <rect x="24" y="58" width="42" height="42" rx="11" fill="{soft}" stroke="{border}" stroke-width="1"/>
    <g transform="translate(24, 58)">
      {project_icon_svg(p.icon, accent)}
    </g>

    <text x="78" y="77" font-family="{FONT_SANS}" font-size="20" font-weight="700" letter-spacing="-0.3" fill="{t.text_primary}">{escape(p.title)}</text>
    <text x="78" y="96" font-family="{FONT_SANS}" font-size="12.5" font-weight="500" fill="{t.text_muted}">{escape(p.subtitle)}</text>

    {desc_svg}

    <rect x="24" y="196" width="3" height="18" rx="1.5" fill="{accent}"/>
    <text x="34" y="209" font-family="{FONT_MONO}" font-size="10.8" font-weight="500" fill="{t.text_primary}">{escape(p.highlight)}</text>

    {"".join(chips)}
  </g>

  <rect x="0.5" y="0.5" width="559" height="273" rx="14" fill="none" stroke="{t.card_border}" stroke-width="1"/>
</svg>
"""


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    violet_groups, cyan_groups, emerald_path = extract_portrait_paths(AVATAR_PATH)

    # Clean unused legacy SVGs from assets/
    for old_svg in ASSETS_DIR.glob("*.svg"):
        old_svg.unlink()

    for theme in (DARK, LIGHT):
        hero_path = ROOT_DIR / f"{theme.name}.svg"
        hero_svg = build_terminal_svg(theme, violet_groups, cyan_groups, emerald_path)
        hero_path.write_text(hero_svg, encoding="utf-8", newline="\n")
        print(f"Wrote {hero_path.name} ({len(hero_svg) / 1024:.1f} KB)")

        for proj in PROJECTS:
            card_path = ASSETS_DIR / f"project-{proj.slug}-{theme.name}.svg"
            card_path.write_text(build_project_card(theme, proj), encoding="utf-8", newline="\n")

    print(f"Generated dark.svg, light.svg, and {len(PROJECTS) * 2} project cards.")


if __name__ == "__main__":
    main()
