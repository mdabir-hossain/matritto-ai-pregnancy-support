# GitHub First Push Guide

Use this only after the license decision, final public-release review, and repository URL are confirmed.

## Create The GitHub Repository

1. Go to GitHub and create a new repository.
2. Recommended repository name:

```text
matritto-ai-pregnancy-support
```

3. Recommended visibility:

- Public if final safety, privacy, license, and generated-file checks pass.
- Private if screenshots, content review, license review, or public positioning are still being reviewed.

4. Do not initialize the GitHub repository with a README, license, or `.gitignore` if this local repository already contains those files.
5. Copy the repository HTTPS or SSH URL for `<REPO_URL>`.

## First Commit And Push

Run from PowerShell:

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

## Before Pushing

- Do not push until the repo URL and license decision are final.
- Do not commit real `.env` files, local database files, logs, raw export snapshots, private keys, or screenshots with real data.
- Confirm `.env.example`, `backend/.env.example`, and `web/.env.example` contain placeholders only.
- Confirm screenshots use fictional data only and do not show raw retrieved chunks, secrets, private paths, or real health information.
- Confirm Matritto is described as educational support only, not production medical software.

## After Pushing

- Open the repository's Actions tab.
- Confirm GitHub Actions CI starts on `main`.
- Confirm backend tests, RAG eval, answer eval, NLP eval, web tests/build, and Docker image build validation pass.
- If CI fails, fix the issue locally, rerun the relevant command, commit the fix, and push again.
