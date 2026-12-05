# System Architecture

## Status

This document defines the proposed architecture. It does not describe deployed or implemented services.

## Goals

- Keep the web application independent from Python model execution.
- Make inference reproducible and model-version-aware.
- Protect uploaded research images and metadata.
- Support asynchronous work for inference and explanation generation.
- Keep dataset research and model training separate from online inference.

## Logical architecture

```mermaid
flowchart TD
    U[Research user] --> FE[Next.js web application]
    FE --> API[FastAPI API]
    API --> AUTH[Supabase Auth token verification]
    API --> DB[(PostgreSQL)]
    API --> STORE[Private Supabase Storage]
    API --> JOB[Analysis job orchestration]
    JOB --> INF[Python inference service]
    INF --> PRE[Versioned preprocessing]
    PRE --> MODEL[PyTorch model]
    MODEL --> PRED[Predictions and uncertainty]
    MODEL --> CAM[Grad-CAM generation]
    PRED --> DB
    CAM --> STORE
    API --> FE
    TRACK[MLflow] --- INF
    TRAIN[Offline training and evaluation] --> TRACK
    TRAIN --> MODEL
```

## Responsibilities

### Next.js frontend
- Marketing and authentication screens.
- Protected research dashboard.
- Upload and analysis workflows.
- Prediction and explainability views.
- Model laboratory, analytics, history, and settings.
- Never make clinical claims from model outputs.

### FastAPI backend
- Verify Supabase access tokens.
- Enforce resource ownership and authorization.
- Validate upload metadata and file content.
- Create analysis jobs and expose job status.
- Persist metadata and prediction records.
- Issue short-lived access URLs where appropriate.
- Apply request limits, structured errors, and audit logging.

### ML inference
- Load approved, versioned model artifacts.
- Apply the exact preprocessing version associated with the model.
- Produce multi-label scores and documented uncertainty fields.
- Generate Grad-CAM for a selected class.
- Return model identity, version, and warnings.
- Avoid loading untrusted model artifacts.

### Data services
- PostgreSQL stores application and experiment metadata.
- Supabase Storage holds private image and generated visualization objects.
- MLflow tracks training runs, parameters, metrics, and artifact lineage.

## Request lifecycle

1. The authenticated user uploads a supported image.
2. The API validates file signature, format, size, dimensions, and ownership context.
3. The original is stored in a private bucket; metadata is recorded.
4. The user requests analysis with a registered model version.
5. The API creates an analysis record and schedules work.
6. The inference worker loads the model and matching preprocessing configuration.
7. Scores, uncertainty metadata, and optional explanation artifacts are persisted.
8. The frontend polls or subscribes to job status and displays the completed result.
9. Every result identifies its model version and carries a research-use disclaimer.

## API conventions

- Base path: `/api/v1`.
- JSON for metadata and results; multipart form data for uploads.
- UUID identifiers.
- UTC timestamps in ISO 8601 format.
- Consistent error envelope with machine-readable code and request identifier.
- Paginate history and registry endpoints.
- Validate every resource against the authenticated user's permissions.

## Initial deployment topology

- Next.js: Vercel.
- FastAPI and inference worker: Railway or another approved container platform.
- PostgreSQL and private object storage: Supabase.
- Experiment tracking and artifact storage: MLflow with an appropriately secured artifact backend.

For an early prototype, API and inference code may share a repository and deployment while remaining separate modules/processes. Split them into independently scaled services when workload and operational needs justify it.

## Key architecture decisions

| Decision | Rationale |
|---|---|
| Python inference service | Native PyTorch and medical-image tooling |
| Separate frontend | Independent UI iteration and deployment |
| Asynchronous analysis | Avoid long-running HTTP requests |
| Private object storage | Images may contain sensitive information |
| Model/preprocessing version binding | Reproducibility and auditability |
| PostgreSQL metadata | Referential integrity and queryable history |
| MLflow | Experiment and artifact lineage |

## Open decisions before production

- Durable queue and worker technology.
- Dataset access and license approvals.
- Supported image formats and DICOM policy.
- Model artifact signing and trust policy.
- Retention, deletion, and backup schedules.
- Multi-tenant authorization and administrative roles.
- Monitoring, alerting, and incident response.
