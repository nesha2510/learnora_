# Role C: Hosting, engine, docs and demo lead
Own: server/, docs/, demo/, README, repo hygiene. Do not edit pipeline/ or app/ except engine tests.
1. FIRST fix HTTPS: service workers and PWA install fail on http://<lan-ip>. Make server/server.py (or a small
   Caddy/mkcert setup) serve HTTPS on the hotspot with a locally generated certificate, one-command script, and a short doc on
   trusting the certificate on Android. Document the fallback Chrome flag "unsafely-treat-insecure-origin-as-secure".
   Verify on localhost with tests. Phone steps are HUMAN-REQUIRED.
2. Hotspot scripts for a Windows laptop and a Raspberry Pi (NetworkManager or hostapd), with a password.
3. Teacher page: reads anonymous progress, shows a concept-by-student heatmap and the most common misconception tags.
4. docs/privacy_and_responsible_ai.md: no accounts, local-first data, anonymous ID, read-only content, hotspot password, no
   personal data; grounding with source pages, human review log, back-translation, draft labelling, known limits, what was
   and was not validated (no blind learners).
5. docs/architecture.mmd (Mermaid) exported to PNG: pipeline, pack, offline server, phone, teacher page.
6. PPT with python-pptx, 12 slides: title; learner and barrier; why existing tools fall short; solution and features;
   architecture; GenAI components; data and processing; prototype screenshots; security, privacy, responsible AI;
   evaluation (chart from real results only, else a placeholder); scalability; limits, next steps, team.
7. demo/script.md (3-5 min) with a shot list, an ffmpeg command to compress to under 100 MB, and a final checklist
   (repo public, README with setup and limits, no secrets, video plays, links work).
8. Simple CI: run engine tests and schema validation on each push.
HUMAN-REQUIRED for this role: creating the GitHub repo, trusting the certificate on a phone, recording screen and voice,
the final upload by the Team Lead.
