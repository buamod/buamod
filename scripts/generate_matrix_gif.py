#!/usr/bin/env python3
"""Generate a seamless looping Matrix Digital Rain + Silicon Telemetry GIF.

Run locally with:
    uv run --with pillow python3 scripts/generate_matrix_gif.py
"""

from __future__ import annotations

import math
import os
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT_GIF = ROOT / "assets" / "matrix-rain.gif"

# 2x supersampling -> 360x280 output (matches 280px height of neofetch-card.svg)
OUT_W, OUT_H = 360, 280
SCALE = 2
W, H = OUT_W * SCALE, OUT_H * SCALE
FRAMES = 36
FRAME_MS = 75  # 2.7s seamless loop

KATAKANA = "ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝ"
ASCII_GLYPHS = "012345789Z:+=*<>#$%"


def load_font(candidates: list[str], size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def build_gif() -> None:
    rng = random.Random(20261224)

    mono_paths = [
        "/System/Library/Fonts/SFNSMono.ttf",
        "/System/Library/Fonts/Menlo.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    ]
    kana_paths = [
        "/System/Library/Fonts/ヒラギノ角ゴシック W4.ttc",
        "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
        *mono_paths,
    ]

    font_rain_kana = load_font(kana_paths, 12 * SCALE)
    font_rain_mono = load_font(mono_paths, 12 * SCALE)
    font_chrome = load_font(mono_paths, 10 * SCALE)
    font_hud_title = load_font(mono_paths, 9 * SCALE)
    font_hud = load_font(mono_paths, 10 * SCALE)
    font_hud_sm = load_font(mono_paths, 9 * SCALE)

    chrome_h = 26 * SCALE
    body_top = chrome_h
    cell_w = 11 * SCALE
    cell_h = 13 * SCALE
    cols = W // cell_w
    rows = (H - body_top) // cell_h + 14

    all_glyphs = KATAKANA + ASCII_GLYPHS

    # Deterministic multi-stream columns (some columns carry 2 staggered drops for authentic density)
    streams = []
    for c in range(cols):
        num_drops = 2 if c % 3 != 0 else 1
        chars = [rng.choice(all_glyphs) for _ in range(rows)]
        depth = rng.choice([0.48, 0.72, 0.92, 1.0, 1.0])
        for d_idx in range(num_drops):
            cycles = rng.choice([1, 1, 2])
            phase = (rng.uniform(0.0, 1.0) + d_idx * 0.5) % 1.0
            trail_len = rng.randint(8, 16)
            streams.append((c, cycles, phase, trail_len, chars, depth))

    rendered_frames: list[Image.Image] = []

    for f in range(FRAMES):
        t = f / FRAMES

        base = Image.new("RGBA", (W, H), (4, 8, 5, 255))
        glow_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))

        draw = ImageDraw.Draw(base)
        glow_draw = ImageDraw.Draw(glow_layer)

        # Draw cascading Matrix Digital Rain across full canvas
        for c, cycles, phase, trail_len, chars, depth in streams:
            x = c * cell_w + 3 * SCALE
            head_pos = ((t * cycles + phase) % 1.0) * rows

            for r in range(rows):
                dist = (head_pos - r) % rows
                if dist > trail_len:
                    continue

                y = body_top + (r - 5) * cell_h
                if y < chrome_h - cell_h or y > H:
                    continue

                if dist < 2.2 and (f + c * 5 + r * 3) % 4 == 0:
                    ch = all_glyphs[(c * 11 + r * 7 + f * 3) % len(all_glyphs)]
                else:
                    ch = chars[r]

                fnt = font_rain_kana if ch in KATAKANA else font_rain_mono

                if dist < 0.95:
                    # White-hot phosphor head
                    col = (232, 255, 240, int(255 * depth))
                    glow_draw.text((x, y), ch, font=fnt, fill=(40, 255, 110, int(235 * depth)))
                    draw.text((x, y), ch, font=fnt, fill=col)
                elif dist < 2.8:
                    col = (0, 255, 70, int(245 * depth))
                    glow_draw.text((x, y), ch, font=fnt, fill=(0, 230, 65, int(115 * depth)))
                    draw.text((x, y), ch, font=fnt, fill=col)
                else:
                    fade = max(0.0, 1.0 - (dist - 2.2) / (trail_len - 1.8))
                    g_val = int((34 + 185 * fade) * depth)
                    r_val = int(6 * fade * depth)
                    b_val = int(18 * fade * depth)
                    draw.text((x, y), ch, font=fnt, fill=(r_val, g_val, b_val, 255))

        # Phosphor glow bloom on Matrix rain
        bloom = glow_layer.filter(ImageFilter.GaussianBlur(radius=2.8 * SCALE))
        base = Image.alpha_composite(base, bloom)

        # Compact translucent bottom HUD dock — lets upper 65% pure Matrix rain shine!
        hud = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        hdraw = ImageDraw.Draw(hud)

        hx1, hy1 = 14 * SCALE, 180 * SCALE
        hx2, hy2 = W - 14 * SCALE, H - 12 * SCALE
        hdraw.rounded_rectangle(
            (hx1, hy1, hx2, hy2),
            radius=7 * SCALE,
            fill=(4, 10, 6, 224),
            outline=(24, 96, 46, 235),
            width=1 * SCALE,
        )

        # Corner accents
        b_len = 8 * SCALE
        b_col = (0, 255, 72, 235)
        lw = 2 * SCALE
        hdraw.line([(hx1, hy1 + b_len), (hx1, hy1), (hx1 + b_len, hy1)], fill=b_col, width=lw)
        hdraw.line([(hx2 - b_len, hy1), (hx2, hy1), (hx2, hy1 + b_len)], fill=b_col, width=lw)
        hdraw.line([(hx1, hy2 - b_len), (hx1, hy2), (hx1 + b_len, hy2)], fill=b_col, width=lw)
        hdraw.line([(hx2 - b_len, hy2), (hx2, hy2), (hx2, hy2 - b_len)], fill=b_col, width=lw)

        # Header row inside HUD
        pulse = 0.5 + 0.5 * math.sin(2.0 * math.pi * t * 2)
        dot_r = 3 * SCALE
        dx, dy = hx2 - 44 * SCALE, hy1 + 14 * SCALE
        hdraw.ellipse(
            (dx - dot_r, dy - dot_r, dx + dot_r, dy + dot_r),
            fill=(int(30 + 140 * pulse), 255, int(80 + 90 * pulse), 255),
        )
        hdraw.text((dx + 6 * SCALE, hy1 + 8 * SCALE), "LIVE", font=font_hud_sm, fill=(150, 255, 180, 255))

        hdraw.text(
            (hx1 + 12 * SCALE, hy1 + 8 * SCALE),
            "SILICON & STATE // VERIFIED",
            font=font_hud_title,
            fill=(0, 255, 72, 255),
        )
        hdraw.line(
            [(hx1 + 12 * SCALE, hy1 + 24 * SCALE), (hx2 - 12 * SCALE, hy1 + 24 * SCALE)],
            fill=(18, 62, 32, 255),
            width=1 * SCALE,
        )

        # Two crisp metric rows + live command prompt
        r1_y = hy1 + 31 * SCALE
        r2_y = hy1 + 49 * SCALE
        r3_y = hy1 + 69 * SCALE

        hdraw.text((hx1 + 12 * SCALE, r1_y), "ANE 38T  0.35ms vs 3.14ms CPU", font=font_hud, fill=(195, 245, 208, 255))
        hdraw.text((hx2 - 52 * SCALE, r1_y), "9.7x", font=font_hud, fill=(0, 255, 72, 255))

        hdraw.text((hx1 + 12 * SCALE, r2_y), "GUARD    11/11 mutants killed", font=font_hud, fill=(195, 245, 208, 255))
        hdraw.text((hx2 - 52 * SCALE, r2_y), "PASS", font=font_hud, fill=(0, 255, 72, 255))

        prompt = "$ verify --no-claims "
        hdraw.text((hx1 + 12 * SCALE, r3_y), prompt, font=font_hud, fill=(120, 225, 150, 255))
        if (f // 9) % 2 == 0:
            cx = hx1 + 12 * SCALE + int(draw.textlength(prompt, font=font_hud))
            hdraw.rectangle((cx, r3_y + 1 * SCALE, cx + 7 * SCALE, r3_y + 12 * SCALE), fill=(0, 255, 72, 255))

        base = Image.alpha_composite(base, hud)

        # Terminal chrome top bar
        cdraw = ImageDraw.Draw(base)
        cdraw.rectangle((0, 0, W, chrome_h), fill=(9, 16, 11, 255))
        cdraw.line([(0, chrome_h), (W, chrome_h)], fill=(22, 68, 36, 255), width=1 * SCALE)

        dots = [(255, 95, 86), (255, 189, 46), (39, 201, 63)]
        for i, dcol in enumerate(dots):
            dcx = (15 + i * 15) * SCALE
            dcy = chrome_h // 2
            dr = 4.5 * SCALE
            cdraw.ellipse((dcx - dr, dcy - dr, dcx + dr, dcy + dr), fill=(*dcol, 255))

        title = "matrix://buamod — digital-rain"
        tw = cdraw.textlength(title, font=font_chrome)
        cdraw.text(((W - tw) / 2, 7 * SCALE), title, font=font_chrome, fill=(116, 174, 134, 255))

        # Outer border
        cdraw.rounded_rectangle(
            (1, 1, W - 2, H - 2),
            radius=9 * SCALE,
            outline=(26, 82, 44, 255),
            width=2,
        )

        small = base.convert("RGB").resize((OUT_W, OUT_H), Image.Resampling.LANCZOS)
        # Per-frame MAXCOVERAGE 256-color quantization keeps red/yellow traffic dots & white sparks vivid
        pal = small.quantize(colors=256, method=Image.Quantize.MAXCOVERAGE, dither=Image.Dither.NONE)
        rendered_frames.append(pal)

    # Build a shared palette from sampled frames so GIF stays compact and colors stay consistent
    sample_idx = list(range(0, FRAMES, max(1, FRAMES // 6)))
    strip_w = OUT_W
    strip_h = OUT_H * len(sample_idx)
    strip = Image.new("RGB", (strip_w, strip_h))
    for i, idx in enumerate(sample_idx):
        strip.paste(rendered_frames[idx], (0, i * OUT_H))
    shared_palette = strip.quantize(colors=96, method=Image.Quantize.MEDIANCUT)
    pal_frames = [
        frm.convert("RGB").quantize(palette=shared_palette, dither=Image.Dither.NONE)
        for frm in rendered_frames
    ]

    OUT_GIF.parent.mkdir(parents=True, exist_ok=True)
    pal_frames[0].save(
        OUT_GIF,
        save_all=True,
        append_images=pal_frames[1:],
        duration=FRAME_MS,
        loop=0,
        optimize=True,
    )
    size_kb = OUT_GIF.stat().st_size / 1024
    print(f"Wrote {OUT_GIF} ({OUT_W}x{OUT_H}, {FRAMES} frames, {size_kb:.1f} KB)")


if __name__ == "__main__":
    build_gif()
