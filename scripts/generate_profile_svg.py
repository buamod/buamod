#!/usr/bin/env python3
"""Generate Camo-safe animated SVG assets for the buamod GitHub profile README.

Design guarantees (critical for GitHub's camo image proxy):
- NO CSS @keyframes / <style> animations. Pure SMIL (<animate>, <animateTransform>) only.
- Static SVG attributes hold the finished visible state (degrades gracefully if paused/blocked).
- Discrete stepped Matrix rain jumps (cheap repaint, film-authentic cadence).
- Dark and light theme variants for <picture> auto-switching.
- Ascending SVG numerical values (0..N) with begin="0.01s" to survive paused timelines.
"""

from __future__ import annotations

import json
import math
import random
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
DATA_CONTRIB = ROOT / "data" / "contributions.json"

KATAKANA = "ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝ"
ASCII = "012345789Z:+=*<>#$%"


def esc(text: str) -> str:
    return escape(str(text), {'"': "&quot;", "'": "&apos;"})


def build_hero_svg(theme: str = "dark") -> str:
    dark = theme == "dark"
    W, H = 800, 224
    bg = "#040905" if dark else "#f4fbf6"
    border = "#1a5430" if dark else "#96d6b0"
    chrome_bg = "#09140d" if dark else "#e5f4eb"
    chrome_line = "#174a2b" if dark else "#b7dfc8"
    title_primary = "#e9fff0" if dark else "#0a3d20"
    title_accent = "#00ff48" if dark else "#0b8f3a"
    subtitle = "#9bd8ae" if dark else "#1e5c3a"
    muted = "#5d9c74" if dark else "#3e7a58"
    dim_rain_1 = "#0a5c24" if dark else "#8fd9ad"
    dim_rain_2 = "#118736" if dark else "#64c48b"
    bright_rain = "#00ff48" if dark else "#0e9c40"
    white_rain = "#ddffe7" if dark else "#0b6e2f"

    rng = random.Random(20261224)

    # 4 discrete frame steps for stepped Matrix digital rain (looping via an infinite discrete timeline)
    # Each column moves 1 of 4 discrete steps across 4 SMIL keyframes, staggered by delay.
    rain_cols = []
    col_w = 15
    n_cols = W // col_w
    step_ys = ["-40;0", "0;40", "40;80", "80;120"]

    for c in range(n_cols):
        if c % 2 == 1 and rng.random() < 0.35:
            continue  # subtle variation in column density
        x = c * col_w + 4
        # 5-7 glyphs per column
        glyph_count = rng.randint(5, 7)
        col_depth = rng.choice([0.38, 0.55, 0.78, 1.0])
        base_color = white_rain if col_depth >= 0.95 else (bright_rain if col_depth >= 0.7 else (dim_rain_2 if col_depth >= 0.5 else dim_rain_1))
        base_opacity = f"{0.34 + 0.46 * col_depth:.2f}" if dark else f"{0.22 + 0.32 * col_depth:.2f}"
        dur = rng.choice([5.2, 6.8, 8.4])
        begin = f"-{rng.uniform(0.1, dur - 0.2):.2f}s"
        for g in range(glyph_count):
            ch = esc(rng.choice(KATAKANA + ASCII))
            y0 = 14 + g * 14
            alpha = max(0.14, float(base_opacity) * (1.0 - g * 0.115))
            # Stepped discrete transform: cycles through 40px jumps smoothly across bottom wrap
            rain_cols.append(
                f'<text x="{x}" y="{y0}" fill="{base_color}" fill-opacity="{alpha:.2f}" '
                f'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="11">'
                f'{ch}'
                f'<animateTransform attributeName="transform" type="translate" '
                f'values="0 0; 0 28; 0 56; 0 84; 0 112; 0 140" '
                f'calcMode="discrete" dur="{dur:.1f}s" begin="{begin}" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values="1;1;0.9;0.7;0.5;0.1" '
                f'calcMode="discrete" dur="{dur:.1f}s" begin="{begin}" repeatCount="indefinite"/>'
                f'</text>'
            )

    # Subtle horizontal scanlines
    scanlines = []
    for sy in range(26, H, 4):
        scanlines.append(
            f'<line x1="0" y1="{sy}" x2="{W}" y2="{sy}" stroke="#000000" stroke-opacity="{0.22 if dark else 0.04}" stroke-width="1"/>'
        )

    rain_block = "\n    ".join(rain_cols)
    scan_block = "\n    ".join(scanlines)

    # Subtle ASCII identity badge line + pulsing status dot + blinking prompt cursor
    tag_badge_1 = "SILICON · LOCAL AI · VERIFIED STATE"
    prompt_lines = [
        "&gt; local AI hardware &amp; Core ML verification (Apple Silicon / NPUs)",
        "&gt; deterministic security &amp; native macOS systems in Rust · Swift · TS",
        "&gt; planned ≠ measured ≠ observed — verify every claim",
    ]
    n_lines = len(prompt_lines)
    # Typewriter clip path: steps through 3 lines on a 10.5s loop
    # Using SMIL <set> inside <g> is clean and reliable; also keep first line visible statically so paused state looks full.
    line_elems = []
    for idx, line_text in enumerate(prompt_lines):
        if idx == 0:
            line_elems.append(
                f'<text x="96" y="128" fill="{subtitle}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="12" opacity="1">'
                f'{line_text}'
                f'<animate attributeName="opacity" values="1;1;0;0;0;0;1" keyTimes="0;0.28;0.34;0.62;0.95;0.99;1" dur="10.5s" begin="0.01s" repeatCount="indefinite"/>'
                f'</text>'
            )
        elif idx == 1:
            line_elems.append(
                f'<text x="96" y="128" fill="{subtitle}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="12" opacity="0">'
                f'{line_text}'
                f'<animate attributeName="opacity" values="0;0;1;1;0;0;0" keyTimes="0;0.28;0.34;0.62;0.68;0.99;1" dur="10.5s" begin="0.01s" repeatCount="indefinite"/>'
                f'</text>'
            )
        else:
            line_elems.append(
                f'<text x="96" y="128" fill="{subtitle}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="12" opacity="0">'
                f'{line_text}'
                f'<animate attributeName="opacity" values="0;0;0;0;1;1;0" keyTimes="0;0.62;0.68;0.68;0.95;0.99;1" dur="10.5s" begin="0.01s" repeatCount="indefinite"/>'
                f'</text>'
            )
    lines_block = "\n    ".join(line_elems)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Ibrahim Buamod — buamod">
  <defs>
    <clipPath id="rainClip">
      <rect x="0" y="26" width="{W}" height="{H - 26}" rx="0"/>
    </clipPath>
    <radialGradient id="centerGlow" cx="42%" cy="56%" r="52%">
      <stop offset="0%" stop-color="{('#021407' if dark else '#dff7e8')}" stop-opacity="{0.86 if dark else 0.92}"/>
      <stop offset="100%" stop-color="{('#040905' if dark else '#f4fbf6')}" stop-opacity="1"/>
    </radialGradient>
    <linearGradient id="titleGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{title_primary}"/>
      <stop offset="68%" stop-color="{title_primary}"/>
      <stop offset="100%" stop-color="{title_accent}"/>
    </linearGradient>
  </defs>

  <!-- Background -->
  <rect width="{W}" height="{H}" rx="12" fill="{bg}"/>

  <!-- Full-width Matrix Digital Rain (stepped discrete SMIL) -->
  <g clip-path="url(#rainClip)">
    {rain_block}
  </g>

  <!-- Soft center readability vignette -->
  <rect x="0" y="26" width="{W}" height="{H - 26}" fill="url(#centerGlow)"/>

  <!-- Terminal window top bar -->
  <path d="M12 0 H{W - 12} Q{W} 0 {W} 12 V26 H0 V12 Q0 0 12 0 Z" fill="{chrome_bg}"/>
  <line x1="0" y1="26" x2="{W}" y2="26" stroke="{chrome_line}" stroke-width="1"/>
  <circle cx="18" cy="13" r="4.5" fill="#ff5f56"/>
  <circle cx="34" cy="13" r="4.5" fill="#ffbd2e"/>
  <circle cx="50" cy="13" r="4.5" fill="#27c93f"/>
  <text x="{W // 2}" y="17" text-anchor="middle" fill="{muted}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="11">matrix://buamod — silicon &amp; state verification</text>

  <!-- CRT scanlines -->
  <g clip-path="url(#rainClip)">
    {scan_block}
  </g>

  <!-- Main Title Block -->
  <rect x="66" y="42" width="668" height="136" rx="10" fill="{bg}" fill-opacity="{0.74 if dark else 0.84}" stroke="{border}" stroke-width="1.2"/>

  <!-- Corner brackets -->
  <g stroke="{title_accent}" stroke-width="2" fill="none" stroke-linecap="square">
    <path d="M76 56 V52 H82"/>
    <path d="M724 52 H718 V56" transform="translate(0 0)"/>
    <path d="M76 164 V168 H82"/>
    <path d="M724 168 H718 V164"/>
  </g>

  <!-- Live telemetry badge -->
  <g transform="translate(628, 57)">
    <circle cx="0" cy="0" r="3.5" fill="{title_accent}">
      <animate attributeName="opacity" values="1;0.25;1" dur="1.8s" begin="0.01s" repeatCount="indefinite"/>
    </circle>
    <text x="9" y="4" fill="{title_accent}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="10" font-weight="700">LIVE // VERIFIED</text>
  </g>

  <!-- Name & handle -->
  <text x="94" y="96" fill="url(#titleGrad)" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="36" font-weight="800" letter-spacing="1">IBRAHIM BUAMOD</text>
  <text x="96" y="110" fill="{muted}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="11.5">@buamod · {tag_badge_1}</text>

  <!-- Rotating typewriter subtitle (pure SMIL, static first line visible if paused) -->
  <clipPath id="subClip"><rect x="92" y="114" width="632" height="20"/></clipPath>
  <g clip-path="url(#subClip)">
    {lines_block}
  </g>

  <!-- Bottom compact pills -->
  <g font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="10.5">
    <rect x="94" y="148" width="112" height="19" rx="4" fill="{title_accent}" fill-opacity="0.14" stroke="{title_accent}" stroke-opacity="0.45"/>
    <text x="150" y="161" text-anchor="middle" fill="{title_accent}" font-weight="700">RUST · SWIFT · TS</text>

    <rect x="216" y="148" width="158" height="19" rx="4" fill="{title_accent}" fill-opacity="0.10" stroke="{border}" stroke-opacity="0.7"/>
    <text x="295" y="161" text-anchor="middle" fill="{subtitle}">APPLE ANE · COREML · NPU</text>

    <rect x="384" y="148" width="166" height="19" rx="4" fill="{title_accent}" fill-opacity="0.10" stroke="{border}" stroke-opacity="0.7"/>
    <text x="467" y="161" text-anchor="middle" fill="{subtitle}">DETERMINISTIC VERIFICATION</text>
  </g>

  <!-- Outer frame -->
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="none" stroke="{border}" stroke-width="2"/>
</svg>
'''
    return svg


def build_neofetch_svg(theme: str = "dark") -> str:
    dark = theme == "dark"
    W, H = 390, 280
    bg = "#060c08" if dark else "#f5fbf7"
    border = "#1b5732" if dark else "#96d6b0"
    chrome_bg = "#0b1710" if dark else "#e6f5ec"
    chrome_line = "#19502c" if dark else "#b7dfc8"
    green = "#00ff48" if dark else "#0b8f3a"
    green_soft = "#7ce69c" if dark else "#1d6b40"
    text_main = "#dffce8" if dark else "#0d3b21"
    text_muted = "#6ba883" if dark else "#407b5c"
    key_col = "#00ff48" if dark else "#0c8b3a"
    cursor_col = "#00ff48" if dark else "#0b8f3a"

    rows = [
        ("OS", "macOS · Apple M4 Max"),
        ("Shell", "zsh · tmux · neovim"),
        ("Stack", "Rust · Swift 6 · TS"),
        ("Focus", "Local AI · CoreML · NPU"),
        ("Proof", "FastViT: 0.35ms ANE"),
        ("Suite", "npulab · agentproof · sijil"),
        ("Web", "github.com/buamod"),
    ]

    row_elems = []
    for i, (k, v) in enumerate(rows):
        y = 76 + i * 24
        # Static state = fully visible, opacity 1
        row_elems.append(
            f'<text x="110" y="{y}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="11">'
            f'<tspan fill="{key_col}" font-weight="700">{esc(k)}</tspan>'
            f'<tspan fill="{text_muted}"> : </tspan>'
            f'<tspan fill="{text_main}">{esc(v)}</tspan>'
            f'</text>'
        )

    # Tiny ASCII amber-green portrait/blocks representing buamod
    if dark:
        logo_primary = "#00ff48"
        logo_secondary = "#0f7a35"
        logo_bg = "#0a1e11"
    else:
        logo_primary = "#0c8b3a"
        logo_secondary = "#82d4a2"
        logo_bg = "#dcf5e5"

    rows_block = "\n    ".join(row_elems)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="buamod neofetch terminal info card">
  <defs>
    <linearGradient id="nfAccent" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{green}"/>
      <stop offset="100%" stop-color="#18c964"/>
    </linearGradient>
  </defs>

  <rect width="{W}" height="{H}" rx="10" fill="{bg}"/>

  <!-- Top macOS terminal bar -->
  <path d="M10 0 H{W - 10} Q{W} 0 {W} 10 V26 H0 V10 Q0 0 10 0 Z" fill="{chrome_bg}"/>
  <line x1="0" y1="26" x2="{W}" y2="26" stroke="{chrome_line}" stroke-width="1"/>
  <circle cx="16" cy="13" r="4.5" fill="#ff5f56"/>
  <circle cx="31" cy="13" r="4.5" fill="#ffbd2e"/>
  <circle cx="46" cy="13" r="4.5" fill="#27c93f"/>
  <text x="{W // 2}" y="17" text-anchor="middle" fill="{text_muted}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="10.5">buamod@m4-max: ~/npulab</text>

  <!-- Command line -->
  <text x="18" y="46" fill="{green_soft}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="11.5">
    <tspan fill="{green}" font-weight="700">$</tspan> neofetch --verified
  </text>

  <!-- Left identity card / logo mark -->
  <g transform="translate(20, 60)">
    <rect width="76" height="76" rx="8" fill="{logo_bg}" stroke="{green}" stroke-width="1.3"/>
    <!-- Stylized NPU chip / Matrix IB monogram -->
    <rect x="18" y="18" width="40" height="40" rx="4" fill="none" stroke="{logo_primary}" stroke-width="2"/>
    <rect x="26" y="26" width="24" height="24" rx="2" fill="{logo_primary}" fill-opacity="0.22"/>
    <text x="38" y="43" text-anchor="middle" fill="{logo_primary}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="15" font-weight="800">IB</text>
    <!-- Chip pins -->
    <g stroke="{green_soft}" stroke-width="1.6">
      <line x1="24" y1="10" x2="24" y2="18"/><line x1="32" y1="10" x2="32" y2="18"/>
      <line x1="40" y1="10" x2="40" y2="18"/><line x1="48" y1="10" x2="48" y2="18"/>
      <line x1="24" y1="58" x2="24" y2="66"/><line x1="32" y1="58" x2="32" y2="66"/>
      <line x1="40" y1="58" x2="40" y2="66"/><line x1="48" y1="58" x2="48" y2="66"/>
      <line x1="10" y1="28" x2="18" y2="28"/><line x1="10" y1="38" x2="18" y2="38"/>
      <line x1="10" y1="48" x2="18" y2="48"/><line x1="58" y1="28" x2="66" y2="28"/>
      <line x1="58" y1="38" x2="66" y2="38"/><line x1="58" y1="48" x2="66" y2="48"/>
    </g>
  </g>

  <!-- Color swatches row under logo -->
  <g transform="translate(22, 148)">
    <rect x="0" y="0" width="9" height="9" rx="2" fill="#00ff48"/>
    <rect x="12" y="0" width="9" height="9" rx="2" fill="#18c964"/>
    <rect x="24" y="0" width="9" height="9" rx="2" fill="#0b8f3a"/>
    <rect x="36" y="0" width="9" height="9" rx="2" fill="#14522b"/>
    <rect x="48" y="0" width="9" height="9" rx="2" fill="#0a2612"/>
    <rect x="60" y="0" width="9" height="9" rx="2" fill="{text_muted}"/>
  </g>
  <text x="22" y="170" fill="{text_muted}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="8.5">M4 MAX · 38T NPU</text>

  <!-- Telemetry rows -->
  <g>
    {rows_block}
  </g>

  <!-- Prompt + blinking block cursor -->
  <text x="18" y="256" fill="{green_soft}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="11.5">
    <tspan fill="{green}" font-weight="700">$</tspan> <tspan>cat ~/.mission</tspan>
  </text>
  <rect x="176" y="245" width="8" height="13" fill="{cursor_col}">
    <animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;0.48;0.5;0.98;1" dur="1.2s" begin="0.01s" repeatCount="indefinite"/>
  </rect>

  <!-- Outer frame -->
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="10" fill="none" stroke="{border}" stroke-width="1.8"/>
</svg>
'''
    return svg


