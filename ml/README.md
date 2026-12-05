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

Training orchestration, dataset adapters, and evaluation pipelines remain future work pending dataset provenance and label-policy review.
