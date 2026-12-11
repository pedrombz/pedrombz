"""Generate cohesive Dark & Light SVG visual assets for pedrombz GitHub Profile.

Zero external dependencies (Python stdlib only). Produces GitHub-safe SVGs
without <foreignObject> or JavaScript, using subtle CSS animations and exact
pixel layout calculations.
"""

from __future__ import annotations

from dataclasses import dataclass
from html import escape
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT_DIR / "assets"

FONT_SANS = "'Inter', 'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', 'Cascadia Code', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


@dataclass(frozen=True)
class Theme:
    name: str
    bg: str
    surface: str
    surface_alt: str
    border: str
    border_subtle: str
    grid_dot: str
    text_primary: str
    text_secondary: str
    text_muted: str
    cyan: str
    cyan_soft: str
    cyan_border: str
    indigo: str
    indigo_soft: str
    indigo_border: str
    emerald: str
    emerald_soft: str
    emerald_border: str
    amber: str
    amber_soft: str
    amber_border: str
    chip_bg: str
    chip_border: str
    chip_text: str
    glow_opacity: str


DARK = Theme(
    name="dark",
    bg="#0D1117",
    surface="#111722",
    surface_alt="#161E2E",
    border="#233044",
    border_subtle="#1B2536",
    grid_dot="#253247",
    text_primary="#F1F5F9",
    text_secondary="#94A3B8",
    text_muted="#64748B",
    cyan="#38BDF8",
    cyan_soft="rgba(56, 189, 248, 0.12)",
    cyan_border="rgba(56, 189, 248, 0.32)",
    indigo="#818CF8",
    indigo_soft="rgba(129, 140, 248, 0.12)",
    indigo_border="rgba(129, 140, 248, 0.32)",
    emerald="#34D399",
    emerald_soft="rgba(52, 211, 153, 0.12)",
    emerald_border="rgba(52, 211, 153, 0.32)",
    amber="#FBBF24",
    amber_soft="rgba(251, 191, 36, 0.12)",
    amber_border="rgba(251, 191, 36, 0.32)",
    chip_bg="#162032",
    chip_border="#263449",
    chip_text="#CBD5E1",
    glow_opacity="0.20",
)

LIGHT = Theme(
    name="light",
    bg="#FFFFFF",
    surface="#F8FAFC",
    surface_alt="#FFFFFF",
    border="#DCE4EE",
    border_subtle="#E8EEF5",
    grid_dot="#CBD5E1",
    text_primary="#0F172A",
    text_secondary="#475569",
    text_muted="#64748B",
    cyan="#0284C7",
    cyan_soft="rgba(2, 132, 199, 0.09)",
    cyan_border="rgba(2, 132, 199, 0.28)",
    indigo="#4F46E5",
    indigo_soft="rgba(79, 70, 229, 0.09)",
    indigo_border="rgba(79, 70, 229, 0.28)",
    emerald="#059669",
    emerald_soft="rgba(5, 150, 105, 0.10)",
    emerald_border="rgba(5, 150, 105, 0.28)",
    amber="#D97706",
    amber_soft="rgba(217, 119, 6, 0.10)",
    amber_border="rgba(217, 119, 6, 0.28)",
    chip_bg="#FFFFFF",
    chip_border="#CBD5E1",
    chip_text="#334155",
    glow_opacity="0.11",
)

THEMES = (DARK, LIGHT)


def accent_tokens(t: Theme, color: str) -> tuple[str, str, str]:
    mapping = {
        "cyan": (t.cyan, t.cyan_soft, t.cyan_border),
        "indigo": (t.indigo, t.indigo_soft, t.indigo_border),
        "emerald": (t.emerald, t.emerald_soft, t.emerald_border),
        "amber": (t.amber, t.amber_soft, t.amber_border),
    }
    return mapping[color]


def est_mono_width(text: str, font_size: float) -> float:
    return len(text) * font_size * 0.62


def est_sans_width(text: str, font_size: float) -> float:
    narrow = sum(1 for c in text if c in "ilI1.,:;|! ")
    wide = sum(1 for c in text if c in "MWmw@#%&")
    regular = len(text) - narrow - wide
    return (narrow * 0.34 + wide * 0.78 + regular * 0.56) * font_size


