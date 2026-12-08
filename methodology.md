# Methodology

## 1. Study area and classification scheme

The study area includes Virginia Tech and surrounding portions of Blacksburg. The contemporary image contains three visible bands (red, green and blue). Representative training regions were manually labeled in ArcGIS Pro.

| ID | Land cover | Display color |
|---:|---|---|
| 0 | Buildings | `#800000` |
| 1 | Roads and sidewalks | `#FFFFFF` |
| 2 | Grass | `#FF6600` |
| 3 | Forestry/tree canopy | `#999999` |
| 4 | Water | `#008EAF` |

## 2. Contemporary supervised classification

Workflow in ArcGIS Pro:

1. Load the 2023 RGB aerial imagery and define the study extent.
2. Create representative labeled training regions for the five classes.
3. Train and apply MLC, SVM and KNN using the contemporary image and the common class scheme.
4. Produce categorical classification rasters and visualize the classes consistently.
5. Compare classified values against reference labels using accuracy assessment points and confusion matrices.

### Maximum likelihood classification (MLC)

MLC estimates class-specific spectral distributions, typically assuming multivariate normality. It uses estimated means and covariance matrices to assign a pixel to the class with the largest discriminant score. It can account for correlations between bands but is sensitive to distributional assumptions and sample quality.

### Support vector machine (SVM)

SVM seeks separating decision boundaries with a large margin. Kernel functions can represent nonlinear boundaries without requiring normally distributed classes. In an RBF kernel, gamma controls the locality of training observations' influence and C controls the penalty for training errors. The original kernel and hyperparameter values were not verified.

### K-nearest neighbors (KNN)

KNN assigns labels using the classes of nearby training observations in spectral feature space. Its performance depends on the number of neighbors, distance metric and class overlap. The exact original k setting was not retained.

## 3. Accuracy assessment

Confusion matrices use predicted classes as rows and reference classes as columns. Let n_ij denote the count predicted as i and referenced as j.

- Overall accuracy = sum of diagonal counts / total observations.
- User's accuracy for class i = n_ii / row total (precision).
- Producer's accuracy for class i = n_ii / column total (recall).
- Cohen's kappa = (observed agreement - expected agreement) / (1 - expected agreement), with expected agreement computed from marginal class frequencies.

Validation counts differed between methods. Consequently, comparisons are descriptive rather than paired statistical tests.

## 4. Historical transfer

1. Convert the 2023 RGB image to grayscale using intensity = 0.299R + 0.587G + 0.114B.
2. Prepare the 1949 imagery as a compatible single-band raster and mosaic historical sections for coverage.
3. Train SVM using modern grayscale imagery and modern labels.
4. Apply the model to historical imagery without training on historical labels.
5. After initial grass-to-water confusion, remove water from the training scheme and repeat with four classes.
6. Inspect the historical output visually.

Removing water from the class scheme does not mask actual water pixels. A separate contemporary grayscale baseline and historical reference labels were not evaluated.

## 5. Multimodal AI experiment

Provide the 2023 RGB imagery and five-class instructions to ChatGPT, Gemini and Claude. Request a spatially faithful categorical mask without manually supplied training polygons. Inspect outputs for recognizable land-cover patterns, geometry and predicted class coverage where reported. No independently verified pixel-level accuracy assessment was completed for these outputs.

## Reproducibility limitations

Exact training pixel counts, original classifier settings and some raster export parameters were not retained. This is a workflow description, not a claim of bit-for-bit replication. See [results](results.md) for reported outcomes.
