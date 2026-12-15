"""Verify all hackathon deck constraints directly on PocketClinic_Pitch_Deck.pptx."""

from pathlib import Path
from pptx import Presentation

PPTX_PATH = Path(__file__).parent / "PocketClinic_Pitch_Deck.pptx"


def main() -> None:
    prs = Presentation(PPTX_PATH)
    assert len(prs.slides) == 6, f"Expected 6 slides, got {len(prs.slides)}"

    total_note_words = 0
    for idx, slide in enumerate(prs.slides, start=1):
        text_boxes = [sh for sh in slide.shapes if sh.shape_type == 17]  # TEXT_BOX
        pictures = [sh for sh in slide.shapes if sh.shape_type == 13]  # PICTURE

        assert len(pictures) == 1, f"Slide {idx}: expected 1 key visual picture, got {len(pictures)}"
        assert len(text_boxes) == 4, f"Slide {idx}: expected title, body, footer, slide_num boxes, got {len(text_boxes)}"

        title_tf = text_boxes[0].text_frame
        body_tf = text_boxes[1].text_frame
        footer_tf = text_boxes[2].text_frame

        # Check body font size >= 28pt and word count <= 25
        body_text = body_tf.text.strip()
        body_words = [w for w in body_text.replace("\n", " ").split(" ") if w.strip()]
        assert len(body_words) <= 25, f"Slide {idx}: body has {len(body_words)} words (>25): {body_text}"

        for para in body_tf.paragraphs:
            for run in para.runs:
                assert run.font.size.pt >= 28, f"Slide {idx}: body font size {run.font.size.pt}pt < 28pt"

        # Check mandatory footer
        assert footer_tf.text.strip() == "Triage support, not diagnosis.", (
            f"Slide {idx}: footer mismatch: {footer_tf.text!r}"
        )

        # Check speaker notes
        notes_text = slide.notes_slide.notes_text_frame.text.strip()
        assert notes_text, f"Slide {idx}: missing speaker notes"
        spoken_lines = " ".join(notes_text.split("\n")[1:])
        note_words = len([w for w in spoken_lines.split(" ") if w.strip()])
        total_note_words += note_words

        print(
            f"PASS Slide {idx}: title='{title_tf.text.strip()}', "
            f"body_words={len(body_words)}/25, body_font>=28pt, "
            f"footer=OK, visual=1, note_words={note_words}"
        )

    est_sec = round(total_note_words / 2.25)
    assert 60 <= est_sec <= 90, f"Estimated speaker time {est_sec}s outside 60-90s window"
    print(f"ALL CHECKS PASSED: 6 slides, {total_note_words} speaker words (~{est_sec}s at 135 WPM)")


if __name__ == "__main__":
    main()