def render_chips_row(
    t: Theme,
    chips: list[str],
    x_start: float,
    y: float,
    *,
    height: float = 26,
    font_size: float = 11,
    gap: float = 8,
    dot_color: str | None = None,
) -> str:
    parts: list[str] = []
    cx = x_start
    for label in chips:
        dot_space = 13 if dot_color else 0
        w = round(est_mono_width(label, font_size) + 20 + dot_space)
        parts.append(
            f'<rect x="{cx:.1f}" y="{y:.1f}" width="{w}" height="{height}" rx="6" '
            f'fill="{t.chip_bg}" stroke="{t.chip_border}" stroke-width="1"/>'
        )
        tx = cx + 10
        if dot_color:
            parts.append(
                f'<circle cx="{cx + 12:.1f}" cy="{y + height / 2:.1f}" r="3" fill="{dot_color}"/>'
            )
            tx = cx + 21
        parts.append(
            f'<text x="{tx:.1f}" y="{y + height / 2 + font_size * 0.35:.1f}" '
            f'font-family="{FONT_MONO}" font-size="{font_size}" font-weight="500" '
            f'fill="{t.chip_text}">{escape(label)}</text>'
        )
        cx += w + gap
    return "\n  ".join(parts)


# ---------------------------------------------------------------------------
# 1. HERO BANNER (1200 x 316)
# ---------------------------------------------------------------------------
def build_hero(t: Theme) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="316" viewBox="0 0 1200 316" role="img" aria-label="Pedro Davi Monteiro — Data Science, Data Engineering e Applied AI">
  <defs>
    <clipPath id="hero-clip">
      <rect x="0.5" y="0.5" width="1199" height="315" rx="16"/>
    </clipPath>
    <pattern id="hero-dots" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.15" fill="{t.grid_dot}" opacity="0.55"/>
    </pattern>
    <radialGradient id="glow-cyan" cx="16%" cy="12%" r="48%">
      <stop offset="0%" stop-color="{t.cyan}" stop-opacity="{t.glow_opacity}"/>
      <stop offset="100%" stop-color="{t.cyan}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow-indigo" cx="88%" cy="88%" r="46%">
      <stop offset="0%" stop-color="{t.indigo}" stop-opacity="{t.glow_opacity}"/>
      <stop offset="100%" stop-color="{t.indigo}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="top-bar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t.cyan}"/>
      <stop offset="50%" stop-color="{t.indigo}"/>
      <stop offset="100%" stop-color="{t.emerald}"/>
    </linearGradient>
    <linearGradient id="bar-grad" x1="0%" y1="100%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="{t.cyan}" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="{t.cyan}"/>
    </linearGradient>
    <style>
      .flow-line {{
        stroke-dasharray: 5 5;
        animation: flow 1.8s linear infinite;
      }}
      .pulse-dot {{
        animation: pulse 2.4s ease-in-out infinite;
      }}
      @keyframes flow {{
        from {{ stroke-dashoffset: 20; }}
        to {{ stroke-dashoffset: 0; }}
      }}
      @keyframes pulse {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.35; }}
      }}
      @media (prefers-reduced-motion: reduce) {{
        .flow-line, .pulse-dot {{ animation: none; }}
      }}
    </style>
  </defs>

  <g clip-path="url(#hero-clip)">
    <rect width="1200" height="316" fill="{t.surface}"/>
    <rect width="1200" height="316" fill="url(#hero-dots)"/>
    <rect width="1200" height="316" fill="url(#glow-cyan)"/>
    <rect width="1200" height="316" fill="url(#glow-indigo)"/>
    <rect x="0" y="0" width="1200" height="3" fill="url(#top-bar)"/>

    <!-- LEFT COLUMN: BRANDING & POSITIONING -->
    <!-- Eyebrow Pill -->
    <rect x="48" y="38" width="318" height="28" rx="14" fill="{t.surface_alt}" stroke="{t.border}" stroke-width="1"/>
    <circle cx="64" cy="52" r="4" fill="{t.emerald}" class="pulse-dot"/>
    <text x="77" y="56" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.1" fill="{t.text_secondary}">DATA ENGINEERING · APPLIED AI · BI</text>

    <!-- Main Name -->
    <text x="48" y="124" font-family="{FONT_SANS}" font-size="44" font-weight="700" letter-spacing="-1.1" fill="{t.text_primary}">Pedro Davi Monteiro</text>

    <!-- Value Proposition -->
    <text x="48" y="164" font-family="{FONT_SANS}" font-size="16.5" font-weight="400" fill="{t.text_secondary}">Transformando dados brutos em <tspan fill="{t.text_primary}" font-weight="600">pipelines confiáveis</tspan>,</text>
    <text x="48" y="190" font-family="{FONT_SANS}" font-size="16.5" font-weight="400" fill="{t.text_secondary}"><tspan fill="{t.text_primary}" font-weight="600">indicadores executivos</tspan> e <tspan fill="{t.text_primary}" font-weight="600">agentes de IA em produção</tspan>.</text>

    <!-- Metadata Pills -->
    <!-- Location -->
    <rect x="48" y="228" width="180" height="34" rx="8" fill="{t.surface_alt}" stroke="{t.border}" stroke-width="1"/>
    <path d="M67 240.5a4.5 4.5 0 0 1 9 0c0 3.3-4.5 8-4.5 8s-4.5-4.7-4.5-8Z" fill="none" stroke="{t.cyan}" stroke-width="1.5"/>
    <circle cx="71.5" cy="240.5" r="1.4" fill="{t.cyan}"/>
    <text x="84" y="249.5" font-family="{FONT_SANS}" font-size="12.5" font-weight="500" fill="{t.text_secondary}">Fortaleza, CE · Brasil</text>

    <!-- Degree -->
    <rect x="238" y="228" width="242" height="34" rx="8" fill="{t.surface_alt}" stroke="{t.border}" stroke-width="1"/>
    <path d="M253 243.5l8-3.8 8 3.8-8 3.8-8-3.8Zm2.8 2.4v3.4c0 1.4 2.3 2.5 5.2 2.5s5.2-1.1 5.2-2.5v-3.4" fill="none" stroke="{t.indigo}" stroke-width="1.4" stroke-linejoin="round"/>
    <text x="276" y="249.5" font-family="{FONT_SANS}" font-size="12.5" font-weight="500" fill="{t.text_secondary}">Graduando em Ciência de Dados</text>

    <!-- Focus -->
    <rect x="490" y="228" width="166" height="34" rx="8" fill="{t.surface_alt}" stroke="{t.border}" stroke-width="1"/>
    <path d="M509 238.5l6.5 2.4v4.6c0 3.8-2.7 6.7-6.5 8-3.8-1.3-6.5-4.2-6.5-8v-4.6l6.5-2.4Z" fill="none" stroke="{t.emerald}" stroke-width="1.4" stroke-linejoin="round"/>
    <path d="M506.3 245.5l1.9 1.9 3.8-3.8" fill="none" stroke="{t.emerald}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>
    <text x="524" y="249.5" font-family="{FONT_SANS}" font-size="12.5" font-weight="500" fill="{t.text_secondary}">Security by Design</text>

    <!-- RIGHT COLUMN: LIVE ARCHITECTURE SCHEMATIC -->
    <rect x="708" y="34" width="446" height="248" rx="14" fill="{t.surface_alt}" stroke="{t.border}" stroke-width="1"/>

    <!-- Panel Window Header -->
    <line x1="708" y1="68" x2="1154" y2="68" stroke="{t.border_subtle}" stroke-width="1"/>
    <circle cx="728" cy="51" r="4" fill="{t.border}"/>
    <circle cx="742" cy="51" r="4" fill="{t.border}"/>
    <circle cx="756" cy="51" r="4" fill="{t.border}"/>
    <text x="772" y="55" font-family="{FONT_MONO}" font-size="11" fill="{t.text_muted}">pedrombz // data-pipeline.arch</text>
    <rect x="1078" y="41" width="60" height="20" rx="10" fill="{t.emerald_soft}" stroke="{t.emerald_border}" stroke-width="1"/>
    <circle cx="1090" cy="51" r="3" fill="{t.emerald}" class="pulse-dot"/>
    <text x="1098" y="54.5" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" fill="{t.emerald}">READY</text>

    <!-- 3-Stage Pipeline Flow -->
    <!-- Node 1: INGEST -->
    <rect x="728" y="88" width="120" height="72" rx="10" fill="{t.surface}" stroke="{t.cyan_border}" stroke-width="1"/>
    <rect x="728" y="88" width="120" height="3" rx="1.5" fill="{t.cyan}"/>
    <text x="740" y="110" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t.cyan}">01 · INGEST</text>
    <text x="740" y="131" font-family="{FONT_SANS}" font-size="12" font-weight="600" fill="{t.text_primary}">Fontes</text>
    <text x="740" y="148" font-family="{FONT_MONO}" font-size="9.2" fill="{t.text_muted}">APIs · PDF · XLSX</text>

    <!-- Connector 1 -> 2 -->
    <line x1="848" y1="124" x2="871" y2="124" stroke="{t.cyan}" stroke-width="1.8" class="flow-line"/>
    <path d="M866 119.5l5.5 4.5-5.5 4.5" fill="none" stroke="{t.cyan}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>

    <!-- Node 2: ENGINE -->
    <rect x="871" y="88" width="120" height="72" rx="10" fill="{t.surface}" stroke="{t.indigo_border}" stroke-width="1"/>
    <rect x="871" y="88" width="120" height="3" rx="1.5" fill="{t.indigo}"/>
    <text x="883" y="110" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t.indigo}">02 · ENGINE</text>
    <text x="883" y="131" font-family="{FONT_SANS}" font-size="12" font-weight="600" fill="{t.text_primary}">ETL &amp; Qualidade</text>
    <text x="883" y="148" font-family="{FONT_MONO}" font-size="9.2" fill="{t.text_muted}">Python · SQL · WAL</text>

    <!-- Connector 2 -> 3 -->
    <line x1="991" y1="124" x2="1014" y2="124" stroke="{t.indigo}" stroke-width="1.8" class="flow-line"/>
    <path d="M1009 119.5l5.5 4.5-5.5 4.5" fill="none" stroke="{t.indigo}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>

    <!-- Node 3: OUTPUT -->
    <rect x="1014" y="88" width="120" height="72" rx="10" fill="{t.surface}" stroke="{t.emerald_border}" stroke-width="1"/>
    <rect x="1014" y="88" width="120" height="3" rx="1.5" fill="{t.emerald}"/>
    <text x="1026" y="110" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t.emerald}">03 · SERVE</text>
    <text x="1026" y="131" font-family="{FONT_SANS}" font-size="12" font-weight="600" fill="{t.text_primary}">BI &amp; Agentes</text>
    <text x="1026" y="148" font-family="{FONT_MONO}" font-size="9.2" fill="{t.text_muted}">Power BI · Gemini</text>

    <!-- Bottom Telemetry Readout Box -->
    <rect x="728" y="178" width="406" height="84" rx="10" fill="{t.surface}" stroke="{t.border_subtle}" stroke-width="1"/>

    <!-- Mini Analytical Bars -->
    <rect x="748" y="226" width="9" height="20" rx="2.5" fill="url(#bar-grad)"/>
    <rect x="762" y="216" width="9" height="30" rx="2.5" fill="url(#bar-grad)"/>
    <rect x="776" y="221" width="9" height="25" rx="2.5" fill="url(#bar-grad)"/>
    <rect x="790" y="206" width="9" height="40" rx="2.5" fill="{t.indigo}"/>
    <rect x="804" y="196" width="9" height="50" rx="2.5" fill="{t.emerald}"/>
    <line x1="744" y1="248" x2="818" y2="248" stroke="{t.border}" stroke-width="1"/>

    <!-- Spec Readout -->
    <line x1="836" y1="192" x2="836" y2="248" stroke="{t.border_subtle}" stroke-width="1"/>
    <text x="854" y="204" font-family="{FONT_MONO}" font-size="10.5" fill="{t.text_muted}">CORE</text>
    <text x="912" y="204" font-family="{FONT_MONO}" font-size="10.5" font-weight="500" fill="{t.text_primary}">Python · SQL · Pandas · Power BI</text>

    <text x="854" y="224" font-family="{FONT_MONO}" font-size="10.5" fill="{t.text_muted}">AI/OPS</text>
    <text x="912" y="224" font-family="{FONT_MONO}" font-size="10.5" font-weight="500" fill="{t.text_primary}">Gemini · LangGraph · Streamlit</text>

    <text x="854" y="244" font-family="{FONT_MONO}" font-size="10.5" fill="{t.text_muted}">QA/SEC</text>
    <text x="912" y="244" font-family="{FONT_MONO}" font-size="10.5" font-weight="500" fill="{t.emerald}">Pytest · Ruff · Mypy · CI/CD</text>
  </g>

  <rect x="0.5" y="0.5" width="1199" height="315" rx="16" fill="none" stroke="{t.border}" stroke-width="1"/>
