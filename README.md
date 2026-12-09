# Comparative Land-Cover Classification at Virginia Tech

**Author:** Evan Merricks | Virginia Tech | Machine Learning, Fall 2026

## Project overview

This project investigates land-cover classification using contemporary (2023) and historical (1949) aerial imagery of Virginia Tech and surrounding Blacksburg, Virginia. It compares conventional supervised classifiers, examines temporal transfer to grayscale imagery, and explores multimodal AI as an alternative mapping approach.

## Experiments

1. **Contemporary classification:** Maximum likelihood classification (MLC), support vector machine (SVM), and k-nearest neighbors (KNN) implemented in ArcGIS Pro.
2. **Historical classification:** SVM trained on contemporary grayscale imagery and applied to 1949 imagery without historical retraining.
3. **Multimodal AI:** ChatGPT, Google Gemini, and Claude asked to classify contemporary imagery without supplied labeled training polygons.

## Main results

| Classifier | Overall accuracy | Cohen's kappa |
|---|---:|---:|
| MLC | 74.47% | 0.6344 |
| SVM | 77.00% | 0.6715 |
| KNN | 61.86% | 0.4696 |

SVM achieved the highest measured accuracy. Historical transfer showed poor visual agreement. Claude produced the most promising AI map visually, but neither historical nor AI results were independently validated quantitatively.

## Repository guide

- [Methodology](methodology.md): ArcGIS workflow, classification methods and assessment.
- [Results](results.md): Quantitative metrics and qualitative observations.
- [Prompts](prompts.md): Reconstructed AI classification instructions.
- [Future work](future_work.md): Proposed spectral-spatial Claude–SVM hybrid.

## Reproducibility and software

The original supervised experiments were performed through ArcGIS Pro's graphical tools, not a custom Python implementation. These documents describe the workflow and reported results; exact original hyperparameters and training pixel counts are not available. A separate accuracy-analysis script can reproduce metrics from the recorded confusion matrices. The proposed hybrid is not implemented in this project.

Source imagery and derived maps should only be redistributed when permitted by their applicable data terms. The repository documentation does not grant rights to third-party imagery.

## Dataset Availability

Due to the large file sizes of the original aerial imagery, full-resolution TIFF files are hosted externally rather than directly within this repository.

**Dataset download:** (https://drive.google.com/file/d/1A8BeSfQzczHiwKWv6KSr7R0HxZfUuMHr/view?usp=drive_link)

To reproduce the grayscale preprocessing procedure, download the original 2023 RGB imagery, place it in the root directory of this repository, and execute:

```bash
python code/grayscale_conversion.py 2023.tif 2023_gray.tif
```

The original spatial resolution and geographic information are retained during grayscale conversion.
