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

## TorchXRayVision research candidates

Mediscan now tracks `densenet121-res224-all` as the primary research candidate and `densenet121-res224-nih` as the 14-label baseline. This is a research selection only; neither checkpoint is approved for deployment. See [MODEL_EVALUATION.md](../docs/MODEL_EVALUATION.md) for provenance, licensing, exact labels, preprocessing, checkpoint integrity verification, and the comparative evaluation protocol.

Install research-only dependencies with `pip install -r requirements-research.txt`. The checkpoint verifier requires an independently trusted SHA-256; it does not invent a digest or claim that matching bytes prove provenance. The evaluation script requires a patient-disjoint CSV and an explicit `--independent-test-set` attestation. It selects thresholds on validation data only and reports held-out metrics. It does not compute confidence intervals, calibration, subgroup analyses, or prove that the test cohort is independent.

**Important compatibility block:** the current FastAPI endpoint still uses generic grayscale padding and [0, 1] scaling. That is not the TorchXRayVision preprocessing pipeline. Do not configure either TorchXRayVision candidate in the current endpoint. Integrate `xrv.utils.normalize`, `XRayCenterCrop`, and `XRayResizer(224)` with input-depth tests before enabling inference. No model checkpoint is bundled in this repository.
