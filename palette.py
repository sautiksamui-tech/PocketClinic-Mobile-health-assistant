"""Shared palette, typography, and crisp vector-style drawing helpers for PocketClinic visuals."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# Warm, trustworthy, high-contrast palette (no medical clutter)
BG_CREAM = "#FAF6F0"
BG_SAND = "#F2EAE0"
CARD_WHITE = "#FFFFFF"
BORDER_WARM = "#DFD5C5"

TEAL_DEEP = "#102A30"       # Primary headings & high-contrast ink (~13.7:1 on cream)
SLATE_TEXT = "#334A50"      # Secondary ink (~8.2:1 on cream)
MUTED_INK = "#5A6E73"

CORAL = "#D95D39"           # Human warmth, urgent alert, primary action
CORAL_SOFT = "#FDEEE9"
SAGE = "#1E7A68"            # Safe / community / verified
SAGE_SOFT = "#E7F4F1"
AMBER = "#C97A16"           # 24h caution triage (paired with triangle/clock shape)
AMBER_SOFT = "#FDF4E4"
BLUE_TRUST = "#235789"      # Tech / offline vault / switch access accent
BLUE_SOFT = "#EAF1F8"

FONT_DIR = Path(r"C:\Windows\Fonts")
FONT_REGULAR = str(FONT_DIR / "segoeui.ttf")
FONT_BOLD = str(FONT_DIR / "segoeuib.ttf")
FONT_SEMIBOLD = str(FONT_DIR / "seguisb.ttf") if (FONT_DIR / "seguisb.ttf").exists() else str(FONT_DIR / "segoeuib.ttf")


def get_font(size: int, bold: bool = False, semibold: bool = False) -> ImageFont.FreeTypeFont:
    """Return a Segoe UI TrueType font at the requested pixel size."""
    path = FONT_BOLD if bold else (FONT_SEMIBOLD if semibold else FONT_REGULAR)
    return ImageFont.truetype(path, size=size)


def draw_round_rect(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    radius: int,
    fill: str | None = None,
    outline: str | None = None,
    width: int = 2,
) -> None:
    """Draw a rounded rectangle with optional fill and border."""
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def draw_shadow_card(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    radius: int = 28,
    fill: str = CARD_WHITE,
    outline: str = BORDER_WARM,
    border_width: int = 3,
    shadow_offset: int = 8,
) -> None:
    """Draw a card with a subtle warm drop shadow."""
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(
        (x0, y0 + shadow_offset, x1, y1 + shadow_offset),
        radius=radius,
        fill="#E8DFD1",
    )
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=border_width)


def draw_text_centered(
    draw: ImageDraw.ImageDraw,
    center: tuple[int, int],
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: str = TEAL_DEEP,
) -> None:
    """Draw single-line or multi-line text centered on (cx, cy)."""
    bbox = draw.multiline_textbbox((0, 0), text, font=font, align="center")
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
    x = center[0] - w // 2 - bbox[0]
    y = center[1] - h // 2 - bbox[1]
    draw.multiline_text((x, y), text, font=font, fill=fill, align="center")


def draw_icon_circle(
    draw: ImageDraw.ImageDraw,
    cx: int,
    cy: int,
    r: int,
    bg: str,
    outline: str | None = None,
    width: int = 0,
) -> None:
    """Draw a circular badge backing for an icon."""
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=bg, outline=outline, width=width)


# --- Vector-style icon primitives (drawn cleanly with Pillow shapes) ---

def icon_mic(draw: ImageDraw.ImageDraw, cx: int, cy: int, s: int, color: str) -> None:
    """Microphone icon centered at (cx, cy) with scale radius s."""
    cap_w = int(s * 0.44)
    cap_h = int(s * 0.72)
    draw.rounded_rectangle(
        (cx - cap_w // 2, cy - int(s * 0.55), cx + cap_w // 2, cy + int(s * 0.17)),
        radius=cap_w // 2,
        fill=color,
    )
    arc_r = int(s * 0.42)
    lw = max(3, int(s * 0.11))
    draw.arc(
        (cx - arc_r, cy - int(s * 0.28), cx + arc_r, cy + int(s * 0.42)),
        start=0,
        end=180,
        fill=color,
        width=lw,
    )
    draw.line((cx, cy + int(s * 0.42), cx, cy + int(s * 0.68)), fill=color, width=lw)
    draw.line((cx - int(s * 0.28), cy + int(s * 0.68), cx + int(s * 0.28), cy + int(s * 0.68)), fill=color, width=lw)


def icon_camera(draw: ImageDraw.ImageDraw, cx: int, cy: int, s: int, color: str) -> None:
    """Camera icon centered at (cx, cy)."""
    bw = int(s * 1.25)
    bh = int(s * 0.85)
    top = cy - bh // 2 + int(s * 0.08)
    draw.rounded_rectangle((cx - bw // 2, top, cx + bw // 2, top + bh), radius=int(s * 0.16), fill=color)
    draw.polygon(
        [
            (cx - int(s * 0.25), top),
            (cx - int(s * 0.14), top - int(s * 0.18)),
            (cx + int(s * 0.14), top - int(s * 0.18)),
            (cx + int(s * 0.25), top),
        ],
        fill=color,
    )
    lr = int(s * 0.25)
    draw.ellipse((cx - lr, cy - lr + int(s * 0.06), cx + lr, cy + lr + int(s * 0.06)), fill=CARD_WHITE)
    ir = int(s * 0.14)
    draw.ellipse((cx - ir, cy - ir + int(s * 0.06), cx + ir, cy + ir + int(s * 0.06)), fill=color)


def icon_heart(draw: ImageDraw.ImageDraw, cx: int, cy: int, s: int, color: str) -> None:
    """Heart / vitals icon centered at (cx, cy)."""
    r = int(s * 0.30)
    draw.ellipse((cx - int(s * 0.52), cy - int(s * 0.42), cx + int(s * 0.05), cy + int(s * 0.15)), fill=color)
    draw.ellipse((cx - int(s * 0.05), cy - int(s * 0.42), cx + int(s * 0.52), cy + int(s * 0.15)), fill=color)
    draw.polygon(
        [
            (cx - int(s * 0.48), cy - int(s * 0.02)),
            (cx + int(s * 0.48), cy - int(s * 0.02)),
            (cx, cy + int(s * 0.58)),
        ],
        fill=color,
    )


def icon_motion(draw: ImageDraw.ImageDraw, cx: int, cy: int, s: int, color: str) -> None:
    """Motion / fall-detection waves + pulse icon."""
    lw = max(3, int(s * 0.10))
    # Activity pulse wave inside frame
    pts = [
        (cx - int(s * 0.58), cy),
        (cx - int(s * 0.28), cy),
        (cx - int(s * 0.12), cy - int(s * 0.42)),
        (cx + int(s * 0.10), cy + int(s * 0.44)),
        (cx + int(s * 0.28), cy - int(s * 0.15)),
        (cx + int(s * 0.58), cy - int(s * 0.15)),
    ]
    draw.line(pts, fill=color, width=lw, joint="curve")
    # Motion arcs
    draw.arc((cx - int(s * 0.72), cy - int(s * 0.72), cx + int(s * 0.72), cy + int(s * 0.72)), 220, 320, fill=color, width=lw)


def icon_gps_pin(draw: ImageDraw.ImageDraw, cx: int, cy: int, s: int, color: str) -> None:
    """Map location pin icon."""
    r = int(s * 0.42)
    py = cy - int(s * 0.15)
    draw.ellipse((cx - r, py - r, cx + r, py + r), fill=color)
    draw.polygon(
        [(cx - int(r * 0.88), py + int(r * 0.35)), (cx + int(r * 0.88), py + int(r * 0.35)), (cx, cy + int(s * 0.65))],
        fill=color,
    )
    ir = int(s * 0.17)
    draw.ellipse((cx - ir, py - ir, cx + ir, py + ir), fill=CARD_WHITE)


def icon_bell(draw: ImageDraw.ImageDraw, cx: int, cy: int, s: int, color: str) -> None:
    """Notification / alert bell icon."""
    draw.pieslice((cx - int(s * 0.42), cy - int(s * 0.52), cx + int(s * 0.42), cy + int(s * 0.30)), 180, 360, fill=color)
    draw.rectangle((cx - int(s * 0.42), cy - int(s * 0.12), cx + int(s * 0.42), cy + int(s * 0.28)), fill=color)
    draw.rounded_rectangle((cx - int(s * 0.54), cy + int(s * 0.22), cx + int(s * 0.54), cy + int(s * 0.38)), radius=6, fill=color)
    draw.ellipse((cx - int(s * 0.14), cy + int(s * 0.38), cx + int(s * 0.14), cy + int(s * 0.62)), fill=color)


def icon_chip(draw: ImageDraw.ImageDraw, cx: int, cy: int, s: int, color: str) -> None:
    """On-device AI microchip icon."""
    b = int(s * 0.42)
    draw.rounded_rectangle((cx - b, cy - b, cx + b, cy + b), radius=int(s * 0.12), fill=color)
    ib = int(s * 0.22)
    draw.rounded_rectangle((cx - ib, cy - ib, cx + ib, cy + ib), radius=int(s * 0.06), fill=CARD_WHITE)
    lw = max(3, int(s * 0.09))
    for off in (-int(s * 0.22), 0, int(s * 0.22)):
        draw.line((cx + off, cy - b - int(s * 0.20), cx + off, cy - b), fill=color, width=lw)
        draw.line((cx + off, cy + b, cx + off, cy + b + int(s * 0.20)), fill=color, width=lw)
        draw.line((cx - b - int(s * 0.20), cy + off, cx - b, cy + off), fill=color, width=lw)
        draw.line((cx + b, cy + off, cx + b + int(s * 0.20), cy + off), fill=color, width=lw)


def icon_lock(draw: ImageDraw.ImageDraw, cx: int, cy: int, s: int, color: str) -> None:
    """Encrypted storage padlock icon."""
    lw = max(4, int(s * 0.12))
    draw.arc((cx - int(s * 0.30), cy - int(s * 0.62), cx + int(s * 0.30), cy + int(s * 0.02)), 180, 360, fill=color, width=lw)
    draw.line((cx - int(s * 0.30), cy - int(s * 0.30), cx - int(s * 0.30), cy - int(s * 0.08)), fill=color, width=lw)
    draw.line((cx + int(s * 0.30), cy - int(s * 0.30), cx + int(s * 0.30), cy - int(s * 0.08)), fill=color, width=lw)
    draw.rounded_rectangle((cx - int(s * 0.46), cy - int(s * 0.12), cx + int(s * 0.46), cy + int(s * 0.56)), radius=int(s * 0.14), fill=color)
    draw.ellipse((cx - int(s * 0.10), cy + int(s * 0.12), cx + int(s * 0.10), cy + int(s * 0.32)), fill=CARD_WHITE)


def icon_speaker(draw: ImageDraw.ImageDraw, cx: int, cy: int, s: int, color: str) -> None:
    """Speaker / spoken TTS output icon."""
    draw.rectangle((cx - int(s * 0.54), cy - int(s * 0.20), cx - int(s * 0.22), cy + int(s * 0.20)), fill=color)
    draw.polygon(
        [
            (cx - int(s * 0.26), cy - int(s * 0.20)),
            (cx + int(s * 0.10), cy - int(s * 0.46)),
            (cx + int(s * 0.10), cy + int(s * 0.46)),
            (cx - int(s * 0.26), cy + int(s * 0.20)),
        ],
        fill=color,
    )
    lw = max(3, int(s * 0.10))
    draw.arc((cx + int(s * 0.06), cy - int(s * 0.28), cx + int(s * 0.38), cy + int(s * 0.28)), -55, 55, fill=color, width=lw)
    draw.arc((cx + int(s * 0.12), cy - int(s * 0.46), cx + int(s * 0.58), cy + int(s * 0.46)), -55, 55, fill=color, width=lw)


def icon_vibrate(draw: ImageDraw.ImageDraw, cx: int, cy: int, s: int, color: str) -> None:
    """Phone vibration alert icon (for hearing accessibility)."""
    pw, ph = max(10, int(s * 0.56)), max(16, int(s * 0.92))
    lw = max(3, int(s * 0.12))
    draw.rounded_rectangle((cx - pw // 2, cy - ph // 2, cx + pw // 2, cy + ph // 2), radius=max(4, pw // 4), fill=color)
    # Inner screen cutout so it reads cleanly as a smartphone
    inset = max(3, pw // 5)
    draw.rounded_rectangle(
        (cx - pw // 2 + inset, cy - ph // 2 + inset + 1, cx + pw // 2 - inset, cy + ph // 2 - inset - 1),
        radius=2,
        fill=CARD_WHITE,
    )
    for side in (-1, 1):
        ox = cx + side * int(s * 0.46)
        dx = side * max(3, int(s * 0.14))
        draw.line(
            (ox, cy - int(s * 0.34), ox + dx, cy - int(s * 0.12), ox, cy + int(s * 0.12), ox + dx, cy + int(s * 0.34)),
            fill=color,
            width=lw,
            joint="curve",
        )


def icon_triangle_alert(draw: ImageDraw.ImageDraw, cx: int, cy: int, s: int, color: str) -> None:
    """Warning / 24h clinic caution triangle with distinct exclamation."""
    draw.polygon(
        [
            (cx, cy - int(s * 0.56)),
            (cx - int(s * 0.58), cy + int(s * 0.48)),
            (cx + int(s * 0.58), cy + int(s * 0.48)),
        ],
        fill=color,
    )
    lw = max(4, int(s * 0.13))
    draw.line((cx, cy - int(s * 0.20), cx, cy + int(s * 0.14)), fill=CARD_WHITE, width=lw)
    r = max(3, int(s * 0.08))
    draw.ellipse((cx - r, cy + int(s * 0.26) - r, cx + r, cy + int(s * 0.26) + r), fill=CARD_WHITE)


def icon_clinic(draw: ImageDraw.ImageDraw, cx: int, cy: int, s: int, color: str) -> None:
    """Simple warm clinic building with medical plus."""
    bw, bh = int(s * 0.92), int(s * 0.78)
    top = cy - int(s * 0.28)
    draw.rounded_rectangle((cx - bw // 2, top, cx + bw // 2, top + bh), radius=8, fill=color)
    draw.polygon(
        [(cx - int(s * 0.58), top + 4), (cx, cy - int(s * 0.64)), (cx + int(s * 0.58), top + 4)],
        fill=color,
    )
    cw, ch = int(s * 0.14), int(s * 0.36)
    cy_mid = top + bh // 2
    draw.rectangle((cx - cw // 2, cy_mid - ch // 2, cx + cw // 2, cy_mid + ch // 2), fill=CARD_WHITE)
    draw.rectangle((cx - ch // 2, cy_mid - cw // 2, cx + ch // 2, cy_mid + cw // 2), fill=CARD_WHITE)


def icon_airplane(draw: ImageDraw.ImageDraw, cx: int, cy: int, s: int, color: str) -> None:
    """Simple airplane icon for Offline / Airplane Mode indicator."""
    draw.polygon(
        [
            (cx, cy - int(s * 0.56)),
            (cx + int(s * 0.12), cy - int(s * 0.14)),
            (cx + int(s * 0.62), cy + int(s * 0.12)),
            (cx + int(s * 0.62), cy + int(s * 0.26)),
            (cx + int(s * 0.12), cy + int(s * 0.14)),
            (cx + int(s * 0.10), cy + int(s * 0.44)),
            (cx + int(s * 0.28), cy + int(s * 0.56)),
            (cx + int(s * 0.28), cy + int(s * 0.64)),
            (cx, cy + int(s * 0.54)),
            (cx - int(s * 0.28), cy + int(s * 0.64)),
            (cx - int(s * 0.28), cy + int(s * 0.56)),
            (cx - int(s * 0.10), cy + int(s * 0.44)),
            (cx - int(s * 0.12), cy + int(s * 0.14)),
            (cx - int(s * 0.62), cy + int(s * 0.26)),
            (cx - int(s * 0.62), cy + int(s * 0.12)),
            (cx - int(s * 0.12), cy - int(s * 0.14)),
        ],
        fill=color,
    )


def icon_people(draw: ImageDraw.ImageDraw, cx: int, cy: int, s: int, color: str) -> None:
    """Two-person community health icon."""
    # Back person
    r2 = int(s * 0.18)
    draw.ellipse((cx + int(s * 0.14) - r2, cy - int(s * 0.44) - r2, cx + int(s * 0.14) + r2, cy - int(s * 0.44) + r2), fill=color)
    draw.pieslice((cx - int(s * 0.16), cy - int(s * 0.20), cx + int(s * 0.62), cy + int(s * 0.58)), 180, 360, fill=color)
    # Front person
    r1 = int(s * 0.22)
    draw.ellipse((cx - int(s * 0.20) - r1, cy - int(s * 0.38) - r1, cx - int(s * 0.20) + r1, cy - int(s * 0.38) + r1), fill=color)
    draw.pieslice((cx - int(s * 0.64), cy - int(s * 0.10), cx + int(s * 0.24), cy + int(s * 0.72)), 180, 360, fill=color)


def draw_phone_frame(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    screen_bg: str = CARD_WHITE,
    bezel_color: str = TEAL_DEEP,
    airplane: bool = True,
) -> tuple[int, int, int, int]:
    """Draw a modern rounded smartphone frame and return its inner screen box."""
    x0, y0, x1, y1 = box
    draw.rounded_rectangle((x0, y0 + 10, x1, y1 + 10), radius=42, fill="#DDD3C4")
    draw.rounded_rectangle(box, radius=42, fill=bezel_color)
    pad = 14
    sx0, sy0, sx1, sy1 = x0 + pad, y0 + pad, x1 - pad, y1 - pad
    draw.rounded_rectangle((sx0, sy0, sx1, sy1), radius=30, fill=screen_bg)
    # Speaker notch / status bar
    cx = (sx0 + sx1) // 2
    draw.rounded_rectangle((cx - 42, sy0 + 10, cx + 42, sy0 + 20), radius=5, fill=bezel_color)
    if airplane:
        icon_airplane(draw, sx1 - 30, sy0 + 24, 14, CORAL)
    return (sx0, sy0 + 38, sx1, sy1)
