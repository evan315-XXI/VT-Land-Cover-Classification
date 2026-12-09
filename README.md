# Comparative Land-Cover Classification at Virginia Tech

**Author:** Evan Merricks  
**Virginia Tech | Machine Learning | Fall 2026 | Group 25**

## Project Overview

This project investigates supervised machine learning and multimodal large language models (LLMs) for land-cover classification using aerial imagery of Virginia Tech and surrounding Blacksburg, Virginia. Three experiments compare traditional classifiers, investigate temporal transfer from 2023 to 1949, and explore zero-shot image classification using multimodal AI.

![2023 study area](results/2023.png)

## Classification Scheme

| Class | Color |
|---|---|
| Buildings | `#800000` |
| Roads/Sidewalks | `#FFFFFF` |
| Grass | `#FF6600` |
| Forestry | `#999999` |
| Water | `#008EAF` |

## Part 1: Supervised Classification

Maximum Likelihood Classification (MLC), Support Vector Machine (SVM), and k-Nearest Neighbors (KNN) were trained and applied to 2023 RGB imagery using manually labeled training regions in ArcGIS Pro.

| Model | Overall accuracy | Cohen's kappa | Validation samples | Classification map | Confusion matrix | Class metrics |
|---|---:|---:|---:|---|---|---|
| MLC | 74.47% | 0.634419 | 94 | [Map](results/MLCover.png) | [CSV](results/MLC_confusion_matrix.csv) | [CSV](results/MLC_class_metrics.csv) |
| SVM | 77.00% | 0.671522 | 100 | [Map](results/SVMCover.png) | [CSV](results/SVM_confusion_matrix.csv) | [CSV](results/SVM_class_metrics.csv) |
| KNN | 61.86% | 0.469554 | 97 | [Map](results/KNNCover.png) | [CSV](results/KNN_confusion_matrix.csv) | [CSV](results/KNN_class_metrics.csv) |

SVM achieved the highest observed overall accuracy and kappa. Confusion between grass and forestry remained a challenge. Validation sample counts differ across models, so these comparisons are descriptive rather than paired statistical tests.

![Accuracy comparison](results/accuracy_comparison.png)

The [accuracy summary](results/accuracy_summary.csv) includes macro F1. Individual class-metric CSVs include user's accuracy (precision), producer's accuracy (recall), commission and omission errors, and F1 scores. Class-specific accuracy and error values are expressed as proportions.

## Part 2: Historical Classification

The 2023 RGB imagery was converted to grayscale using the weighted transformation:

`Gray = 0.299R + 0.587G + 0.114B`

An SVM trained on contemporary grayscale imagery was applied to the 1949 imagery without historical retraining. Water was removed from the historical experiment's class scheme following initial confusion between grass and water.

| Image | File |
|---|---|
| 2023 RGB imagery | [View](results/2023.png) |
| 2023 grayscale imagery | [View](results/2023_gray.png) |
| 1949 historical imagery | [View](results/1949.png) |
| 1949 SVM classification | [View](results/1949_SVM.png) |

The historical classification showed poor visual agreement, illustrating the challenges of temporal domain shift and reduced spectral information. No independently validated historical accuracy metrics were obtained.

## Part 3: Multimodal LLM Classification

ChatGPT, Google Gemini, and Claude were provided contemporary imagery and instructions to produce a color-coded land-cover classification without supplied labeled training polygons.

| Model | Classification output | Predicted class distribution |
|---|---|---|
| ChatGPT | [PNG](ChatGPT.png) | [CSV](results/class_distribution_ChatGPT.csv) |
| Gemini | [JPG](Gemini.jpg) | [CSV](results/class_distribution_Gemini.csv) |
| Claude | [PNG](Claude.png) | [CSV](results/class_distribution_Claude.csv) |

Claude produced the most promising output based on qualitative visual inspection. However, predicted class proportions measure coverage of recognized palette colors, not classification accuracy. The LLM outputs were not independently validated against reference labels or verified for pixel-level alignment.

## Repository Structure

