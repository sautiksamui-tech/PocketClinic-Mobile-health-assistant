"""Assemble the 6-slide PocketClinic pitch deck (.pptx) with embedded speaker notes and strict validation."""

from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

BASE_DIR = Path(__file__).parent
ASSETS_DIR = BASE_DIR / "assets"
OUT_PPTX = BASE_DIR / "PocketClinic_Pitch_Deck.pptx"

CREAM = RGBColor(0xFA, 0xF6, 0xF0)
SAND = RGBColor(0xF2, 0xEA, 0xE0)
TEAL_DEEP = RGBColor(0x10, 0x2A, 0x30)
SLATE_TEXT = RGBColor(0x33, 0x4A, 0x50)
CORAL = RGBColor(0xD9, 0x5D, 0x39)
BORDER = RGBColor(0xDF, 0xD5, 0xC5)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

SLIDES = [
    {
        "title": "3 Billion Far From Doctors",
        "body": (
            "3B+ people live far from doctors and cannot read text-heavy apps.\n"
            "Missed danger signs delay care. Triage support only—never a diagnosis."
        ),
        "visual": "slide1_problem.png",
        "notes": (
            "[0:00-0:12 | ~28 words]\n"
            "Over 3 billion people live far from doctors, and existing health apps assume literacy and data. "
            "Early danger signs get missed—and PocketClinic bridges that gap with safe triage support, never diagnosis."
        ),
    },
    {
        "title": "PocketClinic: Offline AI Triage",
        "body": (
            "Voice-first, icon-based triage in local languages—no reading or internet.\n"
            "TalkBack, VoiceOver, high contrast, large targets, vibration, and switch access."
        ),
        "visual": "slide2_solution.gif",
        "notes": (
            "[0:12-0:26 | ~31 words]\n"
            "PocketClinic turns any basic phone into an offline, voice-and-icon triage companion. "
            "Tap once, speak in any local language, and get spoken guidance paired with high-contrast pictograms, vibration alerts, screen readers, and switch access."
        ),
    },
    {
        "title": "Demo: Cough to Care Offline",
        "body": (
            "With Airplane Mode ON, a 10-second cough becomes a \"Clinic within 24 hours\" alert.\n"
            "Urgent cases escalate to a human clinician."
        ),
        "visual": "slide3_demo.png",
        "notes": (
            "[0:26-0:40 | ~29 words]\n"
            "Here is our live flow in full Airplane Mode. "
            "A mother records a 10-second cough; our quantized on-device model flags 'Clinic within 24 hours' via voice, icon, and vibration, then maps the nearest clinician."
        ),
    },
    {
        "title": "Built for Every Phone Sensor",
        "body": (
            "Every sensor powers offline triage—with quantized AI and encrypted storage sized for Android Go."
        ),
        "visual": "slide4_stack.png",
        "notes": (
            "[0:40-0:53 | ~27 words]\n"
            "We turn built-in phone hardware into clinical triage tools: camera for wounds, mic for coughs, front cam for vitals, motion for falls, GPS for clinics—all encrypted inside an Android Go footprint."
        ),
    },
    {
        "title": "District Impact, Built to Scale",
        "body": (
            "Start with frontline workers in one district, tracking fewer missed danger signs per 1,000 users.\n"
            "Scale via state networks."
        ),
        "visual": "slide5_impact.png",
        "notes": (
            "[0:53-1:06 | ~26 words]\n"
            "We launch with frontline health workers in one district, measuring fewer missed danger signs per 1,000 users, before scaling through state health networks and global low-data Android Go packs."
        ),
    },
    {
        "title": "Join Our 500-User District Pilot",
        "body": (
            "Seeking community health partners for a 500-user pilot with clinician oversight and encrypted local data."
        ),
        "visual": "slide6_ask.png",
        "notes": (
            "[1:06-1:20 | ~28 words]\n"
            "Our ask today: community health partners for a 12-week, 500-user pilot—backed by human clinician escalation on every urgent flag and encrypted, consent-first on-device data privacy. Thank you."
        ),
    },
]


def count_words(text: str) -> int:
    return len([w for w in text.replace("\n", " ").split(" ") if w.strip()])


