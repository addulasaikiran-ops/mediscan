# Machine Learning Pipeline

## Current implementation
The repository provides candidate ResNet50 and DenseNet121 classifier constructors, grayscale resize/pad preprocessing, trusted local state-dict loading, raw-logit inference, and a class-conditioned Grad-CAM helper. An internal FastAPI inference service is available under `ml/src/medvision_ml/service.py`. It requires an internal bearer token and a trusted local checkpoint, validates image uploads, reports readiness, and fails closed when a trained checkpoint or label map is missing.

No dataset or checkpoint is included. TorchXRayVision `densenet121-res224-all` is now the primary research candidate and `densenet121-res224-nih` the baseline. This does not approve either artifact for deployment. The current generic service preprocessing is incompatible with TorchXRayVision and must not be used with these checkpoints. See [MODEL_EVALUATION.md](MODEL_EVALUATION.md) for checkpoint verification, licensing gates, exact label mapping, preprocessing, and paired held-out evaluation.

## Inference service configuration
Build using `ml/Dockerfile.inference`. Set `INFERENCE_API_TOKEN`, `MODEL_CHECKPOINT_PATH`, `MODEL_ARCHITECTURE`, `MODEL_LABELS_JSON`, `MODEL_VERSION`, and `MODEL_IMAGE_SIZE` only in the private inference service environment. Mount model artifacts from a trusted artifact store; never commit them to Git. The service exposes `GET /health`, `GET /ready`, and authenticated `POST /v1/predict`.

Scores are sigmoid-transformed model outputs. They are not calibrated probabilities unless a documented calibration procedure has been performed. The service returns no diagnosis, triage, or treatment recommendation.

## Candidate checkpoint verification and comparison

Install `ml/requirements-research.txt`, verify the locally obtained checkpoint against a trusted independently sourced SHA-256 using `ml/scripts/verify_checkpoint.py`, and record its manifest outside Git. The verifier intentionally leaves provenance and license review pending. Prepare one prediction CSV per candidate with patient_id, image_id, split, label, target, and score, then run `ml/scripts/evaluate_predictions.py` with `--independent-test-set`. Thresholds are selected from validation rows only. The utility checks patient split separation and reports per-label AUROC, AUPRC, sensitivity, and specificity. It does not replace independent dataset audit, confidence intervals, calibration, subgroup evaluation, or radiologist adjudication.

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
