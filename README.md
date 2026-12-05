# MedVision AI

A research-oriented workspace for chest X-ray machine-learning experiments, model evaluation, and explainability.

> **Research use only.** This is an educational prototype, not a clinically validated diagnostic product. Outputs are not diagnoses and must never guide patient care.

## Current implementation

- Next.js research dashboard and navigation with explicit empty states (no fabricated metrics).
- FastAPI health endpoint.
- In-memory JPEG/PNG/WEBP validation endpoint; it does not store files or run inference.
- ML utilities for candidate ResNet50/DenseNet121 classifiers, deterministic grayscale resizing, trusted local checkpoint loading, and Grad-CAM.
- Initial backend and ML tests.
- Architecture, API, security, dataset-card, model-card, and research methodology documentation.
- GitHub Actions workflow for backend tests, ML tests, and frontend build.

**Not implemented yet:** authentication, database persistence, private object storage, durable job queue, trained weights, training orchestration, dataset adapters, evaluation reports, MLflow integration, or production deployment. The current API is a development scaffold and must not be exposed publicly or used with patient data.

## Repository layout

```text
frontend/          Next.js App Router research UI
backend/           FastAPI validation API and tests
ml/                PyTorch model/preprocessing/explainability utilities
docs/              architecture, research, security and API documentation
infrastructure/    local API container composition
```

## Local development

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
# Activate the virtual environment, then:
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API docs are available at http://localhost:8000/docs while running locally.

### Backend tests

```bash
cd backend
pytest -q
```

### ML utilities and tests

PyTorch/Torchvision installation depends on your CPU/CUDA environment. Install a compatible PyTorch build first, then:

```bash
cd ml
pip install -e .
pip install -r requirements.txt
pytest -q
```

No datasets or model checkpoints are provided.

## Configuration

See [.env.example](.env.example). Do not commit real credentials or populated environment files. The current validation API is intentionally in-memory and does not need storage credentials.

## Research governance

Before using any dataset, review its license, label provenance, patient identifiers, duplicates, and privacy terms. Use patient-level splits whenever identifiers are available. Do not commit images, datasets, DICOM files, checkpoints, or model artifacts.

Read:
- [System architecture](docs/SYSTEM_ARCHITECTURE.md)
- [API foundation](docs/API.md)
- [ML pipeline](docs/ML_PIPELINE.md)
- [Dataset card template](docs/DATASET_CARD.md)
- [Model card template](docs/MODEL_CARD.md)
- [Security baseline](docs/SECURITY.md)
- [Research limitations](docs/RESEARCH_LIMITATIONS.md)

## Safety

Model scores are not confirmed diagnoses. Grad-CAM is not proof of clinical reasoning or disease localization. Research-dataset performance does not establish clinical validity or generalization to clinical populations.

## License

No license has been selected. Until a license is added, do not assume this repository grants permission to reuse its contents.
