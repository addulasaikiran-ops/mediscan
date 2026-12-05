# Mediscan model candidate verification and evaluation

## Decision record

- Primary research candidate: TorchXRayVision `densenet121-res224-all`.
- Baseline: TorchXRayVision `densenet121-res224-nih`.
- Status: **candidate selection only; neither checkpoint is approved for deployment**.
- No checkpoint is currently stored in this repository. Never commit model weights or patient images.

## Provenance and artifact integrity

The candidate registry in `ml/src/medvision_ml/model_registry.py` records the official TorchXRayVision model names, upstream release URLs, output labels, and training-source descriptions. The multi-dataset checkpoint is documented as trained on NIH, PadChest, CheXpert, MIMIC-CXR, Google-labelled NIH, OpenI, and RSNA-related data. The NIH checkpoint is the NIH ChestX-ray14 baseline.

The upstream release URL is a provenance pointer, not proof that a local file is authentic. The upstream model definition/release does not provide a trusted SHA-256 value in the material reviewed for this implementation. Therefore, do not invent or self-attest a digest as an upstream checksum. Obtain the artifact from the official release, establish an expected digest through an independently trusted channel, and run:

```bash
cd ml
python scripts/verify_checkpoint.py \
  --model all \
  --checkpoint /secure/model-store/densenet121-res224-all.pt \
  --expected-sha256 <trusted-64-character-sha256> \
  --output /secure/model-store/densenet121-res224-all.verification.json
```

The tool verifies byte-for-byte SHA-256 equality and records a manifest. It deliberately marks provenance as not independently established and license review as pending. A digest computed from the downloaded file itself is not an independent integrity check.

## Licensing and dataset terms

TorchXRayVision source code is Apache-2.0 and the Hugging Face model card for the multi-dataset model declares Apache-2.0. This does not automatically grant rights to every upstream checkpoint, training dataset, or derived data. Review the exact checkpoint distribution terms and each dataset's access, use, and redistribution conditions before acquisition, research use, or redistribution. In particular, MIMIC-CXR and other source datasets may have separate access requirements. Do not bundle weights into Mediscan distributions until a documented legal review is complete.

## Label mappings

The multi-dataset model has 18 trained outputs in this exact order:

1. Atelectasis
2. Consolidation
3. Infiltration
4. Pneumothorax
5. Edema
6. Emphysema
7. Fibrosis
8. Effusion
9. Pneumonia
10. Pleural_Thickening
11. Cardiomegaly
12. Nodule
13. Mass
14. Hernia
15. Lung Lesion
16. Fracture
17. Lung Opacity
18. Enlarged Cardiomediastinum

The NIH checkpoint has only the first 14 trained outputs. Its remaining four output positions are untrained and must not be exposed, scored, or interpreted. The registry exposes only those 14 valid labels for the NIH baseline.

## Preprocessing contract

TorchXRayVision's documented workflow uses its image normalization helper, `xrv.datasets.normalize(image, maxval=255)` for 8-bit image arrays, then `XRayCenterCrop()`, then `XRayResizer(224)`. This maps normalized pixels into the library's expected range and yields a single-channel tensor with shape `[1, 1, 224, 224]` after adding the batch dimension. For 16-bit/DICOM-derived arrays, maxval must reflect the actual stored pixel range and modality handling; do not blindly use 255.

The current Mediscan inference endpoint uses grayscale conversion, square padding, and [0, 1] scaling. **That pipeline is not compatible with the TorchXRayVision checkpoint contract.** Do not point the current endpoint at either candidate. A separate integration change must use the official preprocessing functions, verify supported input formats/bit depths, and test the tensor range, shape, and output label order before inference is enabled.

## Evaluation protocol

Prepare a prediction CSV with one row per image-label pair and these columns:

- `patient_id`: stable pseudonymous patient grouping key
- `image_id`: unique image identifier
- `split`: `train`, `validation`, or `test`
- `label`: exact label spelling from the selected candidate
- `target`: binary reference label (0/1), with uncertain/missing labels excluded under a documented policy
- `score`: model score in [0, 1]

Example:

```csv
patient_id,image_id,split,label,target,score
p001,img001,validation,Atelectasis,1,0.82
p002,img002,validation,Atelectasis,0,0.11
p101,img101,test,Atelectasis,1,0.74
p102,img102,test,Atelectasis,0,0.08
```

The evaluation script enforces patient-level split separation, candidate-specific labels, finite scores, and validation-only Youden-J threshold selection. It reports per-label AUROC, AUPRC, sensitivity, and specificity on the held-out test rows:

```bash
cd ml
pip install -r requirements-research.txt
python scripts/evaluate_predictions.py \
  --csv /secure/evaluation/predictions.csv \
  --model all \
  --test-dataset <independent-dataset-name> \
  --independent-test-set \
  --output /secure/evaluation/all-report.json
```

Repeat with `--model nih` on the same eligible images and reference labels for a paired comparison. The test dataset must be genuinely independent of all training sources used by the relevant checkpoint. The script cannot prove dataset independence or label quality; the study owner must document and attest those facts. Ensure no patient overlap between train, validation, and test. For multi-image patients, use patient-clustered confidence intervals in the final research report; the current utility does not calculate confidence intervals. Report sample counts and class prevalence, and conduct subgroup and calibration analysis separately before drawing conclusions.

## Approval gates

Deployment remains blocked until all are satisfied:

- Exact checkpoint artifact and independently trusted digest recorded.
- Upstream provenance and artifact-specific licensing documented.
- All underlying dataset access/use terms reviewed.
- Label order and number of trained outputs verified against the loaded model.
- Official preprocessing implemented and tested end-to-end.
- Independent patient-disjoint held-out evaluation completed for both candidates.
- Per-label metrics, uncertainty, calibration, subgroup performance, and failure analysis reviewed.
- Model card completed and research-only safeguards retained.

Neither this code nor a passing integrity/evaluation script constitutes clinical validation, regulatory clearance, or production approval.
