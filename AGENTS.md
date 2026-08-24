# Agent Instructions

## Implementation Strategy

Generate code incrementally, one component at a time. Avoid generating an entire module in a single response.

Default sequence for a new feature:
1. Create/extend domain models.
2. Implement one unit of logic (e.g. one service method or calculator).
3. Write unit tests for it.
4. Wait for review before proceeding.
5. Repeat for the next unit.
6. Finally, wire it into the orchestrator/route.

Do not skip ahead to later steps without confirmation, even if the full solution seems obvious.

## Environment

- Local stack runs via Docker Compose: `docker compose up -d`
- Backend service name: [fill in, e.g. `api`]
- Celery worker service name: [fill in, e.g. `worker`]
- Frontend dev server: [fill in, e.g. `npm run dev` inside `frontend/`]

## Verifying changes

Run these before considering a task complete — don't just assert the code is correct:

- Backend tests: `docker compose exec [api-service] pytest`
- Backend lint/type-check: [fill in, e.g. `ruff check .` / `mypy .`]
- Frontend tests: [fill in, e.g. `npm test` inside `frontend/`]
- Frontend lint/type-check: [fill in, e.g. `npm run lint` / `tsc --noEmit`]
- New/changed DB models: generate and show the Alembic migration — `alembic revision --autogenerate -m "<description>"` — do not apply it automatically.

If a command fails, fix the code and re-run rather than reporting the task as done.

## Task boundaries

- Only modify files required for the current task. Don't refactor unrelated code in the same change.
- If a task touches a Celery task's signature, check for other callers/queued tasks using the old signature before changing it.
- If a task requires context you can't see (a related service, an external caller, an undocumented convention), stop and ask rather than assume.
- Stay within the current implementation step from the sequence above; don't pre-emptively implement later steps "while you're in there."