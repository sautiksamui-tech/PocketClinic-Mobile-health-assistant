"""Render a clean 1-page Letter PDF (PocketClinic_Accessibility_OnePager.pdf) for hackathon judges."""

from pathlib import Path
from PIL import Image, ImageDraw
import palette as p

BASE_DIR = Path(__file__).parent
OUT_PDF = BASE_DIR / "PocketClinic_Accessibility_OnePager.pdf"
OUT_PNG = BASE_DIR / "assets" / "accessibility_onepager.png"

# US Letter at 200 DPI (1700 x 2200) — ultra sharp, compact file size
W, H = 1700, 2200


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font, max_width: int) -> str:
    words = text.split()
    lines, cur = [], []
    for w in words:
        trial = " ".join(cur + [w])
        if draw.textlength(trial, font=font) <= max_width:
            cur.append(w)
        else:
            if cur:
                lines.append(" ".join(cur))
            cur = [w]
    if cur:
        lines.append(" ".join(cur))
    return "\n".join(lines)


def build_onepager() -> None:
    img = Image.new("RGB", (W, H), p.BG_CREAM)
    d = ImageDraw.Draw(img)

    # Top accent bar
    d.rectangle((0, 0, W, 22), fill=p.CORAL)

    # Header
    f_h1 = p.get_font(48, bold=True)
    f_sub = p.get_font(24, semibold=True)
    d.text((80, 62), "PocketClinic — Accessibility One-Page Summary", font=f_h1, fill=p.TEAL_DEEP)
    d.text((80, 130), "Judge Reference Sheet · Designed for Zero-Literacy, Disability Inclusion & Android Go", font=f_sub, fill=p.SLATE_TEXT)
    d.line((80, 182, W - 80, 182), fill=p.BORDER_WARM, width=3)

    rows = [
        (
            "Illiterate & Low-Literacy Users",
            p.CORAL,
            p.CORAL_SOFT,
            "Every screen works with voice and icons alone—no reading required. Uses large pictograms, spoken prompts, and offline local-language TTS (shown in Slide 2 animated walkthrough & Slide 3 demo).",
            "mic",
        ),
        (
            "Visual Impairment",
            p.BLUE_TRUST,
            p.BLUE_SOFT,
            "Full TalkBack (Android) and VoiceOver (iOS) screen-reader labels on every control, >7:1 AAA high-contrast warm palette, >=28pt typography, distinct icon shapes, and >=48dp large touch targets (Slide 2).",
            "camera",
        ),
        (
            "Hearing Impairment",
            p.AMBER,
            p.AMBER_SOFT,
            "Every spoken prompt or triage alert simultaneously triggers a large visual icon, clear status badge, and distinct haptic vibration pattern so no alert is audio-only (Slides 2 & 3).",
            "vibrate",
        ),
        (
            "Motor Impairment",
            p.SAGE,
            p.SAGE_SOFT,
            "One-tap or hands-free voice-only flows with full Switch Access / Switch Control navigation, generous hit areas, and zero multi-finger or timed gestures (Slide 2 & Slide 4).",
            "motion",
        ),
        (
            "Low-End Phones & Low Data",
            p.TEAL_DEEP,
            p.BG_SAND,
            "Quantized on-device AI (<50 MB footprint) engineered for low-RAM Android Go phones, running completely offline in Airplane Mode with encrypted local-only storage (Slides 3, 4 & 5).",
            "chip",
        ),
    ]

    f_rt = p.get_font(28, bold=True)
    f_rd = p.get_font(23, semibold=False)

    y = 212
    card_h = 286
    gap = 28
    for title, accent, soft, body, kind in rows:
        p.draw_shadow_card(d, (80, y, W - 80, y + card_h), radius=24, fill=p.CARD_WHITE, outline=p.BORDER_WARM, border_width=3)
        p.draw_round_rect(d, (104, y + 24, 290, y + card_h - 24), radius=20, fill=soft)
        icx, icy = 197, y + card_h // 2
        if kind == "mic":
            p.icon_mic(d, icx, icy, 48, accent)
        elif kind == "camera":
            p.icon_speaker(d, icx, icy, 48, accent)
        elif kind == "vibrate":
            p.icon_vibrate(d, icx, icy, 48, accent)
        elif kind == "motion":
            p.icon_motion(d, icx, icy, 48, accent)
        else:
            p.icon_chip(d, icx, icy, 48, accent)

        d.text((330, y + 38), title, font=f_rt, fill=accent)
        wrapped = wrap_text(d, body, f_rd, W - 440)
        d.multiline_text((330, y + 94), wrapped, font=f_rd, fill=p.TEAL_DEEP, spacing=12)
        y += card_h + gap

    # Bottom Rubric Alignment Box
    p.draw_shadow_card(d, (80, y + 6, W - 80, H - 105), radius=24, fill=p.SAGE_SOFT, outline=p.SAGE, border_width=3)
    d.text((120, y + 32), "Hackathon Rubric Alignment (100 Points)", font=p.get_font(28, bold=True), fill=p.TEAL_DEEP)
    rubric = (
        "• Innovation (25): Zero-literacy voice + pictogram triage powered by offline quantized AI.\n"
        "• Mobile Relevance (25): Uses 6 phone sensors + on-device AI + encrypted vault on Android Go & iOS.\n"
        "• Feasibility (25): 12-week, 500-user pilot with human clinician escalation on every urgent flag.\n"
        "• Real-World Impact (25): Targets 3B+ underserved people; tracks fewer missed danger signs / 1,000 users."
    )
    d.multiline_text((120, y + 86), rubric, font=p.get_font(23, semibold=True), fill=p.TEAL_DEEP, spacing=16)

    # Footer
    d.line((80, H - 78, W - 80, H - 78), fill=p.BORDER_WARM, width=2)
    d.text((80, H - 58), "Triage support, not diagnosis.", font=p.get_font(22, bold=True), fill=p.CORAL)
    d.text((W - 430, H - 58), "PocketClinic · Judge Handout", font=p.get_font(20, semibold=True), fill=p.SLATE_TEXT)

    img.save(OUT_PNG, format="PNG", optimize=True)
    img.save(OUT_PDF, format="PDF", resolution=200.0)
    print(f"Saved {OUT_PDF} and {OUT_PNG}")


if __name__ == "__main__":
    build_onepager()
