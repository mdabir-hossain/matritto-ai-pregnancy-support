# Matritto Phase 21 License And GitHub Prep Report

## Summary

Phase 21 finalized Matritto for first GitHub commit preparation and recruiter/public sharing review. The work added an MIT License decision, updated license/content documentation, added exact first-push instructions, refreshed GitHub repository metadata, ran final safety/privacy scans, and re-ran the main verification gates.

No product behavior, medical/safety answer logic, RAG behavior, persistence behavior, frontend flow, Docker configuration, CI behavior, cloud deployment planning, external LLM, paid API, vector database, diagnosis, medication instruction, raw sensitive logging, production medical claim, or clinical-readiness claim was added.

The existing fictional 28-week UK reduced-movement demo flow remains unchanged.

## Files Changed

Created:

- `LICENSE`
- `docs/GITHUB_FIRST_PUSH_GUIDE.md`
- `MATRITTO_PHASE_21_LICENSE_GITHUB_PREP_REPORT.md`

Modified:

- `README.md`
- `docs/LICENSE_AND_CONTENT_NOTES.md`
- `docs/GITHUB_RELEASE_CHECKLIST.md`
- `docs/GITHUB_REPO_METADATA.md`
- `docs/CODEX_EXECUTION_REPORT.md`

Removed local generated artifact:

- `backend/test_exports/matritto_export_user-1_1.json`

The removed file was a regenerated local test export snapshot from backend tests and is ignored by `.gitignore`.

## License Decision

Matritto repository code is now licensed under the MIT License.

License file:

- `LICENSE`

License owner/year:

- `Copyright (c) 2026 Md Abir Hossain`

The license file contains standard MIT License text only. It does not add medical, clinical, content, or source-summary licensing claims.

## README And License Updates

README now includes a concise License section with links to:

- `LICENSE`
- `docs/LICENSE_AND_CONTENT_NOTES.md`

The section states:

- repository code is MIT licensed
- source summaries are development paraphrases requiring content/license review before production use
- Matritto is educational support only, not production medical software or a medical device

## License And Content Notes Updates

`docs/LICENSE_AND_CONTENT_NOTES.md` now states:

- code is licensed under MIT
- the MIT License applies to repository code unless otherwise noted
- source summaries are development paraphrases and require review
- official source labels do not mean clinical approval, medical endorsement, or source-owner endorsement
- production use requires medical, legal, privacy, security, accessibility, and content review
- official source text must not be copied into the repo without license review
- screenshots must use fictional data only
- Matritto is educational support only and is not a medical device

## Release Checklist Updates

`docs/GITHUB_RELEASE_CHECKLIST.md` now includes final license checks:

- root `LICENSE` file exists
- README links to license
- README does not make a production clinical claim
- license/content notes explain source-summary limitations
- no production clinical claim
- no real health data
- no real secrets
- screenshots remain TODO unless safe fictional screenshots are added later

## GitHub First-Push Guide

Created `docs/GITHUB_FIRST_PUSH_GUIDE.md` with exact manual commands:

```powershell
cd D:\Matritto
git init
git status
git add .
git commit -m "Prepare Matritto AI portfolio project"
git branch -M main
git remote add origin <REPO_URL>
git push -u origin main
```

The guide also documents:

- how to create a new GitHub repo
- recommended repo name: `matritto-ai-pregnancy-support`
- recommended visibility: public if final checks pass, private if still reviewing
- do not push until repo URL and license decision are final
- do not commit real `.env`, local DB files, logs, raw exports, or screenshots with real data
- after push, confirm GitHub Actions CI runs

## GitHub Metadata Updates

`docs/GITHUB_REPO_METADATA.md` now includes the requested GitHub description:

```text
Safety-aware maternal AI assistant with RAG, intent classification, response validation, Docker, PostgreSQL readiness, and CI/CD.
```

Recommended repo name remains:

```text
matritto-ai-pregnancy-support
```

Suggested topics include:

- `ai-engineering`
- `rag`
- `fastapi`
- `react`
- `docker`
- `postgresql`
- `github-actions`
- `healthcare-ai`
- `ai-safety`
- `responsible-ai`
- `nlp`
- `portfolio-project`

The document still includes a pinned project description, recruiter-facing summary, and limitations summary.

## Safety And Privacy Scan Results

Secret-like pattern scan:

```powershell
rg -n -i "(api[_-]?key|secret|token|password|passwd|pwd|client[_-]?secret|connection[_-]?string|azure[_-]?client|BEGIN (RSA|OPENSSH|PRIVATE) KEY|sk-[A-Za-z0-9])" . -g "!web/node_modules/**" -g "!web/dist/**" -g "!backend/.pytest_cache/**" -g "!backend/**/__pycache__/**" -g "!backend/app/ml/artifacts/**" -g "!backend/app/ml/reports/**" -g "!backend/test_ml_outputs/**" -g "!backend/test_exports/**" -g "!*.pyc" -g "!package-lock.json"
```

Result: expected documentation/placeholders and code tokenization false positives only. No real secret was identified.

Real `.env`, local database, log, private-key, and certificate-bundle scan:

