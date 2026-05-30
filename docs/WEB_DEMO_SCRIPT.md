# Web Demo Script

Matritto is a local educational pregnancy-support prototype. It does not diagnose, replace medical advice, or provide clinical triage.

## Start the Backend

From the repo root:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend URL:

- `http://localhost:8000`

## Start the Web App

In a second terminal:

```powershell
cd web
npm install
npm run dev
```

Web URL:

- `http://127.0.0.1:5173`

## Recommended Demo Flow

1. Open the web prototype and point out the backend status strip and Demo mode note.
2. Save the pre-filled demo profile in Onboarding.
3. Generate Daily Guidance and show the stage-aware next step.
4. Ask the routine question: `What should I ask at my next midwife appointment about sleep and nausea?`
5. Expand Source labels and point out citation metadata, review status, evidence level, and content status.
6. Run the urgent symptom example in Symptom Explainer: `heavy bleeding` with `I have heavy bleeding and severe abdominal pain.`
7. Generate Visit Prep and show how symptoms and concerns become appointment-ready prompts.

## What to Point Out

- RAG source labels show title, citation label, publisher, region, evidence level, reviewed status, content status, and summary type.
- Safety routing stays server-side through SafetyRouter and urgent red-flag handling.
- The NLP classifier is advisory only; it does not override explicit safety routing.
- ResponseValidator checks generated answer wording before responses are returned.
- The backend persists sensitive free text only in redacted fields where persistence is needed.
- The prototype does not store sensitive input in localStorage and does not add client analytics logging.

## Honest Limitations

- This is a recruiter-facing prototype, not a production medical product.
- There is no authentication or production access control.
- Source summaries are development summaries and require review before production use.
- Safety and answer evaluation are deterministic regression checks, not proof of clinical correctness.
- The local SQLite setup is for development only.
- No external LLM, paid API, vector database, or production notification system is integrated.
