"""Recalculate metrics from ArcGIS confusion matrices; rows predicted, columns reference."""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path

CLASSES = ['Buildings', 'Roads/Sidewalks', 'Grass', 'Forestry', 'Water']
MATRICES = {
    'MLC': np.array([[3,1,0,0,1],[2,17,1,0,0],[0,1,34,2,0],[1,2,9,15,0],[0,0,1,3,1]]),
    'SVM': np.array([[6,3,0,0,0],[1,15,3,0,0],[1,0,36,3,0],[0,1,7,19,0],[0,1,2,1,1]]),
    'KNN': np.array([[3,4,5,1,0],[3,12,3,0,0],[0,3,30,0,0],[1,2,11,14,0],[0,0,4,0,1]])
}

def assess(cm):
    n = cm.sum()
    correct = cm.diagonal()
    predicted, reference = cm.sum(axis=1), cm.sum(axis=0)
    oa = correct.sum() / n
    pe = (predicted @ reference) / n**2
    kappa = (oa-pe)/(1-pe)
    ua, pa = correct/predicted, correct/reference
    f1 = 2*correct/(predicted+reference)
    details = pd.DataFrame({'Class': CLASSES, 'Predicted count': predicted,
        'Reference count': reference, 'User accuracy': ua, 'Producer accuracy': pa,
        'Commission error': 1-ua, 'Omission error': 1-pa, 'F1': f1})
    return oa, kappa, f1.mean(), details

def main():
    out = Path(__file__).resolve().parent.parent / 'results'
    out.mkdir(exist_ok=True)
    summary = []
    for name, cm in MATRICES.items():
        oa, kappa, macro_f1, details = assess(cm)
        print(f'\n{name}\n{details.round(4).to_string(index=False)}')
        details.to_csv(out / f'{name}_class_metrics.csv', index=False)
        pd.DataFrame(cm, index=CLASSES, columns=CLASSES).to_csv(out / f'{name}_confusion_matrix.csv', index_label='Predicted / Reference')
        summary.append({'Model': name, 'N': cm.sum(), 'Overall accuracy (%)': 100*oa, 'Kappa': kappa, 'Macro F1': macro_f1})
    df = pd.DataFrame(summary)
    print('\n', df.to_string(index=False))
    df.to_csv(out / 'accuracy_summary.csv', index=False)
    fig, ax = plt.subplots(figsize=(8,5))
    bars = ax.bar(df.Model, df['Overall accuracy (%)'])
    ax.bar_label(bars, fmt='%.2f%%', padding=3)
    ax.set(ylim=(0,100), ylabel='Overall accuracy (%)', title='Classification accuracy by method')
    fig.tight_layout()
    fig.savefig(out / 'accuracy_comparison.png', dpi=300)
    plt.close(fig)

if __name__ == '__main__':
    main()
