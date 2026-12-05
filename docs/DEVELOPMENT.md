# Development Guide

## Current state

The repository foundation is being established. Frontend, backend, and ML applications are not scaffolded yet. Commands in this document are conventions for future implementation, not commands that have been run.

## Planned workspace

- `frontend/`: Next.js App Router application.
- `backend/`: FastAPI service, database models, migrations, and API tests.
- `ml/`: dataset metadata, preprocessing, training, evaluation, explainability, and inference.
- `docs/`: architecture, API, security, dataset, and model documentation.
- `infrastructure/`: container and deployment configuration.

## Branch and commit conventions

Suggested branch prefixes:
- `feat/` for product features.
- `fix/` for bug fixes.
- `docs/` for documentation.
- `chore/` for maintenance.
- `research/` for ML experiments and methodology.

Use concise imperative commit messages, for example:
- `feat: add validated image upload endpoint`
- `docs: document dataset split methodology`

## Code quality conventions

### Frontend
- Use reusable components and keep page composition separate from data access.
- Centralize API clients and request error handling.
- Provide loading, empty, error, and success states.
- Keep accessibility and responsive behavior in scope from the beginning.
- Clearly label sample data; never present mock values as real experiments.

### Backend
- Keep route handlers thin.
- Put business logic in services.
- Use Pydantic schemas for request and response validation.
- Use SQLAlchemy models and Alembic migrations.
- Enforce authentication and ownership checks at the API boundary.
- Return stable error codes and avoid leaking internal exceptions.

### Machine learning
- Separate dataset inspection, preprocessing, training, evaluation, and inference.
- Record seeds, package versions, dataset versions, split identifiers, and preprocessing versions.
- Use patient-level splits when identifiers are available.
- Keep downloaded datasets and model artifacts out of Git.
- Never claim clinical validity from retrospective research metrics.

## Configuration and secrets

- Keep `.env.example` limited to variable names and safe local defaults.
- Store real secrets in local ignored environment files or the hosting provider's secret manager.
- Do not expose service-role keys to browser code.
- Rotate any credential that is accidentally committed.

## Data handling

- Treat chest X-rays and DICOM metadata as potentially sensitive.
- Use only datasets whose access terms permit the intended use.
- Do not use real patient information in screenshots, fixtures, or demos.
- Keep test fixtures synthetic or appropriately de-identified and authorized.
- Document retention and deletion behavior.

## Change workflow

1. Inspect relevant files and current repository state.
2. State the intended scope and files affected.
3. Make the smallest coherent change.
4. Review the diff for secrets, patient data, and accidental generated artifacts.
5. Add or update tests alongside behavior changes.
6. Run checks only when explicitly authorized.
7. Document known limitations and evidence.

## Operations requiring separate approval

Do not deploy, run database migrations against shared environments, delete data, or execute destructive infrastructure operations without explicit approval.
