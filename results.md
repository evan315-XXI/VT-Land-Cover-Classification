# Experimental Results

## 1. Contemporary imagery

| Method | Correct / total | Overall accuracy | Kappa |
|---|---:|---:|---:|
| MLC | 70 / 94 | 74.47% | 0.6344 |
| SVM | 77 / 100 | 77.00% | 0.6715 |
| KNN | 60 / 97 | 61.86% | 0.4696 |

SVM achieved the highest reported accuracy and kappa, with MLC a close alternative. KNN had the lowest overall performance. The different validation counts limit direct paired comparisons.

### Class-specific accuracy

Each cell gives user's accuracy / producer's accuracy, in percent.

| Class | MLC | SVM | KNN |
|---|---:|---:|---:|
| Buildings | 60.0 / 50.0 | 66.7 / 75.0 | 23.1 / 42.9 |
| Roads/sidewalks | 85.0 / 81.0 | 78.9 / 75.0 | 66.7 / 57.1 |
| Grass | 91.9 / 75.6 | 90.0 / 75.0 | 90.9 / 56.6 |
| Forestry | 55.6 / 75.0 | 70.4 / 82.6 | 50.0 / 93.3 |
| Water | 20.0 / 50.0 | 20.0 / 100.0 | 20.0 / 100.0 |

- Buildings: SVM had the strongest balance of precision and recall.
- Roads: MLC had the highest reported precision and recall.
- Grass: KNN's high precision concealed low recall; 11 reference grass observations were classified as forestry.
- Forestry: KNN detected most reference forestry observations but produced many false positives.
- Water: all methods correctly identified only one of five water predictions. The apparently perfect SVM and KNN recall was based on one reference water observation each.

## 2. Historical imagery

The transferred grayscale SVM produced poor visual agreement with the 1949 photograph. Open fields were sometimes classified as buildings or paved surfaces, and developed areas showed fragmented predictions. Removing water addressed one source of confusion but did not resolve the broader classification problem. Loss of color and temporal domain shift are plausible explanations, not separately measured effects.

## 3. Multimodal AI outputs

| Class | ChatGPT predicted share | Claude predicted share |
|---|---:|---:|
| Buildings | 1.27% | 11.1% |
| Roads/sidewalks | 14.58% | 24.1% |
| Grass | 57.73% | 30.5% |
| Forestry | 26.39% | 33.8% |
| Water | 0.03% | 0.5% |

These are reported predicted pixel shares, not accuracy measurements. Rounding may affect totals. Gemini had no comparable reported distribution.

ChatGPT omitted many visible buildings and produced a grass-dominated map. Gemini recognized connected roads but generalized some building areas into entire blocks; black regions and geometry changes complicated evaluation. Claude appeared to preserve individual buildings and roads more convincingly.

## 4. Interpretation

SVM is the strongest quantitatively evaluated model. Claude is a promising qualitative candidate for further investigation, not a demonstrated accuracy winner. Historical and AI results lack independent reference-based accuracy estimates.
