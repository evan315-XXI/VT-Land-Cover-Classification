# Future Work: Hybrid Spectral-Spatial Classification

## Research question

Can engineered spatial features and multimodal AI predictions improve land-cover classification beyond a conventional RGB-only SVM?

The original SVM achieved 77% overall accuracy. Claude's output appeared visually promising, but its independent accuracy remains unknown. The proposed hybrid is a future experiment, not a completed model.

## Proposed workflow

1. Export original RGB imagery, training polygons and reference points from ArcGIS Pro.
2. Reimplement an RGB-only SVM using Python, Rasterio and scikit-learn. Record preprocessing, sample selection and hyperparameters.
3. Add visible-band vegetation indices (e.g., excess green = 2G - R - B), alternative color representations and neighborhood texture statistics.
4. Verify that Claude's categorical mask preserves the source geography and aligns with the original raster. Exclude it if alignment cannot be established.
5. Generate out-of-fold SVM predictions and combine them with engineered features and one-hot encoded Claude labels in a secondary classifier such as a random forest.
6. Investigate spatial refinement, while checking that smoothing does not remove narrow roads or small buildings.
7. Export categorical GeoTIFFs and evaluate on untouched spatial test regions.

## Controlled comparisons

| Experiment | Inputs / model |
|---|---|
| Baseline | RGB-only SVM |
| Enhanced SVM | RGB, visible indices and texture |
| Random forest | Engineered image features |
| Stacked control | Engineered features and SVM predictions |
| Claude–SVM hybrid | Same stacked control plus Claude labels |

The last two experiments isolate the incremental contribution of Claude. No improvement is assumed in advance.

## Validation

Use spatially separated training, tuning and testing regions. Generate stacking features out of fold to reduce leakage. Compare all models on identical reference locations using overall accuracy, kappa, class precision/recall, macro F1 and mean intersection over union. Increase reference coverage for rare classes, especially water.

For historical imagery, evaluate a modern grayscale baseline separately from historical transfer, and investigate intensity normalization, texture features and independent historical reference labels.

## Selected references

- Cortes, C., & Vapnik, V. (1995). Support-vector networks. *Machine Learning*, 20, 273–297. https://doi.org/10.1007/BF00994018
- Mountrakis, G., Im, J., & Ogole, C. (2011). Support vector machines in remote sensing: A review. *ISPRS Journal of Photogrammetry and Remote Sensing*, 66(3), 247–259. https://doi.org/10.1016/j.isprsjprs.2010.11.001
- Roberts, D. R., et al. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. *Ecography*, 40(8), 913–929. https://doi.org/10.1111/ecog.02881
- Wolpert, D. H. (1992). Stacked generalization. *Neural Networks*, 5(2), 241–259. https://doi.org/10.1016/S0893-6080(05)80023-1
