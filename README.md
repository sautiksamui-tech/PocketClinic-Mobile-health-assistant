# PocketClinic: Offline AI Health Companion for Every Phone

A 6-slide HealthTech hackathon pitch deck, timed speaker notes (60–90s total), and one-page accessibility reference sheet for **PocketClinic** — an offline-first, voice-and-icon mobile triage companion built for zero-literacy users, disabilities, and Android Go devices.

> **Safety Positioning:** *Triage support, not diagnosis.* Every urgent case escalates to a human clinician.

## Deliverables

- **[`PocketClinic_Pitch_Deck.pptx`](PocketClinic_Pitch_Deck.pptx)** — 6-slide widescreen deck (`13.333" × 7.5"`), warm high-contrast palette, ≤25 words per slide body, ≥28pt body typography, animated zero-literacy walkthrough on Slide 2, `"Triage support, not diagnosis."` footer on every slide, and embedded speaker notes.
- **[`SPEAKER_NOTES.md`](SPEAKER_NOTES.md)** — Timed 60–90 second pitch script (185 words total, ~82 seconds at 135 WPM).
- **[`ACCESSIBILITY_SUMMARY.md`](ACCESSIBILITY_SUMMARY.md)** & **[`PocketClinic_Accessibility_OnePager.pdf`](PocketClinic_Accessibility_OnePager.pdf)** — One-page judge reference mapping illiterate, visual, hearing, motor, and low-end/low-data requirements to concrete UX and engineering choices.

## Slide Overview

1. **Problem:** 3B+ people far from care; low literacy; early danger signs missed; triage-only safety framing.
2. **Solution:** Voice-first, icon-based offline triage + phone mockup + animated 3-step walkthrough (`Tap → Speak → Act`) + TalkBack/VoiceOver, high contrast, large targets, vibration, and switch access.
3. **Live Demo Storyboard:** 4-screen Airplane Mode flow turning a 10-second cough into a *"Clinic within 24 hours"* alert and clinician handoff.
4. **Mobile Stack:** One unified sensor-to-task visual covering Camera, Microphone, Front Camera, Motion Sensors, Offline GPS, Push Alerts, Quantized On-Device AI (Android Go), and Encrypted Local Vault.
5. **Impact & Scale:** Launch with frontline health workers in 1 district, tracking fewer missed danger signs per 1,000 users, scaling via state health networks.
6. **Ask & Next Steps:** Community health partnerships, 12-week 500-user pilot, human clinician oversight, and encrypted local-first privacy.

## Rebuilding Locally

```bash
pip install python-pptx pillow
python generate_assets.py
python build_deck.py
python generate_onepager_pdf.py
```