def add_solid_bg(slide, color: RGBColor) -> None:
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def build_deck() -> None:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    total_note_words = 0

    for idx, spec in enumerate(SLIDES, start=1):
        word_count = count_words(spec["body"])
        assert word_count <= 25, f"Slide {idx} body exceeds 25 words ({word_count})"

        slide = prs.slides.add_slide(blank_layout)
        add_solid_bg(slide, CREAM)

        # Top warm terracotta accent bar
        top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.10))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = CORAL
        top_bar.line.fill.background()

        # Title (38pt Bold)
        title_box = slide.shapes.add_textbox(Inches(0.65), Inches(0.28), Inches(12.0), Inches(0.75))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        tf_title.margin_left = tf_title.margin_top = tf_title.margin_right = tf_title.margin_bottom = 0
        p_t = tf_title.paragraphs[0]
        r_t = p_t.add_run()
        r_t.text = spec["title"]
        r_t.font.name = "Segoe UI"
        r_t.font.size = Pt(38)
        r_t.font.bold = True
        r_t.font.color.rgb = TEAL_DEEP

        # Body Text (28pt, <= 25 words)
        body_box = slide.shapes.add_textbox(Inches(0.65), Inches(1.06), Inches(12.0), Inches(1.42))
        tf_body = body_box.text_frame
        tf_body.word_wrap = True
        tf_body.margin_left = tf_body.margin_top = tf_body.margin_right = tf_body.margin_bottom = 0

        lines = spec["body"].split("\n")
        for li, line in enumerate(lines):
            p_b = tf_body.paragraphs[0] if li == 0 else tf_body.add_paragraph()
            p_b.space_after = Pt(4)
            r_b = p_b.add_run()
            r_b.text = line
            r_b.font.name = "Segoe UI"
            r_b.font.size = Pt(28)
            r_b.font.bold = False
            r_b.font.color.rgb = SLATE_TEXT

        # One Key Visual per slide (centered cleanly between body and footer)
        img_path = ASSETS_DIR / spec["visual"]
        assert img_path.exists(), f"Missing visual asset: {img_path}"
        slide.shapes.add_picture(
            str(img_path),
            Inches(0.55),
            Inches(2.56),
            width=Inches(12.23),
        )

        # Footer divider line
        div = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.65), Inches(6.98), Inches(12.03), Inches(0.02))
        div.fill.solid()
        div.fill.fore_color.rgb = BORDER
        div.line.fill.background()

        # Mandatory Footer on every slide: "Triage support, not diagnosis."
        footer_box = slide.shapes.add_textbox(Inches(0.65), Inches(7.04), Inches(9.0), Inches(0.36))
        tf_f = footer_box.text_frame
        tf_f.margin_left = tf_f.margin_top = tf_f.margin_right = tf_f.margin_bottom = 0
        pf = tf_f.paragraphs[0]
        rf = pf.add_run()
        rf.text = "Triage support, not diagnosis."
        rf.font.name = "Segoe UI"
        rf.font.size = Pt(16)
        rf.font.bold = True
        rf.font.color.rgb = CORAL

        # Slide Number right-aligned in footer
        num_box = slide.shapes.add_textbox(Inches(10.8), Inches(7.04), Inches(1.88), Inches(0.36))
        tf_n = num_box.text_frame
        tf_n.margin_left = tf_n.margin_top = tf_n.margin_right = tf_n.margin_bottom = 0
        pn = tf_n.paragraphs[0]
        pn.alignment = PP_ALIGN.RIGHT
        rn = pn.add_run()
        rn.text = f"PocketClinic  ·  {idx} / {len(SLIDES)}"
        rn.font.name = "Segoe UI"
        rn.font.size = Pt(15)
        rn.font.color.rgb = SLATE_TEXT

        # Speaker Notes
        notes_slide = slide.notes_slide
        notes_tf = notes_slide.notes_text_frame
        notes_tf.text = spec["notes"]

        spoken_lines = " ".join(spec["notes"].split("\n")[1:])
        total_note_words += count_words(spoken_lines)
        print(f"Slide {idx}: body_words={word_count}/25, speaker_words={count_words(spoken_lines)}")

    prs.save(OUT_PPTX)
    est_seconds = round(total_note_words / 2.25)  # ~135 WPM
    print(f"Saved {OUT_PPTX} | Total speaker words={total_note_words} (~{est_seconds}s at 135 WPM)")


if __name__ == "__main__":
    build_deck()
