# 01 — Tech stack

Every choice here is either borrowed from an existing repository of mine or explicitly
rejected. Nothing is default because it was convenient.

## Application

| Layer | Choice | Why |
|---|---|---|
| API | FastAPI + Pydantic | Same as PMAS, so patterns and code carry across projects. Typed response models are the cleanest way to make "never return a diagnosis" a structural property rather than an editorial rule |
| ORM | SQLAlchemy 2.0, typed mappings | Plain, readable, no magic. Migrations come later, via Alembic |
| Store | SQLite in development, PostgreSQL in production | A reviewer clones and runs it in one command. v0's Oracle XE requirement meant nobody could run it without a local instance |
| Templates | Jinja2, server-rendered | No build step, works offline, easy to make accessible. A SPA buys nothing here |
| Styling | Hand-written CSS on the digital-setup design tokens | Tailwind's build step is not worth it for four pages. The tokens are copied, so the look matches |
| PDF | reportlab | Reworked from v0's `pdf_service.py`, the one v0 module worth keeping |
| Tests | pytest | 17 tests at present; the triage engine and the content gate are covered first because they are the product |
| CI | GitHub Actions — ruff, content gate, tests | The content gate in CI is what makes the citation guarantee real |
| Config | pydantic-settings, `.env.example` committed, `.env` ignored | v0 committed an Oracle password and a secret key. Never again |

## Design system — borrowed from `digital-setup`

The same tokens, so the two projects read as one person's work:

```
bg        #020617      surface     #0f172a      surface-2   #111827
muted     #94a3b8      ink         #e2e8f0
display   Space Grotesk, Noto Sans Kannada
sans      Outfit, Noto Sans Kannada
```

Bilingual from the start — English and ಕನ್ನಡ, matching `digital-setup`. The comprehension
gap is partly a language gap; a tool that only speaks English does not address it.

## Documentation — borrowed from `Knowledge_OS`

- Numbered documents at `docs/00`–`04`, read in order.
- `DECISIONS.md` in the **Decision / Why / Rejected / Source** format used there.
- A glossary, because one system needs one set of words.
- The **evidence shelf** idea: named sources collected before a claim is allowed to
  publish. Here it is enforced in code, as `content/sources.yml` plus the validator.

## Rejected, and why

| Rejected | Reason |
|---|---|
| Oracle Database | Heavy, unportable, and the reason v0 could not be run by anyone else |
| A trained classifier | Accuracy against a generated dataset measures the generator. A transparent overlap score can be explained to a clinician line by line |
| Flask | FastAPI, for typed contracts and because PMAS already uses it |
| React / Vite | Four server-rendered pages. A build step is a maintenance cost with no return |
| Tailwind | Worth it on `digital-setup` (many pages, one stylesheet). Not worth it for this surface area; the tokens are copied instead |
| An LLM in the request path | A generated sentence cannot carry a per-claim citation, and an uncited clinical sentence is exactly what this project exists to avoid. If a question-answering surface is added later it must retrieve from sourced blocks and cite them |
| Docker Compose, at first | One process and one SQLite file. Add it when PostgreSQL is real |

## Deployment

`deployment_scope` defaults to `internal`. A departmental teaching tool carries little
regulatory weight; the same code on a public URL advising patients does not. Do not deploy
this publicly as clinical software.

When it is deployed, the pattern is the one already used for `digital-setup`: a small
managed host with an explicit free tier, environment variables for configuration, and the
limitations written down rather than discovered.
