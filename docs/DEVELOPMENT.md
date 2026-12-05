# Development Guide

## Current implementation status

The repository now contains a Next.js App Router frontend shell, FastAPI development API, and initial PyTorch research utilities. Authentication, database persistence, private object storage, durable jobs, model training orchestration, and deployment remain unimplemented.

## Local setup

### Frontend
```bash
cd frontend
npm install
npm run dev
```
Open http://localhost:3000.

### Backend
```bash
cd backend
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open http://localhost:8000/docs for the local API schema.

### Backend tests
```bash
cd backend
pytest -q
```

### ML utilities
Install a PyTorch/Torchvision build appropriate for your CPU or CUDA environment, then install the package and test dependencies:
```bash
cd ml
pip install -e .
pip install -r requirements.txt
pip install pytest
pytest -q
```

No dataset or trained checkpoint is included.

## Implemented behavior

- Dashboard and navigation pages use explicit empty states rather than fabricated research metrics.
- Image analysis UI can call the development validation endpoint.
- `POST /api/v1/images/validate` checks JPEG, PNG, or WEBP file content in memory. It does not persist, authenticate, or infer.
- ML utilities include patient-group splitting, masked multi-label metrics, a masked BCE training epoch helper, candidate grayscale ResNet50/DenseNet121 architectures, checkpoint loading, and Grad-CAM.

## Known development limitations

The API is not production-ready. It has no authentication, authorization, persistent storage, rate limiting, durable queue, database, or audit logging. Do not expose it publicly or send patient data. The image validation page is intended for synthetic or otherwise non-identifiable sample images only.

## Code conventions

### Frontend
- Keep reusable components separate from page composition.
- Centralize API clients and request error handling as integration grows.
- Provide loading, empty, error, and success states.
- Maintain accessibility and responsive behavior.
- Clearly label sample data and never present mock values as measured experiments.

### Backend
- Keep route handlers thin and move business logic into services.
- Use Pydantic schemas and SQLAlchemy models as persistence is added.
- Add Alembic migrations only after database configuration and explicit approval.
- Enforce authentication and resource ownership before storing user data.
- Avoid leaking internal exceptions or sensitive metadata.

### Machine learning
- Separate dataset inspection, preprocessing, training, evaluation, explainability, and inference.
- Record seeds, package versions, dataset versions, split identifiers, and preprocessing versions.
- Use patient-level splits when identifiers are available.
- Keep downloaded datasets and model artifacts out of Git.
- Never claim clinical validity from retrospective research metrics.

## Configuration and secrets

- Use `.env.example` only as a safe template.
- Store real secrets locally or in the hosting provider's secret manager.
- Never expose service-role keys to browser code.
- Rotate credentials accidentally committed.

## Data handling

Treat chest X-rays and DICOM metadata as potentially sensitive. Use only datasets whose access terms permit the intended use. Do not use patient information in screenshots, fixtures, logs, or demos. Document retention and deletion behavior before introducing persistence.

## Change workflow

1. Inspect current files and repository state.
2. Define the intended scope.
3. Make the smallest coherent change.
4. Review changes for secrets, patient data, and generated artifacts.
5. Add tests alongside behavior changes.
6. Run checks only when approved.
7. Record known limitations and evidence.

## Operations requiring separate approval

Do not deploy, run shared-environment migrations, delete data, or execute destructive infrastructure operations without explicit approval. The GitHub Actions workflow is manual-dispatch only and has not been run.