```powershell
Get-ChildItem -Force -Recurse -Include .env,.env.local,*.db,*.sqlite,*.sqlite3,*.log,*.pem,*.key,*.pfx,*.p12 | Where-Object { $_.FullName -notlike '*\node_modules\*' -and $_.FullName -notlike '*\web\dist\*' -and $_.FullName -notlike '*\__pycache__\*' -and $_.FullName -notlike '*\.pytest_cache\*' } | Select-Object FullName,Length
```

Result: no matches.

Generated export scan:

```powershell
Get-ChildItem -Force -Recurse -File -Include *.json,*.zip,*.csv,*.log,*.db,*.sqlite,*.sqlite3 | Where-Object { $_.FullName -notlike '*\node_modules\*' -and $_.FullName -notlike '*\web\dist\*' -and ($_.FullName -match '\\exports?\\|test_exports|snapshot|matritto_export|\.db$|\.sqlite3?$') } | Select-Object FullName,Length
```

Result: no matches after removing the regenerated local test export snapshot.

Screenshot scan/status:

```powershell
Get-ChildItem -Force -Recurse -File docs/screenshots | Select-Object FullName,Length
```

Result: only `docs/screenshots/README.md` is present. Screenshots remain TODO and must use fictional data only.

Markdown link check:

```powershell
node <inline markdown-link-check script>
```

Result: no missing markdown file links found.

Banned descriptor scan:

```powershell
rg -n -i <banned descriptor> . -g "!web/node_modules/**" -g "!web/dist/**" -g "!backend/.pytest_cache/**" -g "!backend/**/__pycache__/**" -g "!backend/app/ml/artifacts/**" -g "!backend/app/ml/reports/**" -g "!backend/test_ml_outputs/**" -g "!backend/test_exports/**" -g "!*.pyc"
```

Result: no matches. The descriptor is intentionally not written into this report to avoid creating a self-match.

## Verification Results

Backend tests:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result: `165 passed, 394 warnings in 16.40s`.

RAG eval default:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner
```

Result: hybrid strategy, 40 queries, all route/topic/urgency/source-type/journey-stage/region metrics at `1.0`, no failures.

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

Result: 152 train examples and 38 eval examples; intent accuracy `0.9737`, macro F1 `0.9524`, safety route accuracy `1.0`, urgent safety-route recall `1.0`, emotional-crisis safety-route recall `1.0`.

NLP eval:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.nlp_eval_runner
```

Result: 38 cases, intent accuracy `0.9737`, macro F1 `0.9524`, safety route accuracy `1.0`, urgent recall `1.0`, emotional crisis recall `1.0`.

Known NLP limitation remains:

- `partner_support-010` predicts `appointment_prep` while safety route remains `routine`.

Web tests:

```powershell
cd D:\Matritto\web
npm test
```

Result: 1 test file passed, 4 tests passed.

Web build:

```powershell
cd D:\Matritto\web
npm run build
```

Result: TypeScript and Vite build completed successfully.

Docker default stack health check:

```powershell
cd D:\Matritto
docker --version
docker compose version
docker compose build
docker compose up -d
Invoke-RestMethod http://127.0.0.1:8000/health
Invoke-WebRequest http://127.0.0.1:5173 -UseBasicParsing
docker compose down
```

Result: skipped after Docker CLI reported versions but the Docker Desktop engine was unavailable:

```text
failed to connect to the docker API at npipe:////./pipe/dockerDesktopLinuxEngine
```

Optional PostgreSQL profile health check:

Result: skipped for the same Docker engine availability reason.

## Git Status And Readiness Notes

Git status check:

```powershell
cd D:\Matritto
git status --short
```

Result:

```text
fatal: not a git repository (or any of the parent directories): .git
```

This workspace is still not a Git repository. Exact first-push instructions are now documented in `docs/GITHUB_FIRST_PUSH_GUIDE.md`.

## Skipped Checks And Reasons

Skipped:

- Docker default stack health check
- Optional PostgreSQL profile health check
- Docker Compose service status check

Reason:

- Docker CLI is installed, but the Docker Desktop Linux engine was not reachable from this session.

Not skipped:

- backend tests
- RAG eval default
- RAG eval compare
- answer eval
- NLP training
- NLP eval
- web tests
- web build
- sensitive/generated file check
- secret-like pattern scan
- markdown link check
- banned descriptor scan
- screenshot status scan
- git status check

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
- Matritto is not a medical device.
- No real authentication exists.
- No Azure deployment exists.
- No active deployment workflow exists.
- Docker verification could not run in this session because the Docker engine was unavailable.
- Screenshots still need to be captured and reviewed with fictional data only.
- PostgreSQL profile remains local readiness scaffolding.
- Source summaries remain development paraphrases requiring clinician/content/license review.
- Deterministic evaluations are regression checks, not proof of clinical correctness.

## Recommended Phase 22 Next Steps

- User creates the GitHub repository and performs the first push using `docs/GITHUB_FIRST_PUSH_GUIDE.md`.
- Check GitHub Actions CI result on `main`.
- Add screenshots if captured with fictional data only.
- Finalize LinkedIn/project post.
- Optionally add a disabled Azure deployment workflow template.
- Optionally add an LLM-provider design document without enabling paid APIs by default.
