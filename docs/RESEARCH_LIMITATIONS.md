# Research Use, Safety, and Limitations

## Intended use

MedVision AI is intended for educational and research exploration of chest X-ray image classification, model evaluation, and explainability methods.

It is not a medical device and is not clinically validated. It must not be used to diagnose, triage, screen, or make treatment decisions.

## Prediction limitations

- Model scores are outputs of a statistical model, not confirmed diagnoses.
- Performance on a research dataset does not establish performance in a hospital or on a different population.
- Dataset labels may be noisy, incomplete, uncertain, or based on report-derived annotations.
- Class imbalance can make aggregate metrics misleading.
- A threshold selected on one dataset may not transfer to another.
- Calibration and uncertainty estimates do not guarantee correctness.
- Image acquisition, view position, equipment, preprocessing, and population differences can affect outputs.

## Explainability limitations

Grad-CAM highlights image regions that influence a selected model score under a particular method. A heatmap:
- Does not prove clinical reasoning.
- Does not prove disease localization.
- Does not establish causality.
- Does not validate the prediction.
- Can be unstable or misleading.

Always show the selected model, target class, and explanation method. Preserve access to the original image and provide a clear limitations statement.

## Dataset governance

Before using any dataset:
1. Verify source, license, access terms, and permitted use.
2. Review label definitions and uncertainty conventions.
3. Identify patient-level grouping information.
4. Inspect duplicates and possible leakage.
5. Document missing labels and class distributions.
6. Record dataset version and preprocessing decisions.
7. Respect any data-use agreement and redistribution restrictions.

Do not commit downloaded datasets or patient images to this repository.

## Privacy and security

Medical images may contain identifying information even when obvious names are removed. DICOM metadata can contain protected or identifying fields. Use private storage, access controls, short-lived signed URLs, metadata review, and documented retention/deletion processes.

Do not use real patient information in demos, screenshots, logs, or public issue reports.

## Communication requirements

The interface and generated reports must state that:
- The platform is for research and education only.
- Outputs are not medical diagnoses.
- The model may be wrong.
- Grad-CAM is not proof of disease localization or reasoning.
- Clinical decisions must not be based on this prototype.

## Evidence policy

Never invent dataset sizes, model performance, validation results, API responses, or screenshots. Clearly distinguish measured results, illustrative examples, and placeholder/demo content.
