"""Generate high-DPI 1700x600 visual assets (exact 2.833:1 aspect ratio) for PocketClinic."""

from pathlib import Path
from PIL import Image, ImageDraw
import palette as p

OUT_DIR = Path(__file__).parent / "assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)

W, H = 1700, 600


def make_canvas(w: int = W, h: int = H, bg: str = p.BG_CREAM) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    img = Image.new("RGBA", (w, h), bg)
    return img, ImageDraw.Draw(img)


def save_hi_res(img: Image.Image, path: Path) -> None:
    img.convert("RGB").save(path, format="PNG", optimize=True)


# ---------------------------------------------------------------------------
# SLIDE 1: PROBLEM
# ---------------------------------------------------------------------------
def build_slide1() -> None:
    img, d = make_canvas()

    cards = [
        (35, 20, 545, 575, p.CORAL_SOFT, p.CORAL, "3B+", "Far From Care", "Hours to the nearest\nclinic or doctor"),
        (595, 20, 1105, 575, p.AMBER_SOFT, p.AMBER, "VOICE", "No Reading Needed", "Most health apps\nrequire literacy"),
        (1155, 20, 1665, 575, p.SAGE_SOFT, p.SAGE, "EARLY", "Catch Danger Signs", "Act before symptoms\nbecome emergencies"),
    ]

    f_big = p.get_font(54, bold=True)
    f_title = p.get_font(30, bold=True)
    f_sub = p.get_font(23, semibold=True)

    for i, (x0, y0, x1, y1, tint, accent, stat, head, desc) in enumerate(cards):
        p.draw_shadow_card(d, (x0, y0, x1, y1), radius=30, fill=p.CARD_WHITE, outline=p.BORDER_WARM, border_width=3)
        cx = (x0 + x1) // 2
        p.draw_round_rect(d, (x0 + 24, y0 + 22, x1 - 24, y0 + 220), radius=22, fill=tint)
        p.draw_icon_circle(d, cx, y0 + 121, 70, p.CARD_WHITE, outline=accent, width=5)

        if i == 0:
            p.icon_gps_pin(d, cx - 22, y0 + 115, 36, accent)
            p.icon_clinic(d, cx + 24, y0 + 130, 30, p.TEAL_DEEP)
        elif i == 1:
            p.icon_mic(d, cx, y0 + 121, 44, accent)
        else:
            p.icon_triangle_alert(d, cx, y0 + 121, 44, accent)

        p.draw_text_centered(d, (cx, y0 + 292), stat, f_big, fill=accent)
        p.draw_text_centered(d, (cx, y0 + 372), head, f_title, fill=p.TEAL_DEEP)
        p.draw_text_centered(d, (cx, y0 + 465), desc, f_sub, fill=p.SLATE_TEXT)

    save_hi_res(img, OUT_DIR / "slide1_problem.png")