def build_contrib_svg(theme: str = "dark") -> str:
    dark = theme == "dark"
    data = json.loads(DATA_CONTRIB.read_text(encoding="utf-8"))
    days: list[dict] = data.get("days", [])
    total = data.get("total", 0)
    streak = data.get("longest_streak", 0)
    best_day = data.get("best_day", {})

    # Take the last ~365 days aligned into columns (weeks) of 7 rows (Sun..Sat)
    # Group by week starting Sunday based on ISO date
    # For simplicity, chunk into columns of 7 consecutive days from the first day (which is Sunday in GitHub calendar)
    recent = days[-371:] if len(days) > 371 else days
    weeks: list[list[dict]] = []
    for i in range(0, len(recent), 7):
        chunk = recent[i : i + 7]
        if len(chunk) < 7:
            chunk = chunk + [{"date": "", "count": 0, "level": 0}] * (7 - len(chunk))
        weeks.append(chunk)

    W, H = 800, 224
    bg = "#040a06" if dark else "#f5fbf7"
    border = "#1b5631" if dark else "#92d3ac"
    chrome_bg = "#08140d" if dark else "#e4f4ea"
    chrome_line = "#18502c" if dark else "#b5dec6"
    title_col = "#00ff48" if dark else "#0b8f3a"
    text_main = "#defce7" if dark else "#0e3d22"
    text_muted = "#6aa87f" if dark else "#437d5e"

    # Green palette (Matrix phosphor progression)
    if dark:
        cell_colors = {0: "#0c1f13", 1: "#115c2a", 2: "#128f3e", 3: "#08c94b", 4: "#00ff48"}
        cell_stroke = "#133d22"
        glowCell = "#00ff48"
    else:
        cell_colors = {0: "#e2f3e8", 1: "#a5e5bc", 2: "#64cf8d", 3: "#22b35b", 4: "#0b8f3a"}
        cell_stroke = "#b9e3ca"
        glowCell = "#0b8f3a"

    grid_top = 62
    cell = 10
    gap = 3
    pitch = cell + gap
    n_weeks = len(weeks)
    grid_w = n_weeks * pitch - gap
    grid_left = max(26, (W - grid_w) // 2)

    # Build months labels
    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    month_labels = []
    last_month = -1
    for wi, wk in enumerate(weeks):
        first_valid = next((d["date"] for d in wk if d["date"]), "")
        if not first_valid:
            continue
        m = int(first_valid.split("-")[1]) - 1
        if m != last_month:
            last_month = m
            mx = grid_left + wi * pitch
            if mx < grid_left + grid_w - 18:
                month_labels.append(
                    f'<text x="{mx}" y="{grid_top - 7}" fill="{text_muted}" '
                    f'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="9">{month_names[m]}</text>'
                )

    # Build cells
    cells = []
    hot_cells = []
    rng = random.Random(42)
    for wi, wk in enumerate(weeks):
        for di, day in enumerate(wk):
            if not day["date"]:
                continue
            x = grid_left + wi * pitch
            y = grid_top + di * pitch
            lvl = max(0, min(4, int(day.get("level", 0))))
            col = cell_colors[lvl]
            title = f'{day["date"]}: {day["count"]} contribution{"s" if day["count"] != 1 else ""}'
            # Subtle scan-beam reveal wave on load (static = full opacity 1; FLASH pulse only on hot cells)
            cells.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2.5" fill="{col}" '
                f'stroke="{cell_stroke}" stroke-width="0.6"><title>{esc(title)}</title></rect>'
            )
            if lvl >= 3:
                hot_cells.append((x, y, lvl))

    # Deterministic twinkling star glints on a subset of active cells (pure SMIL opacity pulse, static=1)
    glints = []
    for (gx, gy, lvl) in hot_cells[:: max(1, len(hot_cells) // 26)] if hot_cells else []:
        dur = rng.choice(["3.2s", "4.4s", "5.8s"])
        begin = f"{rng.uniform(0.05, 2.5):.2f}s"
        glints.append(
            f'<circle cx="{gx + cell / 2:.1f}" cy="{gy + cell / 2:.1f}" r="2.5" fill="{("#ffffff" if dark else "#065c25")}" opacity="0.9">'
            f'<animate attributeName="opacity" values="0.95;0.15;0.95;0.95" keyTimes="0;0.2;0.45;1" dur="{dur}" begin="{begin}" repeatCount="indefinite"/>'
            f'</circle>'
        )

    # Matrix Rain background inside a clip rectangle behind the grid + margins
    rng_rain = random.Random(99)
    rain_kana = []
    if dark:
        rain_colors = ["#0a4e21", "#0f782f", "#00d93f"]
    else:
        rain_colors = ["#b5e6c8", "#7ed3a0", "#2bb55f"]
    col_step = 20
    for c in range(0, (W - 40) // col_step):
        cx = 20 + c * col_step
        col_col = rng_rain.choice(rain_colors)
        dur = rng_rain.choice(["4.8s", "6.2s", "7.6s"])
        begin = f"-{rng_rain.uniform(0.1, dur[:-1].__float__() - 0.1):.2f}s" if False else f"-{rng_rain.uniform(0.2, 4.5):.2f}s"
        for k in range(2):
            ch = esc(rng_rain.choice(KATAKANA[:24] + "01Z*+="))
            rain_kana.append(
                f'<text x="{cx}" y="{40 + k * 18}" fill="{col_col}" fill-opacity="{0.24 if dark else 0.18}" '
                f'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="10">{ch}'
                f'<animateTransform attributeName="transform" type="translate" values="0 0; 0 32; 0 64; 0 96; 0 128; 0 160" '
                f'calcMode="discrete" dur="{dur}" begin="{begin}" repeatCount="indefinite"/>'
                f'</text>'
            )

    # Radar green scan beam sweeping horizontally across the grid every 7s (pure SMIL)
    scan_y = grid_top - 2
    scan_h = 7 * pitch + 2

    months_block = "\n    ".join(month_labels)
    cells_block = "\n    ".join(cells)
    glints_block = "\n    ".join(glints)
    rain_block = "\n    ".join(rain_kana)

    # Legend boxes at top right above month labels
    legend_items = []
    for lvl in range(5):
        lx = W - 178 + lvl * 15
        ly = 16
        legend_items.append(
            f'<rect x="{lx}" y="{ly}" width="10" height="10" rx="2" fill="{cell_colors[lvl]}" stroke="{cell_stroke}" stroke-width="0.6"/>'
        )
    legend_block = "\n    ".join(legend_items)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Animated Matrix contribution heatmap for {total} contributions">
  <defs>
    <clipPath id="gridClip">
      <rect x="{grid_left - 4}" y="{grid_top - 2}" width="{grid_w + 8}" height="{scan_h + 2}" rx="5"/>
    </clipPath>
    <linearGradient id="beamGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{title_col}" stop-opacity="0"/>
      <stop offset="55%" stop-color="{title_col}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="{title_col}" stop-opacity="0"/>
    </linearGradient>
    <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="1.8" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>

  <rect width="{W}" height="{H}" rx="10" fill="{bg}"/>

  <!-- Terminal chrome -->
  <path d="M10 0 H{W - 10} Q{W} 0 {W} 10 V26 H0 V10 Q0 0 10 0 Z" fill="{chrome_bg}"/>
  <line x1="0" y1="26" x2="{W}" y2="26" stroke="{chrome_line}" stroke-width="1"/>
  <circle cx="16" cy="13" r="4.5" fill="#ff5f56"/>
  <circle cx="31" cy="13" r="4.5" fill="#ffbd2e"/>
  <circle cx="46" cy="13" r="4.5" fill="#27c93f"/>
  <text x="176" y="17" fill="{text_muted}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="10">contribution-matrix://buamod — synced daily via GitHub Actions</text>

  <!-- Background discrete Matrix rain behind grid -->
  <clipPath id="innerArtClip"><rect x="18" y="32" width="{W - 36}" height="{H - 64}" rx="6"/></clipPath>
  <g clip-path="url(#innerArtClip)">
    {rain_block}
  </g>

  <!-- Month labels -->
  <g>
    {months_block}
  </g>

  <!-- Contribution cells -->
  <g clip-path="url(#gridClip)">
    {cells_block}
    <g filter="url(#softGlow)">
      {glints_block}
    </g>
    <!-- Sweeping phosphor radar scan beam -->
    <rect x="0" y="{scan_y}" width="28" height="{scan_h}" fill="url(#beamGrad)">
      <animateTransform attributeName="transform" type="translate"
        values="{-40} 0; {W + 40} 0; {W + 40} 0"
        keyTimes="0; 0.72; 1"
        dur="7s" begin="0.01s" repeatCount="indefinite"/>
    </rect>
  </g>

  <!-- Bottom status bar -->
  <line x1="22" y1="{H - 36}" x2="{W - 22}" y2="{H - 36}" stroke="{chrome_line}" stroke-width="0.8"/>
  <text x="24" y="{H - 14}" fill="{text_main}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="12">
    <tspan fill="{title_col}" font-weight="700">TOTAL</tspan> {total} contributions
    <tspan fill="{text_muted}"> · </tspan>
    <tspan fill="{title_col}" font-weight="700">STREAK</tspan> {streak} days
    <tspan fill="{text_muted}"> · </tspan>
    <tspan fill="{title_col}" font-weight="700">BEST DAY</tspan> {best_day.get("count", 0)} ({best_day.get("date", "")})
  </text>

  <!-- Legend label + boxes -->
  <g font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="9" fill="{text_muted}">
    <text x="{W - 214}" y="25">LESS</text>
    {legend_block}
    <text x="{W - 92}" y="25">MORE</text>
  </g>

  <!-- Outer frame -->
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="10" fill="none" stroke="{border}" stroke-width="1.8"/>
</svg>
'''
    return svg


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        hero_path = ASSETS / f"matrix-hero{'-dark' if theme == 'dark' else '-light'}.svg"
        nf_path = ASSETS / f"neofetch-card{'-dark' if theme == 'dark' else '-light'}.svg"
        contrib_path = ASSETS / f"contrib-matrix{'-dark' if theme == 'dark' else '-light'}.svg"

        hero_path.write_text(build_hero_svg(theme), encoding="utf-8")
        nf_path.write_text(build_neofetch_svg(theme), encoding="utf-8")
        contrib_path.write_text(build_contrib_svg(theme), encoding="utf-8")
        print(f"Generated {theme}: {hero_path.name}, {nf_path.name}, {contrib_path.name}")


if __name__ == "__main__":
    main()
