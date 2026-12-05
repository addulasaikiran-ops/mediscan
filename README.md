# MedVision AI

Research-oriented chest X-ray analysis platform exploring multi-label deep learning, model evaluation, and explainability.

> **Research use only.** MedVision AI is an educational/research prototype, not a clinically validated diagnostic product. Outputs must not be used as medical diagnoses or as a substitute for professional medical judgment.

## Project status

The repository is being initialized. The first milestone establishes architecture, development conventions, and safety boundaries before application implementation.

## Planned capabilities

- Secure research image upload and validation
- Reproducible preprocessing and model inference
- Multi-label prediction scores with uncertainty information
- Grad-CAM explainability visualizations
- Model registry and experiment tracking
- Research history, analytics, and report export

Features are planned, not yet implemented. Do not interpret this list as a claim of working functionality.

## Proposed technology

- **Frontend:** Next.js App Router, React, JavaScript, Tailwind CSS, shadcn/ui, Framer Motion, Recharts, Lucide
- **Backend:** Python, FastAPI, Pydantic, SQLAlchemy, Alembic
- **ML:** PyTorch, Torchvision, NumPy, Pandas, scikit-learn, OpenCV, Pillow, pydicom, Captum
- **Data and infrastructure:** PostgreSQL, Supabase Auth and private Storage, MLflow, Docker, Railway, Vercel

See [System Architecture](docs/SYSTEM_ARCHITECTURE.md) and [Development Guide](docs/DEVELOPMENT.md).

## Repository layout

```text
frontend/          Next.js application (planned)
backend/           FastAPI application (planned)
ml/                datasets, preprocessing, training and inference (planned)
docs/              architecture, research and operational documentation
infrastructure/    container and deployment configuration (planned)
```

## Development principles

1. Inspect existing files before modifying them.
2. Keep model inference separate from the Next.js application.
3. Use patient-level dataset splits whenever patient identifiers are available.
4. Never fabricate metrics, datasets, API responses, or screenshots.
5. Version datasets, preprocessing, model artifacts, and experiments.
6. Treat medical images and DICOM metadata as potentially sensitive.
7. Never commit secrets, private medical images, model weights, or downloaded datasets.
8. Do not deploy or run destructive operations without explicit approval.

## Local setup

Application-specific setup instructions will be added when the frontend and backend scaffolds are introduced. Do not install dependencies or start services based on this placeholder README.

## Environment configuration

Copy `.env.example` to a local environment file only when the corresponding service integration is implemented. Populate secrets locally; never commit them.

## Research and safety

Read [Research Limitations](docs/RESEARCH_LIMITATIONS.md) before using datasets or interpreting outputs. Public research dataset performance does not establish clinical validity or generalization to clinical populations.

## License

No license has been selected yet. Until a license is added, do not assume this repository grants permission to reuse its contents.
