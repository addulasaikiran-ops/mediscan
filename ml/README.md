# Machine Learning Workspace

This directory contains research code. No dataset, checkpoint, or trained model is included.

## Research safeguards
- Review dataset access terms before downloading or using data.
- Keep patient-level grouping intact across splits.
- Never commit medical images, datasets, checkpoints, or model artifacts.
- Record dataset, preprocessing, code, and model versions.
- Do not report metrics until computed on documented splits.
- Model outputs are not clinical diagnoses.

## Implemented utilities
- Candidate ResNet50 and DenseNet121 multi-label classifier constructors.
- Deterministic grayscale resize/pad preprocessing.
- Local state-dict checkpoint loading.
- Raw-logit inference helper.
- Class-conditioned Grad-CAM utility.
- Internal FastAPI inference service with bearer-token protection, image validation, model readiness reporting, and fail-closed behavior when no trusted checkpoint is installed.

## Run the inference service

Build the dedicated CPU container from the repository root:

```bash
docker build -f ml/Dockerfile.inference -t mediscan-inference ml
```

Configure the variables documented in `.env.inference.example` on a private service. Mount an approved checkpoint at `MODEL_CHECKPOINT_PATH`; do not commit it to Git. Set a long random `INFERENCE_API_TOKEN` and a JSON array of label names that exactly matches the trained model output order.

The `/ready` endpoint remains false until a checkpoint, label map, and internal token are configured. `POST /v1/predict` requires the internal bearer token. It returns research scores only and intentionally provides no diagnosis or treatment interpretation.

The service currently uses grayscale square padding and scales pixel values to [0, 1]. This preprocessing must match the training pipeline before any meaningful research evaluation. Do not configure a model trained with a different preprocessing pipeline.

Training orchestration, dataset adapters, and evaluation pipelines remain future work pending dataset provenance and label-policy review. No pretrained/random initialization is exposed as a prediction service.