# ---------------------------------------------------------------------------
# SLIDE 2: SOLUTION — PHONE MOCKUP + ANIMATED 3-STEP ICON WALKTHROUGH GIF
# ---------------------------------------------------------------------------
def draw_slide2_frame(active_step: int) -> Image.Image:
    img, d = make_canvas()

    # Left: Phone Mockup showing spoken + icon-based triage result
    sx0, sy0, sx1, sy1 = p.draw_phone_frame(d, (35, 14, 445, 582), screen_bg=p.BG_CREAM, airplane=True)
    pcx = (sx0 + sx1) // 2

    f_lang = p.get_font(19, bold=True)
    f_res = p.get_font(28, bold=True)
    f_btn = p.get_font(22, bold=True)
    f_mini = p.get_font(18, semibold=True)

    # Top language pill
    p.draw_round_rect(d, (sx0 + 20, sy0 + 10, sx1 - 20, sy0 + 54), radius=20, fill=p.SAGE_SOFT, outline=p.SAGE, width=3)
    p.icon_speaker(d, sx0 + 54, sy0 + 32, 18, p.SAGE)
    p.draw_text_centered(d, (pcx + 14, sy0 + 32), "Local Voice · Offline", f_lang, fill=p.TEAL_DEEP)

    # Central triage result card (Amber Triangle + Spoken + Vibrate)
    p.draw_round_rect(d, (sx0 + 20, sy0 + 66, sx1 - 20, sy0 + 324), radius=24, fill=p.AMBER_SOFT, outline=p.AMBER, width=4)
    p.icon_triangle_alert(d, pcx, sy0 + 126, 48, p.AMBER)
    p.draw_text_centered(d, (pcx, sy0 + 196), "Clinic < 24h", f_res, fill=p.TEAL_DEEP)

    # Multi-sensory badges inside card: Spoken TTS + Vibration
    p.draw_round_rect(d, (sx0 + 34, sy0 + 240, pcx - 8, sy0 + 306), radius=16, fill=p.CARD_WHITE, outline=p.TEAL_DEEP, width=2)
    p.icon_speaker(d, sx0 + 66, sy0 + 273, 19, p.CORAL)
    p.draw_text_centered(d, (sx0 + 124, sy0 + 273), "Voice", f_mini, fill=p.TEAL_DEEP)

    p.draw_round_rect(d, (pcx + 8, sy0 + 240, sx1 - 34, sy0 + 306), radius=16, fill=p.CARD_WHITE, outline=p.TEAL_DEEP, width=2)
    p.icon_vibrate(d, pcx + 42, sy0 + 273, 22, p.CORAL)
    p.draw_text_centered(d, (pcx + 100, sy0 + 273), "Vibrate", f_mini, fill=p.TEAL_DEEP)

    # Large one-tap action button (large touch target)
    btn_fill = p.CORAL if active_step == 0 else p.SAGE
    p.draw_round_rect(d, (sx0 + 20, sy0 + 340, sx1 - 20, sy0 + 416), radius=22, fill=btn_fill)
    p.icon_clinic(d, sx0 + 68, sy0 + 378, 24, p.CARD_WHITE)
    p.draw_text_centered(d, (pcx + 18, sy0 + 378), "Find Clinic / Call", f_btn, fill=p.CARD_WHITE)

    # Bottom Voice Re-tap Mic bar (spacious 70px tall pill)
    bar_y0, bar_y1 = sy0 + 432, sy1 - 14
    bar_cy = (bar_y0 + bar_y1) // 2
    p.draw_round_rect(d, (sx0 + 20, bar_y0, sx1 - 20, bar_y1), radius=20, fill=p.CARD_WHITE, outline=p.BORDER_WARM, width=3)
    p.icon_mic(d, sx0 + 64, bar_cy, 20, p.TEAL_DEEP)
    p.draw_text_centered(d, (pcx + 14, bar_cy), "Tap to Speak Again", f_mini, fill=p.TEAL_DEEP)

    # Right: Animated 3-Step Icon Walkthrough ("No Reading Required")
    p.draw_shadow_card(d, (495, 14, 1665, 582), radius=30, fill=p.CARD_WHITE, outline=p.BORDER_WARM, border_width=3)
    f_hdr = p.get_font(28, bold=True)
    f_step_t = p.get_font(26, bold=True)
    f_step_d = p.get_font(22, semibold=True)

    p.draw_text_centered(d, (1080, 56), "Animated Zero-Literacy Icon Walkthrough", f_hdr, fill=p.TEAL_DEEP)

    steps = [
        ("1", "TAP", "One large button or switch access", p.CORAL, p.CORAL_SOFT, "mic"),
        ("2", "SPEAK", "Describe symptoms in local language", p.BLUE_TRUST, p.BLUE_SOFT, "wave"),
        ("3", "ACT", "Hear local TTS + see icon + vibration", p.SAGE, p.SAGE_SOFT, "alert"),
    ]

    for idx, (num, title, sub, accent, soft, kind) in enumerate(steps):
        y0 = 104 + idx * 154
        y1 = y0 + 132
        is_active = (idx == active_step)
        fill = soft if is_active else p.BG_CREAM
        outline = accent if is_active else p.BORDER_WARM
        bw = 5 if is_active else 3
        p.draw_round_rect(d, (535, y0, 1625, y1), radius=24, fill=fill, outline=outline, width=bw)

        icx, icy = 620, (y0 + y1) // 2
        p.draw_icon_circle(d, icx, icy, 50 if is_active else 44, p.CARD_WHITE, outline=accent, width=5 if is_active else 3)

        if kind == "mic":
            p.icon_mic(d, icx, icy, 34, accent)
        elif kind == "wave":
            bars = [16, 36, 24, 42, 20] if is_active else [12, 26, 18, 30, 14]
            for bi, bh in enumerate(bars):
                bx = icx - 28 + bi * 14
                d.rounded_rectangle((bx - 4, icy - bh // 2, bx + 4, icy + bh // 2), radius=4, fill=accent)
        else:
            p.icon_speaker(d, icx - 14, icy, 22, accent)
            p.icon_vibrate(d, icx + 18, icy, 22, p.AMBER)

        d.text((705, y0 + 22), f"{num}. {title}", font=f_step_t, fill=p.TEAL_DEEP)
        d.text((705, y0 + 68), sub, font=f_step_d, fill=p.SLATE_TEXT)

        if is_active:
            p.draw_round_rect(d, (1455, y0 + 40, 1595, y0 + 92), radius=20, fill=accent)
            p.draw_text_centered(d, (1525, y0 + 66), "ACTIVE", p.get_font(20, bold=True), fill=p.CARD_WHITE)

    return img


def build_slide2() -> None:
    frames = [draw_slide2_frame(i).convert("P", palette=Image.Palette.ADAPTIVE, colors=256) for i in range(3)]
    frames[0].save(
        OUT_DIR / "slide2_solution.gif",
        save_all=True,
        append_images=frames[1:],
        duration=1000,
        loop=0,
    )
    save_hi_res(draw_slide2_frame(2), OUT_DIR / "slide2_solution_static.png")


# ---------------------------------------------------------------------------
# SLIDE 3: LIVE DEMO STORYBOARD (AIRPLANE MODE ON — 4 PHONE SCREENS)
# ---------------------------------------------------------------------------
def build_slide3() -> None:
    img, d = make_canvas()

    # Top Offline Banner
    p.draw_round_rect(d, (460, 8, 1240, 62), radius=26, fill=p.TEAL_DEEP)
    p.icon_airplane(d, 518, 35, 19, p.CORAL)
    p.draw_text_centered(d, (868, 35), "AIRPLANE MODE ON  ·  0 KB INTERNET USED", p.get_font(22, bold=True), fill=p.CARD_WHITE)

    screens = [
        ("1. TAP & COUGH", "10s cough recorded", p.CORAL_SOFT, p.CORAL),
        ("2. ON-DEVICE AI", "Quantized local scan", p.BLUE_SOFT, p.BLUE_TRUST),
        ("3. 24h ALERT", "Clinic within 24 hours", p.AMBER_SOFT, p.AMBER),
        ("4. ESCALATE", "GPS + clinician call", p.SAGE_SOFT, p.SAGE),
    ]

    f_step = p.get_font(21, bold=True)
    f_main = p.get_font(22, bold=True)
    f_sub = p.get_font(19, semibold=True)

    xs = [30, 455, 880, 1305]
    pw = 360
    for idx, ((title, sub, tint, accent), x0) in enumerate(zip(screens, xs)):
        sx0, sy0, sx1, sy1 = p.draw_phone_frame(d, (x0, 78, x0 + pw, 585), screen_bg=p.CARD_WHITE, airplane=True)
        cx = (sx0 + sx1) // 2

        p.draw_round_rect(d, (sx0 + 16, sy0 + 8, sx1 - 16, sy0 + 52), radius=18, fill=tint, outline=accent, width=2)
        p.draw_text_centered(d, (cx, sy0 + 30), title, f_step, fill=p.TEAL_DEEP)

        acy = sy0 + 185
        p.draw_icon_circle(d, cx, acy, 74, tint, outline=accent, width=4)

        if idx == 0:
            p.icon_mic(d, cx, acy - 10, 38, accent)
            for bi, bh in enumerate([10, 24, 16, 28, 14, 22, 10]):
                bx = cx - 36 + bi * 12
                d.rounded_rectangle((bx - 3, acy + 42 - bh // 2, bx + 3, acy + 42 + bh // 2), radius=3, fill=accent)
            p.draw_round_rect(d, (sx0 + 24, sy0 + 292, sx1 - 24, sy0 + 350), radius=16, fill=p.BG_CREAM)
            p.draw_text_centered(d, (cx, sy0 + 321), "00:08  Recording...", f_main, fill=p.TEAL_DEEP)

        elif idx == 1:
            p.icon_chip(d, cx - 20, acy, 38, accent)
            p.icon_lock(d, cx + 32, acy + 14, 24, p.SAGE)
            p.draw_round_rect(d, (sx0 + 24, sy0 + 292, sx1 - 24, sy0 + 350), radius=16, fill=p.BG_CREAM)
            p.draw_text_centered(d, (cx, sy0 + 321), "42 MB Local Model", f_main, fill=p.TEAL_DEEP)

        elif idx == 2:
            p.icon_triangle_alert(d, cx, acy, 48, accent)
            p.draw_round_rect(d, (sx0 + 18, sy0 + 282, sx1 - 18, sy0 + 362), radius=18, fill=p.AMBER_SOFT, outline=p.AMBER, width=3)
            p.draw_text_centered(d, (cx, sy0 + 306), "Clinic < 24 Hours", f_main, fill=p.TEAL_DEEP)
            p.icon_speaker(d, cx - 38, sy0 + 340, 14, p.CORAL)
            p.icon_vibrate(d, cx + 38, sy0 + 340, 14, p.CORAL)

        else:
            p.icon_gps_pin(d, cx - 20, acy, 38, accent)
            p.icon_clinic(d, cx + 28, acy + 8, 28, p.CORAL)
            p.draw_round_rect(d, (sx0 + 18, sy0 + 292, sx1 - 18, sy0 + 354), radius=18, fill=p.SAGE)
            p.draw_text_centered(d, (cx, sy0 + 323), "ASHA / Nurse Call", f_main, fill=p.CARD_WHITE)

        p.draw_text_centered(d, (cx, sy1 - 36), sub, f_sub, fill=p.SLATE_TEXT)

        if idx < 3:
            ax0 = x0 + pw + 8
            ax1 = xs[idx + 1] - 8
            ay = 335
            d.line((ax0, ay, ax1 - 12, ay), fill=p.CORAL, width=6)
            d.polygon([(ax1, ay), (ax1 - 18, ay - 12), (ax1 - 18, ay + 12)], fill=p.CORAL)

    save_hi_res(img, OUT_DIR / "slide3_demo.png")


# ---------------------------------------------------------------------------
# SLIDE 4: MOBILE STACK — ONE VISUAL LISTING EVERY SENSOR & HEALTH TASK
# ---------------------------------------------------------------------------
def build_slide4() -> None:
    img, d = make_canvas()

    items = [
        ("Camera", "Wound, rash, eye & skin", p.CORAL, p.CORAL_SOFT, "camera"),
        ("Microphone", "Cough, breath & voice", p.CORAL, p.CORAL_SOFT, "mic"),
        ("Front Camera", "Heart & breathing rate", p.AMBER, p.AMBER_SOFT, "heart"),
        ("Motion Sensors", "Fall, seizure & SOS alert", p.AMBER, p.AMBER_SOFT, "motion"),
        ("Offline GPS", "Nearest clinic, ASHA, stock", p.SAGE, p.SAGE_SOFT, "gps"),
        ("Push Alerts", "Vaccine & med reminders", p.SAGE, p.SAGE_SOFT, "bell"),
        ("On-Device AI", "Quantized (Android Go)", p.BLUE_TRUST, p.BLUE_SOFT, "chip"),
        ("Encrypted Vault", "Private local storage", p.BLUE_TRUST, p.BLUE_SOFT, "lock"),
    ]

    f_name = p.get_font(26, bold=True)
    f_task = p.get_font(21, semibold=True)

    cols, rows = 4, 2
    cw, ch = 395, 266
    gap_x, gap_y = 26, 28
    start_x, start_y = 22, 18

    for idx, (title, task, accent, tint, icon_kind) in enumerate(items):
        r = idx // cols
        c = idx % cols
        x0 = start_x + c * (cw + gap_x)
        y0 = start_y + r * (ch + gap_y)
        x1, y1 = x0 + cw, y0 + ch
        cx = (x0 + x1) // 2

        p.draw_shadow_card(d, (x0, y0, x1, y1), radius=26, fill=p.CARD_WHITE, outline=p.BORDER_WARM, border_width=3)
        ic_y = y0 + 78
        p.draw_icon_circle(d, cx, ic_y, 50, tint, outline=accent, width=4)

        if icon_kind == "camera":
            p.icon_camera(d, cx, ic_y, 36, accent)
        elif icon_kind == "mic":
            p.icon_mic(d, cx, ic_y, 34, accent)
        elif icon_kind == "heart":
            p.icon_heart(d, cx, ic_y, 36, accent)
        elif icon_kind == "motion":
            p.icon_motion(d, cx, ic_y, 36, accent)
        elif icon_kind == "gps":
            p.icon_gps_pin(d, cx, ic_y, 36, accent)
        elif icon_kind == "bell":
            p.icon_bell(d, cx, ic_y, 36, accent)
        elif icon_kind == "chip":
            p.icon_chip(d, cx, ic_y, 36, accent)
        else:
            p.icon_lock(d, cx, ic_y, 34, accent)

        p.draw_text_centered(d, (cx, y0 + 162), title, f_name, fill=p.TEAL_DEEP)
        p.draw_text_centered(d, (cx, y0 + 216), task, f_task, fill=p.SLATE_TEXT)

    save_hi_res(img, OUT_DIR / "slide4_stack.png")


# ---------------------------------------------------------------------------
# SLIDE 5: IMPACT & SCALE
# ---------------------------------------------------------------------------
def build_slide5() -> None:
    img, d = make_canvas()

    # Left Card: Primary KPI Visual
    p.draw_shadow_card(d, (25, 16, 650, 580), radius=30, fill=p.CARD_WHITE, outline=p.SAGE, border_width=4)
    p.draw_text_centered(d, (338, 62), "North-Star Metric", p.get_font(28, bold=True), fill=p.SAGE)
    p.draw_text_centered(d, (338, 114), "Fewer Missed Danger Signs\nper 1,000 Users", p.get_font(24, semibold=True), fill=p.TEAL_DEEP)

    p.draw_round_rect(d, (75, 180, 600, 540), radius=22, fill=p.BG_CREAM)
    p.draw_round_rect(d, (150, 232, 270, 462), radius=14, fill=p.CORAL)
    p.draw_text_centered(d, (210, 206), "Before", p.get_font(22, bold=True), fill=p.CORAL)
    p.draw_text_centered(d, (210, 500), "Delayed Care", p.get_font(20, semibold=True), fill=p.SLATE_TEXT)

    p.draw_round_rect(d, (405, 362, 525, 462), radius=14, fill=p.SAGE)
    p.draw_text_centered(d, (465, 336), "After", p.get_font(22, bold=True), fill=p.SAGE)
    p.draw_text_centered(d, (465, 500), "Early 24h Alert", p.get_font(20, semibold=True), fill=p.SLATE_TEXT)

    # Right: 3-Stage Scale Roadmap
    stages = [
        ("PHASE 1 · 1 DISTRICT", "Equip frontline ASHA & health workers", "Validate accuracy & clinician handoffs", p.CORAL, p.CORAL_SOFT, "people"),
        ("PHASE 2 · STATE NETWORKS", "Connect public clinics & stocked pharmacies", "Add local voice packs (< 15 MB each)", p.AMBER, p.AMBER_SOFT, "clinic"),
        ("PHASE 3 · EVERY PHONE", "Android Go & iOS global rollout", "Community NGO partnerships worldwide", p.SAGE, p.SAGE_SOFT, "gps"),
    ]

    f_st = p.get_font(26, bold=True)
    f_sd = p.get_font(22, semibold=True)
    for i, (tag, line1, line2, accent, soft, kind) in enumerate(stages):
        y0 = 16 + i * 194
        y1 = y0 + 172
        p.draw_shadow_card(d, (695, y0, 1675, y1), radius=26, fill=p.CARD_WHITE, outline=p.BORDER_WARM, border_width=3)
        p.draw_round_rect(d, (715, y0 + 18, 860, y1 - 18), radius=20, fill=soft)
        icx, icy = 788, (y0 + y1) // 2
        if kind == "people":
            p.icon_people(d, icx, icy, 42, accent)
        elif kind == "clinic":
            p.icon_clinic(d, icx, icy, 42, accent)
        else:
            p.icon_gps_pin(d, icx, icy, 42, accent)

        d.text((895, y0 + 22), tag, font=p.get_font(20, bold=True), fill=accent)
        d.text((895, y0 + 60), line1, font=f_st, fill=p.TEAL_DEEP)
        d.text((895, y0 + 108), line2, font=f_sd, fill=p.SLATE_TEXT)

    save_hi_res(img, OUT_DIR / "slide5_impact.png")


# ---------------------------------------------------------------------------
# SLIDE 6: ASK & NEXT STEPS
# ---------------------------------------------------------------------------
def build_slide6() -> None:
    img, d = make_canvas()

    pillars = [
        ("Community Partnerships", "Co-deploy with rural NGOs &\ndistrict health programs", p.CORAL, p.CORAL_SOFT, "people"),
        ("500-User Pilot", "12-week field validation on\nAndroid Go & iOS phones", p.AMBER, p.AMBER_SOFT, "gps"),
        ("Clinician Oversight", "Human nurse or doctor reviews\nevery urgent escalation", p.SAGE, p.SAGE_SOFT, "clinic"),
        ("Encrypted Privacy", "On-device AES storage; zero cloud\nupload without user consent", p.BLUE_TRUST, p.BLUE_SOFT, "lock"),
    ]

    f_t = p.get_font(30, bold=True)
    f_d = p.get_font(23, semibold=True)

    positions = [
        (25, 16, 825, 282),
        (875, 16, 1675, 282),
        (25, 314, 825, 580),
        (875, 314, 1675, 580),
    ]

    for (x0, y0, x1, y1), (title, desc, accent, soft, kind) in zip(positions, pillars):
        p.draw_shadow_card(d, (x0, y0, x1, y1), radius=28, fill=p.CARD_WHITE, outline=p.BORDER_WARM, border_width=3)
        icx, icy = x0 + 106, (y0 + y1) // 2
        p.draw_icon_circle(d, icx, icy, 62, soft, outline=accent, width=4)
        if kind == "people":
            p.icon_people(d, icx, icy, 42, accent)
        elif kind == "gps":
            p.icon_gps_pin(d, icx, icy, 42, accent)
        elif kind == "clinic":
            p.icon_clinic(d, icx, icy, 42, accent)
        else:
            p.icon_lock(d, icx, icy, 40, accent)

        d.text((x0 + 195, y0 + 58), title, font=f_t, fill=p.TEAL_DEEP)
        d.multiline_text((x0 + 195, y0 + 116), desc, font=f_d, fill=p.SLATE_TEXT, spacing=10)

    save_hi_res(img, OUT_DIR / "slide6_ask.png")


if __name__ == "__main__":
    build_slide1()
    build_slide2()
    build_slide3()
    build_slide4()
    build_slide5()
    build_slide6()
    print("Generated all 6 1700x600 visual assets in", OUT_DIR)
