## SOFTWARE ONLY (overrides anything below)
No Raspberry Pi, hotspot or local certificates. Host on GitHub Pages from the repo root. Skip role C tasks 1-3
(HTTPS server, hotspot scripts, teacher page); list teacher sync under next steps.

## SOLO MODE
One human does all three roles. You may edit any folder. Treat roles/A.md, B.md and C.md as one
combined task list and follow the order in my messages. Rule 5 (stay in your own folders) does not
apply. Keep all other rules, including "SCHEMA CHANGE:" and "HUMAN-REQUIRED:" notices. Work on main.

# Learnora: instructions for AI coding agents
Read this file fully at the start of every session. Then read your role file in roles/.

## Event and deadline
AnitaB.org India GHCI-27 Hackathon, Round 2, Problem Statement 2 (Accessible Learning). Submit Jan 1-2, 2027
(window Jan 1-3). Deliverables: PPT, 3-5 min MP4 demo (under 100 MB), GitHub repo link. Judged on: solution and
features, tech stack and architecture, GenAI components, data and processing, security/privacy/responsible AI, scalability.

## Product
Learnora: offline, voice-first AI tutor that turns a textbook chapter into an adaptive spoken lesson in the learner's
language, with diagrams described aloud. Learner: regional-language-medium student who cannot use the textbook (blind or
low vision, or dense formal language, English terms, undescribed diagrams), no tutor, basic phone, little data.
Design: "generate online once, teach offline forever".
1. Multimodal LLM (Gemini) reads page IMAGES and outputs JSON: simplified Tamil/Tanglish with English terms kept,
   layered diagram narration, formulas in words, local analogies, questions with a misconception tag on every wrong
   option plus 3 hints, a prerequisite map.
2. A native Tamil speaker reviews everything. TTS makes audio.
3. A rule-based JavaScript engine (no on-device model) runs offline inside an audio-first PWA (TalkBack-friendly),
   served from a laptop or Raspberry Pi hotspot. Progress stays on the device; anonymous sync feeds a teacher page.

## Content
Tamil Nadu Class 10 Science, Tamil medium, Unit 2 Optics, printed pages 16-32. Page images are in pages/
(p024.png to p040.png). Printed page = image number minus 8. Always store the PRINTED page in source_page.
Never use text copied from the PDF (Tamil vowel signs break). Use images only. Never ask a model to "transcribe";
ask it to explain and teach.
GOLD PACK (fully human-reviewed): G1 lenses and types (printed pp 19-23); G2 structure of the eye (Fig 2.15, image p032.png);
G3 accommodation, near and far point; G4 myopia, hypermetropia, presbyopia with lens correction.
Other concepts (#1-4, #6, #7, #10): auto-generated, labelled DRAFT.
Glossary: content/glossary_v2.csv is the single source of truth. Use the primary term; give the English term at first
mention. Fig 2.15 labels the retina "ரெட்டினா" and the pupil "கண்பாவை": say the label, then "அதாவது" and the primary term.
Style: no colours in narration, each term said once, standard spoken Tamil, sentences under 15 words.

## What exists already
pipeline/prompts.py, pipeline/generate.py (never run yet), content/pack.json (hand-written 2-concept sample, DRAFT),
app/engine.js + engine.test.js (passing), app/index.html (PWA using the device Tamil voice, no audio files yet),
app/sw.js, app/manifest.json, server/server.py (static files + POST /api/sync), eval/review_log.csv (header only).
Engine rules: +0.3 correct, +0.15 correct with a hint, -0.1 wrong, mastered at 0.8, a prerequisite below 0.5 is taught first.
Known: Figure 2.15 narration went through 3 rounds; the v3 rules are no colours, name each part in the layout, key idea
names cornea, pupil, lens, retina in order, iris described as "the coloured part that controls light" (not "muscle").

## Non-negotiable rules
1. Never fabricate evaluation numbers, reviewer approvals, quotes or test results. Use clearly marked placeholders.
2. Generated content stays reviewed=false until a human sets it. Never set reviewed=true yourself.
3. Never commit API keys. Keys live in .env (gitignored). Check for secrets before every commit.
4. When a step needs a human (real phone, Tamil reader, people, accounts, uploads), print a line starting
   "HUMAN-REQUIRED:" with exact instructions and the time it takes, then stop that task and continue with other work.
5. Stay inside your own folders (see your role file). content/schema.json is the shared contract. If you change it, print
   "SCHEMA CHANGE:" and say what changed.
6. Work in small steps. After each step: run the tests, commit with a clear message, and report in 5 lines: what changed,
   what was tested, what is broken, what is next, what needs a human.
7. Prefer fewer features that work offline over more that do not.
8. Save credits: do not re-read the whole repo each time; read only needed files; make small targeted edits; never
   load all page images at once except inside pipeline/generate.py.
9. Service workers only work on HTTPS or localhost. A plain http://192.168.x.x hotspot address breaks offline mode.
   Server work must solve this first.
10. Be honest about limits: we tested with TalkBack and a proxy pilot, not with blind learners.
Start by reading this file and your role file, summarize your understanding in 10 lines, then do task 1 only.
