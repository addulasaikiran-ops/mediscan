# Machine Learning Pipeline

## Current implementation
The repository provides candidate ResNet50 and DenseNet121 classifier constructors, grayscale resize/pad preprocessing, trusted local state-dict loading, raw-logit inference, and a class-conditioned Grad-CAM helper. An internal FastAPI inference service is available under `ml/src/medvision_ml/service.py`. It requires an internal bearer token and a trusted local checkpoint, validates image uploads, reports readiness, and fails closed when a trained checkpoint or label map is missing.

No dataset, trained checkpoint, training loop, evaluation report, or validated model is included. Therefore the inference service is not ready to produce meaningful predictions until an approved model artifact, exact label mapping, and matching preprocessing configuration are supplied.

## Inference service configuration
Build using `ml/Dockerfile.inference`. Set `INFERENCE_API_TOKEN`, `MODEL_CHECKPOINT_PATH`, `MODEL_ARCHITECTURE`, `MODEL_LABELS_JSON`, `MODEL_VERSION`, and `MODEL_IMAGE_SIZE` only in the private inference service environment. Mount model artifacts from a trusted artifact store; never commit them to Git. The service exposes `GET /health`, `GET /ready`, and authenticated `POST /v1/predict`.

Scores are sigmoid-transformed model outputs. They are not calibrated probabilities unless a documented calibration procedure has been performed. The service returns no diagnosis, triage, or treatment recommendation.

## Required research workflow
1. Confirm dataset provenance, access terms, and permitted use.
2. Inspect label schema, missing/uncertain labels, patient identifiers, and duplicates.
3. Create patient-level train/validation/test splits where identifiers permit.
4. Version preprocessing and label mapping.
5. Train baseline and candidate architectures.
6. Select thresholds using validation data only.
7. Evaluate held-out test data with per-class precision, recall, F1, sensitivity, specificity, ROC-AUC, and calibration.
8. Document uncertainty, confidence intervals where feasible, and failure cases.
9. Register artifact checksum, environment, split, and experiment lineage.
10. Publish a model card with limitations.

Do not infer a clinical diagnosis from model scores or Grad-CAM maps.
