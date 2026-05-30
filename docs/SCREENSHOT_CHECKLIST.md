# Screenshot Checklist

Use this checklist when the environment supports safe local browser screenshots. Do not include real user data.

## Screenshot Status

Screenshots are not currently included in this repository. The expected folder is `docs/screenshots/`, and `docs/screenshots/README.md` records the placeholder status.

Do not claim screenshots are available until the files below have been captured with fictional data only:

- `01_demo_top_backend_connected.png`
- `02_ask_red_answer_card.png`
- `03_explain_simply.png`
- `04_timeline_saved_concern.png`
- `05_visit_prep_summary.png`
- `06_mobile_layout.png`

Recommended screenshots:

- Full demo top view with backend connected, safety notice, Demo mode note, and 28-week UK scenario copy.
- Ask Matritto red answer card for "My baby is moving less today. What should I do?"
- Explain Simply block showing urgent wording and "Do not wait" preserved.
- Timeline saved concern with week 28, UK, red risk, source answer ID, and edit/delete controls.
- Visit Prep care-ready summary showing "28 weeks pregnant, UK" and one deduplicated reduced-movement concern.
- Compact source labels collapsed, showing title, publisher, region, review status, and content status.
- Mobile layout showing readable forms, notices, buttons, result blocks, Timeline, Visit Prep, and source metadata.

Exact Phase 15 capture instructions:

1. Start FastAPI at `http://127.0.0.1:8000`.
2. Start the web prototype at `http://127.0.0.1:5173`.
3. Use only the fictional default demo user.
4. Confirm onboarding/daily guidance display week 28.
5. Submit the Ask Matritto default: "My baby is moving less today. What should I do?"
6. Capture the structured red answer card with compact source labels directly below.
7. Click Explain Simply and capture the simple explanation block with "Do not wait" visible.
8. Click Save to Timeline and capture Timeline with the saved concern and edit/delete controls.
9. Open the edit controls and capture the edit form.
10. Open delete confirmation and capture the confirmation state.
11. Generate Visit Prep with saved Timeline concerns included and capture the care-ready summary.
12. Repeat one mobile-width capture around 390px wide.

Suggested verification before capturing:

- Backend is running on `http://localhost:8000`.
- Web app is running on `http://127.0.0.1:5173`.
- Docker option: run `docker compose up -d` from the repository root, then capture the same local URLs.
- No raw personal or health data is entered.
- Source labels do not show raw retrieved chunk text.
- Urgent examples preserve escalation wording and do not minimize symptoms.
- Week labels are consistent across Profile, Daily Guidance, Ask Matritto, Timeline, and Visit Prep.
- Visit Prep does not repeat the same reduced-movement concern in several forms.

Phase 14 fallback note:

- Browser/screenshot tooling was not callable in the Codex session used for Phase 14.
- Verification used backend tests, deterministic evaluation runners, web build/tests, and local API checks.
- Capture these screenshots manually or in a future browser-enabled Codex session before portfolio publication.

Phase 15 fallback note:

- If browser/screenshot tooling is unavailable, do not claim screenshots were captured.
- Record the fallback verification commands and local API results in the phase report.

Phase 15.5 note:

- Source labels are intentionally compact when collapsed for screenshots.
- Expanded source labels still show detailed metadata and no raw retrieved chunk text.

Phase 16 note:

- Docker Compose maps the static web app to `http://127.0.0.1:5173` and the backend API to `http://127.0.0.1:8000`.
- The Docker flow should show the same fictional 28-week UK reduced-movement scenario as the non-Docker local demo.

Phase 17 note:

- A minimal favicon is included so `/favicon.ico` should no longer create noisy 404 logs during screenshot capture.
- The optional PostgreSQL profile should not change the visible 28-week demo flow.

Phase 18 note:

- Browser automation was not available through the current tool interface.
- Screenshots were not captured in Phase 18.
- README and case study reference screenshots as TODO only.
