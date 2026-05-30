# Matritto Phase 20 Public Repo Readiness Report

## Summary

Phase 20 prepared Matritto for safer public GitHub and recruiter review. The work focused on repository hygiene, generated artifact policy, release checklist hardening, GitHub metadata suggestions, license/content notes, documentation consistency, and final verification.

No product behavior, medical/safety answer logic, RAG logic, persistence logic, frontend flow, cloud deployment, external LLM, paid API, or vector database was added.

The fictional 28-week UK reduced-movement demo flow remains unchanged.

## Files Changed

Created:

- `docs/GITHUB_REPO_METADATA.md`
- `docs/LICENSE_AND_CONTENT_NOTES.md`
- `MATRITTO_PHASE_20_PUBLIC_REPO_READINESS_REPORT.md`

Modified:

- `.gitignore`
- `README.md`
- `docs/GITHUB_RELEASE_CHECKLIST.md`
- `docs/CODEX_EXECUTION_REPORT.md`

Removed local generated/sensitive artifacts:

- `matritto.db`
- `backend/matritto.db`
- `web/.env.local`
- `backend/test_exports/matritto_export_user-1_1.json`

These removed files were local generated artifacts or local environment state, not source code.

## Public Repo Safety Audit Result

Audit checks covered:

- real secrets
- API keys
- real `.env` files
- local database files
- generated export snapshots
- log/private key file patterns
- screenshots
- generated dependency/build/cache folders
- ML artifacts and reports

Result:

- No real `.env` file remains outside example files.
- No local SQLite database files remain.
- No generated export snapshots remain.
- No screenshot files are present beyond the placeholder `docs/screenshots/README.md`.
- No real health data or personal user data was found.
- `web/node_modules`, `web/dist`, Python bytecode, pytest cache, and ML artifacts are local generated outputs and are covered by `.gitignore`.
- `.gitignore` was expanded for common local/security artifacts: logs, SQLite variants, private-key/certificate bundle extensions.

## Generated Artifact Decision

Commit:

- source code
- docs
- tests and fixtures
- seed corpus development summaries
- source registry metadata
- Dockerfiles and Compose config
- GitHub Actions CI workflow
- safe `.env.example` files

Regenerate by command and ignore:

- local NLP classifier artifact: `backend/app/ml/artifacts/intent_safety_classifier.joblib`
- local ML reports: `backend/app/ml/reports/intent_safety_metrics.json`, `backend/app/ml/reports/intent_safety_report.md`
- `web/dist`
- Python bytecode
- pytest cache
- local SQLite databases
- local export snapshots
- `web/node_modules`

ML recommendation:

- Keep the classifier artifact and reports ignored for public repo cleanliness.
- Regenerate them with:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.ml.intent_classifier.train_intent_classifier
```

This preserves demo reproducibility without committing generated model files.

## README And Documentation Updates

README updates:

- Updated latest verification wording from Phase 18 to Phase 20.
- Added optional PostgreSQL profile verification to the evaluation summary.
- Added links to GitHub repository metadata and license/content notes.

Documentation consistency:

- Markdown link check found no missing internal file links.
- Screenshot docs remain honest: screenshots are not included yet.
- Azure docs still say deployment is planned, not implemented.
- Hosted-demo docs still recommend against unrestricted public symptom entry.

## GitHub Metadata Suggestions

Created `docs/GITHUB_REPO_METADATA.md` with:

- recommended repository name
- alternatives
- short GitHub description
- long tagline
- suggested topics/tags
- pinned-project description
- recruiter-facing summary
- limitations summary

Preferred repository name:

```text
matritto-ai-pregnancy-support
```

## Release Checklist Updates

Updated `docs/GITHUB_RELEASE_CHECKLIST.md` with final checks for:

- secrets and environment files
- generated files
- Docker checks
- CI checks
- screenshots
- README/docs
- medical safety disclaimer
- no real health data
- no production or clinical-readiness claims
- source/content review limitation
- license decision reminder
- known limitations to keep visible

## License And Content Notes

Created `docs/LICENSE_AND_CONTENT_NOTES.md`.

It documents:

- no license has been selected yet
- add a license before broad public reuse
- source summaries are development paraphrases
- official source labels do not mean clinical approval or endorsement
- no official source text should be copied without license review
- production use requires medical, legal, privacy, security, accessibility, and content review
- screenshots must use fictional data only

## Screenshot Status

Screenshots are not included yet.

Current folder status:

- `docs/screenshots/README.md` exists as a placeholder.
- Expected PNG screenshot files are not present.

README and case study still describe screenshots as TODO only. No screenshot claim was added.

## Verification Results

Backend tests:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result: `165 passed, 394 warnings in 3.74s`.

RAG eval default:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner
```

Result: hybrid strategy, 40 queries, all current route/topic/urgency/source-type/journey-stage/region metrics at `1.0`, no failures.

RAG eval compare:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner --compare
```

Result: keyword and hybrid all current metrics at `1.0`; BM25 retained the known `urgent-003` topic/source-type miss.

Answer eval:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.answer_eval_runner
```

Result: 30 cases, all current rates at `1.0`, no failures.

NLP training:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.ml.intent_classifier.train_intent_classifier
```

Result: intent accuracy `0.9737`, macro F1 `0.9524`, safety-route accuracy `1.0`, urgent safety-route recall `1.0`, emotional-crisis safety-route recall `1.0`.

NLP eval:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.nlp_eval_runner
```

