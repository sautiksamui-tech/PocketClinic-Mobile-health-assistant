# PocketClinic — Accessibility & Inclusive Design One-Page Summary

**Purpose:** Judge reference sheet demonstrating how PocketClinic designs *first* for users with zero literacy, sensory or motor disabilities, and low-end hardware—while maintaining strict clinical safety (*"Triage support, not diagnosis"*).

| User Group | Core Barrier | PocketClinic Design Implementation | Where Shown in Deck |
| :--- | :--- | :--- | :--- |
| **Illiterate & Low-Literacy Users** | Cannot read text menus, symptoms, or results | **Voice-first, icon-only UX:** Every screen works with zero reading using large universal pictograms, spoken voice prompts, and offline local-language text-to-speech (TTS). | **Slide 1** (gap), **Slide 2** (animated 3-step Tap → Speak → Act walkthrough & phone mockup), **Slide 3** (voice/icon flow) |
| **Visual Impairment & Low Vision** | Small text, low-contrast colors, unlabelled icons | **Full Screen-Reader & High-Contrast UI:** Native **TalkBack** (Android) and **VoiceOver** (iOS) semantics on every control, >7:1 AAA contrast palette, ≥28pt slide/UI typography, distinct icon shapes (not color-only), and ≥48dp+ touch targets. | **Slide 2** (explicitly listed on slide body + high-contrast phone mockup) |
| **Hearing Impairment & Deaf Users** | Audio-only voice prompts or TTS alerts are missed | **Multi-Sensory Alerts:** Every spoken prompt or triage alert simultaneously renders a large visual icon, text/caption badge, and a distinct **haptic vibration pattern** (e.g., triple-pulse for urgent escalation, double-pulse for 24h clinic). | **Slide 2** (Voice + Vibrate badges on phone screen), **Slide 3** (Screen 3 24h alert) |
| **Motor Impairment** | Complex multi-step gestures, typing, tiny buttons | **One-Tap, Voice-Only & Switch-Access Flows:** Entire triage flow runs hands-free by voice or via a single large tap target, with full **Android Switch Access / iOS Switch Control** focus traversal and zero time-pressured drag/pinch gestures. | **Slide 2** (one-tap/switch-access step + large full-width buttons), **Slide 4** (motion SOS) |
| **Low-End Phones & Low Data** | Limited RAM (<2 GB), small storage, zero/expensive data | **Android Go & Offline-First Footprint:** Quantized on-device models (cough/audio, vision, vitals) run in <50 MB footprint with zero internet needed (demonstrated in Airplane Mode), modular <15 MB local language voice packs, and encrypted local-only storage. | **Slide 3** (Airplane Mode demo, 0 KB data), **Slide 4** (Quantized AI + Encrypted Vault on Android Go), **Slide 5** (low-data rollout) |

---

## Judge Q&A Quick Reference (Rubric Alignment)

- **Innovation (25 pts):** Multi-modal sensor triage (camera, mic, front cam, motion, offline GPS) unified behind a zero-literacy voice + pictogram interface with zero connectivity required.
- **Mobile Relevance (25 pts):** Purpose-built for mobile hardware (Android Go & iOS); leverages 6 native device sensors/APIs plus quantized on-device inference and AES-encrypted local storage.
- **Feasibility (25 pts):** Quantized edge models fit within low-RAM Android Go budgets; 12-week, 500-user district pilot validates real-world sensitivity/specificity with mandatory human clinician review on red/amber escalations.
- **Real-World Impact (25 pts):** Addresses 3B+ underserved people; primary north-star metric tracks **fewer missed danger signs per 1,000 users** starting with frontline ASHA/community health workers in one district.