```text
VT-Land-Cover-Classification/
├── code/
│   ├── accuracy_assessment.py
│   ├── class_distribution.py
│   └── grayscale_conversion.py
├── results/
│   ├── 1949.png
│   ├── 1949_SVM.png
│   ├── 2023.png
│   ├── 2023_gray.png
│   ├── KNNCover.png
│   ├── KNN_class_metrics.csv
│   ├── KNN_confusion_matrix.csv
│   ├── MLC_class_metrics.csv
│   ├── MLC_confusion_matrix.csv
│   ├── MLCover.png
│   ├── SVMCover.png
│   ├── SVM_class_metrics.csv
│   ├── SVM_confusion_matrix.csv
│   ├── accuracy_comparison.png
│   ├── accuracy_summary.csv
│   ├── class_distribution_ChatGPT.csv
│   ├── class_distribution_Claude.csv
│   └── class_distribution_Gemini.csv
├── .gitattributes
├── ChatGPT.png
├── Claude.png
├── Gemini.jpg
├── README.md
├── future_work.md
├── methodology.md
├── prompts.md
├── requirements.txt
└── results.md
```

## Installation and Reproducibility

Clone or download the repository and open a terminal in its root directory. Install the Python dependencies:

```bash
python -m pip install -r requirements.txt
```

### 1. Accuracy Assessment

```bash
python code/accuracy_assessment.py
```

The script uses the recorded ArcGIS confusion matrices to calculate overall accuracy, Cohen's kappa, class-specific metrics and macro F1. It writes the confusion matrices, metric tables, summary CSV and comparison plot to `results/`.

### 2. Grayscale Conversion

```bash
python code/grayscale_conversion.py 2023.tif 2023_gray.tif
```

This requires the original three-band RGB GeoTIFF, which is not included in the repository due to file size limitations. Place it in the repository root or supply its actual path. The script assumes bands 1–3 are red, green and blue, and preserves raster geometry in the single-band GeoTIFF output. The PNG files in `results/` are provided for visualization, not as substitutes for the original georeferenced raster.

### 3. LLM Class Distributions

```bash
python code/class_distribution.py ChatGPT.png --output results/class_distribution_ChatGPT.csv
python code/class_distribution.py Claude.png --output results/class_distribution_Claude.csv
python code/class_distribution.py Gemini.jpg --tolerance 15 --output results/class_distribution_Gemini.csv
```

Exact RGB palette matching is used by default. A tolerance of 15 is suggested for the JPEG image to account for compression artifacts. Unmatched and nonopaque pixels are excluded from the class percentage denominator and reported separately in the terminal. These commands regenerate the corresponding CSVs; use the original tolerance settings if they differed.

## Additional Documentation

- [Methodology](methodology.md): Study area, ArcGIS classification workflow, preprocessing and evaluation methods.
- [Results](results.md): Quantitative findings and qualitative interpretation.
- [LLM Prompts](prompts.md): Reconstructed classification instructions and color scheme.
- [Future Work](future_work.md): Proposed Claude–SVM hybrid, feature engineering and spatial validation.

## Limitations and Future Work

The original supervised classifiers were implemented using ArcGIS Pro's graphical tools. The Python scripts reproduce preprocessing and statistical evaluation, not the original model training or inference. Exact original hyperparameters and training pixel counts were not retained, so full end-to-end replication is limited. Historical and LLM classification outputs lack independent quantitative validation.

Future work could investigate a hybrid classifier combining spectral information from SVM with spatial information from multimodal AI, alongside engineered features and spatially independent validation. This hybrid was proposed but not implemented.

## Data Availability

Due to GitHub's file size limitations, the original full-resolution aerial imagery is hosted externally on Google Drive. Reduced-resolution imagery and classification outputs are available in the `results/` directory of this repository.

**Original dataset:** [Download aerial imagery from Google Drive](https://drive.google.com/file/d/1A8BeSfQzczHiwKWv6KSr7R0HxZfUuMHr/view?usp=drive_link)

To reproduce the grayscale preprocessing procedure, download the original 2023 RGB imagery, place it in the root directory of this repository as `2023.tif`, and execute:

```bash
python code/grayscale_conversion.py 2023.tif 2023_gray.tif
```

The grayscale conversion preserves the original spatial resolution and geographic referencing information.
