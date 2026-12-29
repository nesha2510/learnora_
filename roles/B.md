# Role B: App and accessibility lead
Own: app/. Do not edit pipeline/ or server/. Keep engine.js changes small and covered by tests.
1. Load the pack from content/ using the schema. Play audio from audio_manifest.json; use the device voice only for
   items without audio.
2. Learner flow: welcome, 3-question diagnostic across concepts, lesson (analogy, then LAYERED diagram narration: 30-second
   overview first, "tell me more" for layout and labels), practice, an "I don't understand" button (hint 1, 2, 3, then
   re-explanation with the analogy), misconception re-teach on a wrong answer, spaced re-ask of missed questions,
   end-of-unit recap. Controls: repeat, slower, next, text size, high contrast. Visual mode shows the diagram and source page.
3. Accessibility: semantic HTML, ARIA live regions, logical focus order, targets of 64px or more, no gesture-only actions,
   prefers-reduced-motion. Run axe-core and Lighthouse and fix everything reported.
4. Offline: versioned service worker, precache shell + pack + audio of the chosen unit, a Playwright test that loads once,
   goes offline, reloads and completes a session, a "downloaded / not downloaded" state per unit and a storage size display.
5. Progress in IndexedDB or localStorage with an anonymous ID only; sync to /api/sync when online.
Never claim TalkBack support without a real-device test.
HUMAN-REQUIRED for this role: real Android phone with TalkBack, eyes-closed session, install the PWA, airplane-mode run,
check the phone's Tamil voice.
