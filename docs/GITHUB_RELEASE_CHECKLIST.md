# GitHub Release Checklist

Use this before making Matritto public or sharing the repository with recruiters.

## Secrets And Environment

- Confirm no `.env` files are committed.
- Confirm `.env.example`, `backend/.env.example`, and `web/.env.example` contain placeholders only.
- Search for API keys, tokens, passwords, connection strings, and private credentials.
- Confirm PostgreSQL examples use development placeholders only.
- Confirm no Azure, cloud, database, or package-registry credentials are present.
- Confirm local files such as `web/.env.local` are removed or ignored before publication.

## Generated Artifacts

- Confirm `matritto.db` and other SQLite database files are not committed.
- Confirm `web/node_modules`, `web/dist`, caches, virtual environments, and Python bytecode are not committed.
- Confirm generated NLP artifacts/reports are not committed unless intentionally reviewed.
- Confirm export snapshots and test export folders are not committed.
- Confirm local ML artifacts under `backend/app/ml/artifacts/` and generated reports under `backend/app/ml/reports/` are ignored unless the team explicitly decides to publish them.
- Confirm any generated artifacts can be recreated with documented commands.

## Safety And Privacy

- Confirm the educational-support disclaimer is visible in README and user-facing safety copy.
- Confirm README does not claim production readiness.
- Confirm no real user health data, chat logs, check-ins, pregnancy records, or raw exports are included.
- Confirm source labels remain metadata-first and raw retrieved chunks are not exposed in screenshots.
- Confirm Timeline audit events are described as metadata-only.
- Confirm public docs do not claim clinical readiness, clinician approval, production triage, or emergency response.
- Confirm public demo instructions say to use fictional data only.

## Screenshots

- Capture screenshots only with fictional demo data.
- Use the filenames listed in `docs/SCREENSHOT_CHECKLIST.md`.
- Check screenshots do not show raw retrieved chunks, private data, local secrets, terminal tokens, or real paths that should not be shared.
- If screenshots are missing, keep README and case study wording as TODO.
- Confirm `docs/screenshots/README.md` remains a placeholder if screenshots are not present.

## README And Docs

- Confirm README explains the project in 60 seconds.
- Confirm README links to case study, demo script, architecture, CI/CD, Docker, safety, privacy, and screenshot checklist.
- Confirm limitations mention no real auth, no external LLM, no vector DB, no clinician-reviewed production content, and no cloud deployment.
- Confirm portfolio case study is professional and not exaggerated.
- Confirm Azure docs say deployment is planned, not implemented.
- Confirm hosted-demo docs recommend against unrestricted public symptom entry.
- Confirm `docs/LICENSE_AND_CONTENT_NOTES.md` is present and reviewed.
- Confirm README links to the root `LICENSE` file.
- Confirm README does not make a production clinical claim.

## Verification

- Run backend tests.
- Run RAG eval default.
- Run RAG eval compare.
- Run answer eval.
- Run NLP eval.
- Run web tests.
- Run web build.
- Run Docker default stack health check.
- Run optional PostgreSQL profile check if feasible.
- Run the banned descriptor scan.
- Run a secret-like pattern scan and manually review any placeholder matches.

## CI

- Confirm `.github/workflows/ci.yml` is present.
- Confirm CI passes on the intended branch.
- Confirm CI does not require secrets, paid services, external LLMs, or a vector database.
- Confirm CI does not deploy to Azure or any public host automatically.

## Source And License Review

- Confirm source registry links and citation labels are metadata only.
- Confirm development summaries are described as not clinician-reviewed production content.
- Confirm the root `LICENSE` file exists.
- Confirm code license is documented in README.
- Confirm `docs/LICENSE_AND_CONTENT_NOTES.md` explains source-summary limitations.
- Confirm official source text has not been copied without license review.
- Confirm official source labels are not described as endorsement or clinical approval.
- Confirm no real health data is present.
- Confirm no real secrets are present.
- Confirm screenshots are still TODO unless safe fictional screenshots have been added later.

## Future Issue List

- Screenshot capture and README image packaging.
- Final GitHub push after review.
- Optional disabled Azure deployment workflow template.
- Production authentication and authorization design.
- Production audit retention and access-control design.
- LLM-provider design without enabling paid APIs by default.
- Reviewed-source workflow and clinician/content review.