</svg>
"""


# ---------------------------------------------------------------------------
# 2. ACTION BUTTONS (height 38)
# ---------------------------------------------------------------------------
def build_button(t: Theme, label: str, icon_svg: str, *, primary: bool = False) -> str:
    w = round(est_sans_width(label, 13) + 48)
    if primary:
        bg = t.cyan_soft
        stroke = t.cyan_border
        text_color = t.cyan
    else:
        bg = t.surface
        stroke = t.border
        text_color = t.text_primary

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="38" viewBox="0 0 {w} 38" role="img" aria-label="{escape(label)}">
  <rect x="0.5" y="0.5" width="{w - 1}" height="37" rx="10" fill="{bg}" stroke="{stroke}" stroke-width="1"/>
  {icon_svg}
  <text x="36" y="23.5" font-family="{FONT_SANS}" font-size="13" font-weight="600" fill="{text_color}">{escape(label)}</text>
</svg>
"""


# ---------------------------------------------------------------------------
# 3. THREE DOMAIN PILLARS — MODULAR RESPONSIVE CARDS (388 x 184 each)
# ---------------------------------------------------------------------------
def build_pillar_cards(t: Theme) -> dict[str, str]:
    pillars = [
        (
            "pillar-data",
            "01",
            "cyan",
            "Engenharia de Dados & ETL",
            "Orquestração modular em Python, SQL e SQLite",
            "WAL com validação de schema e logs auditáveis.",
            "Python · SQL · Airflow · SQLite WAL",
            lambda c: (
                f'<circle cx="11" cy="18" r="3" fill="none" stroke="{c}" stroke-width="1.7"/>'
                f'<circle cx="25" cy="11" r="3" fill="none" stroke="{c}" stroke-width="1.7"/>'
                f'<circle cx="25" cy="25" r="3" fill="none" stroke="{c}" stroke-width="1.7"/>'
                f'<path d="M14 16.7l8-4.2M14 19.3l8 4.2" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>'
            ),
        ),
        (
            "pillar-bi",
            "02",
            "amber",
            "BI & Ciência de Dados",
            "Modelagem analítica, estatística descritiva e",
            "dashboards executivos orientados à decisão.",
            "Power BI · DAX · Power Query · Pandas",
            lambda c: (
                f'<rect x="10" y="19" width="4" height="7" rx="1" fill="{c}"/>'
                f'<rect x="16" y="14" width="4" height="12" rx="1" fill="{c}"/>'
                f'<rect x="22" y="10" width="4" height="16" rx="1" fill="{c}"/>'
            ),
        ),
        (
            "pillar-ai",
            "03",
            "indigo",
            "IA Aplicada & Automação",
            "Agentes multiestágio, bots autônomos e APIs",
            "para eliminar gargalos operacionais reais.",
            "Gemini · LangGraph · FastAPI · Streamlit",
            lambda c: (
                f'<path d="M18 9l2.2 6.8L27 18l-6.8 2.2L18 27l-2.2-6.8L9 18l6.8-2.2L18 9Z" '
                f'fill="none" stroke="{c}" stroke-width="1.6" stroke-linejoin="round"/>'
            ),
        ),
    ]

    result: dict[str, str] = {}
    card_w = 388
    for slug, num, color_key, title, line1, line2, footer, icon_fn in pillars:
        accent, soft, border = accent_tokens(t, color_key)
        result[f"{slug}-{t.name}.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{card_w}" height="184" viewBox="0 0 {card_w} 184" role="img" aria-label="{escape(title)}">
  <rect x="0.5" y="0.5" width="{card_w - 1}" height="183" rx="14" fill="{t.surface}" stroke="{t.border}" stroke-width="1"/>
  <rect x="22" y="0.5" width="72" height="2.5" rx="1.25" fill="{accent}"/>

  <rect x="22" y="22" width="36" height="36" rx="10" fill="{soft}" stroke="{border}" stroke-width="1"/>
  <g transform="translate(22, 22)">
    {icon_fn(accent)}
  </g>
  <text x="{card_w - 22}" y="44" text-anchor="end" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{t.text_muted}">{num}</text>

  <text x="22" y="84" font-family="{FONT_SANS}" font-size="16.5" font-weight="700" fill="{t.text_primary}">{escape(title)}</text>
  <text x="22" y="108" font-family="{FONT_SANS}" font-size="13" fill="{t.text_secondary}">{escape(line1)}</text>
  <text x="22" y="127" font-family="{FONT_SANS}" font-size="13" fill="{t.text_secondary}">{escape(line2)}</text>

  <line x1="22" y1="146" x2="{card_w - 22}" y2="146" stroke="{t.border_subtle}" stroke-width="1"/>
  <text x="22" y="166" font-family="{FONT_MONO}" font-size="11" font-weight="500" fill="{accent}">{escape(footer)}</text>
</svg>
"""
    return result


# ---------------------------------------------------------------------------
# 4. PROJECT CARDS (560 x 272)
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
        color="indigo",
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
    # powerbi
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
    chips_svg = render_chips_row(t, list(p.tags), 24, 228, height=25, font_size=10.5, gap=7)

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
    <rect width="560" height="274" fill="{t.surface}"/>
    <rect width="560" height="274" fill="url(#glow-{p.slug})"/>
    <rect x="0" y="0" width="560" height="2.5" fill="{accent}" opacity="0.85"/>

    <!-- Top Category & Status Row -->
    <rect x="24" y="20" width="{cat_w}" height="22" rx="6" fill="{soft}" stroke="{border}" stroke-width="1"/>
    <text x="34" y="34.5" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.4" fill="{accent}">{escape(cat_label)}</text>

    <!-- CI + SECURITY pill -->
    <rect x="384" y="20" width="120" height="22" rx="6" fill="{t.emerald_soft}" stroke="{t.emerald_border}" stroke-width="1"/>
    <circle cx="395" cy="31" r="3" fill="{t.emerald}"/>
    <text x="403" y="34.5" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" fill="{t.emerald}">CI · SECURITY.md</text>

    <!-- External Arrow -->
    <rect x="512" y="20" width="24" height="22" rx="6" fill="{t.surface_alt}" stroke="{t.border}" stroke-width="1"/>
    <path d="M521 34l6-6m0 0h-4.5m4.5 0v4.5" fill="none" stroke="{t.text_secondary}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>

    <!-- Icon + Title Block -->
    <rect x="24" y="58" width="42" height="42" rx="11" fill="{soft}" stroke="{border}" stroke-width="1"/>
    <g transform="translate(24, 58)">
      {project_icon_svg(p.icon, accent)}
    </g>

    <text x="78" y="77" font-family="{FONT_SANS}" font-size="20" font-weight="700" letter-spacing="-0.3" fill="{t.text_primary}">{escape(p.title)}</text>
    <text x="78" y="96" font-family="{FONT_SANS}" font-size="12.5" font-weight="500" fill="{t.text_muted}">{escape(p.subtitle)}</text>

    <!-- Description -->
    {desc_svg}

    <!-- Engineering Highlight Strip -->
    <rect x="24" y="196" width="3" height="18" rx="1.5" fill="{accent}"/>
    <text x="34" y="209" font-family="{FONT_MONO}" font-size="10.8" font-weight="500" fill="{t.text_primary}">{escape(p.highlight)}</text>

    <!-- Tech Stack Chips -->
    {chips_svg}
  </g>

  <rect x="0.5" y="0.5" width="559" height="273" rx="14" fill="none" stroke="{t.border}" stroke-width="1"/>
</svg>
"""


# ---------------------------------------------------------------------------
# 5. STACK MATRIX — MODULAR RESPONSIVE CARDS (560 x 154 each)
# ---------------------------------------------------------------------------
def build_stack_cards(t: Theme) -> dict[str, str]:
    groups = [
        (
            "stack-data",
            "cyan",
            "Engenharia de Dados & Bancos",
            "Pipelines, modelagem relacional e persistência",
            ["Python", "SQL", "Pandas", "Apache Airflow", "SQLAlchemy"],
            ["PostgreSQL", "SQL Server", "SQLite WAL"],
        ),
        (
            "stack-ai",
            "indigo",
            "Ciência de Dados, IA & APIs",
            "Agentes generativos, análise estatística e serviços",
            ["Google Gemini", "LangGraph", "NumPy", "FastAPI"],
            ["Streamlit", "Pydantic v2", "Jupyter", "Kaggle"],
        ),
        (
            "stack-bi",
            "amber",
            "Business Intelligence & Visualização",
            "Indicadores gerenciais, DAX e storytelling visual",
            ["Power BI", "DAX", "Power Query", "Matplotlib"],
            ["DBeaver", "Modelagem Analítica", "KPIs Executivos"],
        ),
        (
            "stack-devops",
            "emerald",
            "Qualidade, DevOps & Segurança",
            "Automação de testes, tipagem e conformidade",
            ["Git", "GitHub Actions", "Docker", "Pytest", "Ruff"],
            ["Mypy", "Dependabot", "LGPD & Security by Design"],
        ),
    ]

    result: dict[str, str] = {}
    panel_w = 560
    panel_h = 154

    for slug, color_key, title, subtitle, row1, row2 in groups:
        accent, _, _ = accent_tokens(t, color_key)
        r1 = render_chips_row(t, row1, 22, 74, height=27, font_size=11, gap=8, dot_color=accent)
        r2 = render_chips_row(t, row2, 22, 109, height=27, font_size=11, gap=8, dot_color=accent)
        result[f"{slug}-{t.name}.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{panel_w}" height="{panel_h}" viewBox="0 0 {panel_w} {panel_h}" role="img" aria-label="{escape(title)}">
  <rect x="0.5" y="0.5" width="{panel_w - 1}" height="{panel_h - 1}" rx="14" fill="{t.surface}" stroke="{t.border}" stroke-width="1"/>
  <circle cx="29" cy="30" r="4.5" fill="{accent}"/>
  <text x="42" y="34.5" font-family="{FONT_SANS}" font-size="15.5" font-weight="700" fill="{t.text_primary}">{escape(title)}</text>
  <text x="42" y="54" font-family="{FONT_SANS}" font-size="12" fill="{t.text_muted}">{escape(subtitle)}</text>
  {r1}
  {r2}
</svg>
"""
    return result


# ---------------------------------------------------------------------------
# 6. ENGINEERING PRINCIPLES FOOTER (1200 x 124)
# ---------------------------------------------------------------------------
def build_footer(t: Theme) -> str:
    tenets = [
        ("01", "cyan", "Código Testável", "Pytest, unittest & CI em cada push"),
        ("02", "indigo", "Contratos Claros", "Tipagem com Mypy & Pydantic v2"),
        ("03", "emerald", "Segurança por Design", "LGPD, anti-SSRF & anti-injection"),
        ("04", "amber", "Observabilidade Real", "Logs estruturados, alertas & WAL"),
    ]
    col_w = 282
    cols: list[str] = []
    for idx, (num, color_key, title, desc) in enumerate(tenets):
        x = 36 + idx * col_w
        accent, _, _ = accent_tokens(t, color_key)
        divider = (
            f'<line x1="{x - 16}" y1="24" x2="{x - 16}" y2="72" stroke="{t.border_subtle}" stroke-width="1"/>'
            if idx > 0
            else ""
        )
        cols.append(
            f"""    {divider}
    <text x="{x}" y="38" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="{accent}">{num} //</text>
    <text x="{x + 40}" y="38" font-family="{FONT_SANS}" font-size="13.5" font-weight="700" fill="{t.text_primary}">{escape(title)}</text>
    <text x="{x}" y="60" font-family="{FONT_SANS}" font-size="12" fill="{t.text_secondary}">{escape(desc)}</text>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="124" viewBox="0 0 1200 124" role="img" aria-label="Princípios de engenharia de Pedro Davi Monteiro">
  <defs>
    <clipPath id="footer-clip">
      <rect x="0.5" y="0.5" width="1199" height="123" rx="14"/>
    </clipPath>
    <linearGradient id="footer-bar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t.cyan}"/>
      <stop offset="35%" stop-color="{t.indigo}"/>
      <stop offset="70%" stop-color="{t.emerald}"/>
      <stop offset="100%" stop-color="{t.amber}"/>
    </linearGradient>
  </defs>

  <g clip-path="url(#footer-clip)">
    <rect width="1200" height="124" fill="{t.surface}"/>
    <rect x="0" y="0" width="1200" height="2" fill="url(#footer-bar)"/>
{chr(10).join(cols)}
    <line x1="36" y1="84" x2="1164" y2="84" stroke="{t.border_subtle}" stroke-width="1"/>
    <text x="600" y="106" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1.4" fill="{t.text_muted}">PEDRO DAVI MONTEIRO · FORTALEZA, CE · DADOS, ENGENHARIA &amp; IA APLICADA</text>
  </g>

  <rect x="0.5" y="0.5" width="1199" height="123" rx="14" fill="none" stroke="{t.border}" stroke-width="1"/>
</svg>
"""


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    generated: list[Path] = []

    for theme in THEMES:
        outputs: dict[str, str] = {
            f"hero-{theme.name}.svg": build_hero(theme),
            f"footer-{theme.name}.svg": build_footer(theme),
            f"btn-email-{theme.name}.svg": build_button(
                theme,
                "Entrar em contato",
                f'<rect x="13" y="13" width="16" height="12" rx="2.5" fill="none" stroke="{theme.cyan}" stroke-width="1.6"/>'
                f'<path d="M14.5 14.8l6.5 4.8 6.5-4.8" fill="none" stroke="{theme.cyan}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>',
                primary=True,
            ),
            f"btn-repos-{theme.name}.svg": build_button(
                theme,
                "Repositórios públicos",
                f'<path d="M15 12h10a2 2 0 0 1 2 2v12l-4-2.5L19 26l-4-2.5V12Z" fill="none" stroke="{theme.text_secondary}" stroke-width="1.5" stroke-linejoin="round"/>',
                primary=False,
            ),
            f"btn-projects-{theme.name}.svg": build_button(
                theme,
                "Projetos em destaque",
                f'<path d="M21 12v13m0 0l-4.5-4.5M21 25l4.5-4.5" fill="none" stroke="{theme.indigo}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',
                primary=False,
            ),
        }

        outputs.update(build_pillar_cards(theme))
        outputs.update(build_stack_cards(theme))

        for proj in PROJECTS:
            outputs[f"project-{proj.slug}-{theme.name}.svg"] = build_project_card(theme, proj)

        for filename, content in outputs.items():
            path = ASSETS_DIR / filename
            path.write_text(content, encoding="utf-8", newline="\n")
            generated.append(path)

    print(f"Generated {len(generated)} SVG assets in {ASSETS_DIR}")


if __name__ == "__main__":
    main()
