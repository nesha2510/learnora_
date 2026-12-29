# Role A: Content and evaluation lead
Own: pipeline/, content/, eval/. Do not edit app/ or server/.
1. Write content/schema.json (JSON Schema for a concept pack: explain_ta simple/standard, analogy, layered diagram
   narration {overview_30s, layout[], labels[]}, formula_ta in words, reteach map, questions with misconception tags,
   hints_ta x3, source_page, reviewed, status) and a validator script. Print "SCHEMA CHANGE:" when done.
2. Upgrade pipeline/generate.py: load GEMINI_API_KEY from .env, read page images, process G1-G4 then draft units,
   retry on invalid JSON, cache outputs, log token use. Add a glossary check that flags any science term not in
   content/glossary_v2.csv and any use of alias terms. Add back-translation and unsupported-claim checks.
3. Generate G1-G4 first, using the v3 diagram rules in AGENTS.md.
4. Build a review sheet for the Tamil reviewer (HTML or CSV, one per unit): page image, Tamil text, an "ok / fix" column
   and a correction column. Build an importer that applies corrections and logs them to eval/review_log.csv
   (date, item_id, issue_type, what_was_wrong, fix).
5. Write tts/generate_audio.py (Google Cloud TTS, Tamil, configurable) producing low-bitrate Opus/MP3 named by item id plus
   content/audio_manifest.json. Only for items with reviewed=true.
6. Evaluation harness: 20 questions from the book exercises (printed pp 29-30, 8 about diagrams). Answers from (a) plain
   machine translation or plain LLM and (b) Learnora, as a BLINDED shuffled scoring sheet (1-5 correctness and clarity).
   A script that unblinds and builds the results table and chart ONLY from the filled-in sheet. Same for the proxy pilot
   (10-question pre/post quiz: score, time, confidence).
HUMAN-REQUIRED for this role: Gemini API key, Tamil reader reviewing every gold item, blind scoring, ticking Fig 2.15 labels.
