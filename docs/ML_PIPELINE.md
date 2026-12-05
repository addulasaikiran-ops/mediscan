# Machine Learning Pipeline

## Current implementation
The initial package provides candidate ResNet50 and DenseNet121 classifier constructors, grayscale resize/pad preprocessing, trusted local state-dict loading, raw-logit inference, and a class-conditioned Grad-CAM helper. No dataset, trained checkpoint, training loop, evaluation report, or validated model is included.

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