Result: 38 cases, intent accuracy `0.9737`, macro F1 `0.9524`, safety-route accuracy `1.0`, urgent recall `1.0`, emotional-crisis recall `1.0`. Known `partner_support-010` intent miss remains with routine safety route.

Web build:

```powershell
cd D:\Matritto\web
npm run build
```

Result: Vite build completed successfully.

Web tests:

```powershell
cd D:\Matritto\web
npm test -- --run
```

Result: 1 test file passed, 4 tests passed.

Docker default stack:

```powershell
cd D:\Matritto
docker compose build
docker compose up -d
Invoke-RestMethod http://127.0.0.1:8000/health
Invoke-WebRequest http://127.0.0.1:5173 -UseBasicParsing
docker compose down
```

Result: backend and web images built, backend health returned `ok` for `matritto-backend`, frontend returned `200`, and the stack stopped cleanly.

Optional PostgreSQL profile:

```powershell
cd D:\Matritto
$env:DATABASE_URL="postgresql+psycopg://matritto:matritto_dev_password@matritto-postgres:5432/matritto"
docker compose --profile postgres config
docker compose --profile postgres build
docker compose --profile postgres up -d matritto-postgres
docker compose --profile postgres run --rm matritto-backend python -m alembic upgrade head
docker compose --profile postgres up -d matritto-backend matritto-web
Invoke-RestMethod http://127.0.0.1:8000/health
Invoke-WebRequest http://127.0.0.1:5173 -UseBasicParsing
Remove-Item Env:\DATABASE_URL -ErrorAction SilentlyContinue
docker compose --profile postgres down
```

Result: Compose config rendered, images built, PostgreSQL profile started, Alembic used `PostgresqlImpl`, backend health returned `ok` for `matritto-backend`, frontend returned `200`, and the profile stack stopped cleanly.

Local sensitive/generated file check:

```powershell
Get-ChildItem -Force -Recurse -Include .env,.env.local,*.db,*.sqlite,*.sqlite3,*.log,*.pem,*.key,*.pfx,*.p12 | Where-Object { $_.FullName -notlike '*\node_modules\*' } | Select-Object FullName,Length
```

Result: no matching files after cleanup.

Markdown link check:

```powershell
node <inline markdown-link-check script>
```

Result: no missing markdown file links found.

Banned descriptor scan:

Result: no matches after excluding generated dependency, build, cache, artifact, report, and bytecode folders. The exact searched descriptor is intentionally not written into this report to avoid creating a self-match.

Secret-like pattern scan:

```powershell
rg -n -i "(api[_-]?key|secret|token|password|passwd|pwd|client[_-]?secret|connection[_-]?string|azure[_-]?client|BEGIN (RSA|OPENSSH|PRIVATE) KEY|sk-[A-Za-z0-9])" . -g "!web/node_modules/**" -g "!web/dist/**" -g "!backend/.pytest_cache/**" -g "!backend/**/__pycache__/**" -g "!backend/app/ml/artifacts/**" -g "!backend/app/ml/reports/**" -g "!*.pyc" -g "!package-lock.json"
```

Result: expected documentation/placeholders and code-tokenization false positives only. No real secret was identified.

Docker cleanup:

```powershell
docker compose ps
```

Result: no running Compose services.

## Skipped Checks And Reasons

No required verification check was skipped.

Screenshots were not captured because no screenshot files were present and this phase did not introduce browser capture as a deliverable. Screenshot docs remain TODO-only.

## Git Readiness Notes

This workspace is not currently a Git repository.

Command run:

```powershell
cd D:\Matritto
git status --short
```

Result:

```text
fatal: not a git repository (or any of the parent directories): .git
```

Manual next commands when ready:

```powershell
git init
git status
git add .
git commit -m "Prepare Matritto AI portfolio project"
git branch -M main
git remote add origin <REPO_URL>
git push -u origin main
```

Do not run remote push commands until the repository URL, license decision, and public-release review are final.

## Safety And Privacy Preservation

- SafetyRouter and ResponseValidator were not changed.
- Reduced baby movement behavior was not changed.
- Explain Simply behavior was not changed.
- Timeline, Visit Prep, and source-label code paths were not changed.
- No raw sensitive logging was added.
- No real health data or personal data was added.
- No external LLM, paid API, vector database, real cloud deployment, real cloud secret, diagnosis, medication instruction, unsafe medical claim, production medical claim, or clinical-readiness claim was added.

## Limitations

- Matritto remains a local educational-support prototype.
- No real authentication exists.
- No Azure deployment exists.
- No active deployment workflow exists.
- No license has been selected yet.
- Screenshots still need to be captured and reviewed.
- PostgreSQL profile remains local readiness scaffolding.
- Source summaries remain development paraphrases requiring clinician/content review.
- Deterministic evaluations are regression checks, not proof of clinical correctness.

## Recommended Phase 21 Next Steps

- Capture and embed screenshots using fictional data only.
- Final GitHub initialization, commit, remote setup, and push after review.
- Finalize the LinkedIn/project post.
- Optionally add a disabled/reference-only Azure deployment workflow template.
- Create an optional LLM-provider design document without enabling paid APIs by default.
