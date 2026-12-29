# Learnora
Offline, voice-first AI tutor: generate online once, teach offline forever.

## Decisions
- Chapter: Class 10 Science, human eye / optics (diagram-heavy). Pick the exact chapter from your textbook.
- Content LLM: Gemini (multimodal). TTS: Google Cloud TTS ta-IN. Check current quotas and Tamil quality yourself.
- Language: Tamil + Tanglish. Pipeline is language-agnostic.
- Delivery: software only. PWA on GitHub Pages (HTTPS); works offline after the first load.
  Settings > Pages > Deploy from a branch > main, / (root).

## Run
    python3 server/server.py          # local testing: http://localhost:8000
    node app/engine.test.js           # engine tests
    pip install google-genai && export GEMINI_API_KEY=...
    python3 pipeline/generate.py pages/ --chapter eye   # writes content/pack.json

## Rules
- Generated content is DRAFT until a native speaker reviews it; log every fix in eval/review_log.csv.
- Never commit API keys. State clearly which results came from proxy participants.
