"""Calculate class coverage from a color-coded LLM mask, not classification accuracy.
Usage: python code/class_distribution.py mask.png --output distribution.csv
Exact palette matching by default; optional RGB distance tolerance for compression.
Unmatched and transparent pixels are excluded and reported separately.
"""
import argparse
import numpy as np
import pandas as pd
from PIL import Image

PALETTE = {'Buildings': (128,0,0), 'Roads/Sidewalks': (255,255,255),
           'Grass': (255,102,0), 'Forestry': (153,153,153), 'Water': (0,142,175)}

def distribution(path, tolerance=0):
    if tolerance < 0:
        raise ValueError('Tolerance must be nonnegative.')
    with Image.open(path) as im:
        pixels = np.asarray(im.convert('RGBA')).reshape(-1,4)
    opaque = pixels[:,3] == 255
    colors, counts = np.unique(pixels[opaque,:3], axis=0, return_counts=True)
    palette = np.array(list(PALETTE.values()), dtype=np.int32)
    distances = ((colors.astype(np.int32)[:,None,:]-palette[None,:,:])**2).sum(axis=2)
    nearest = distances.argmin(axis=1)
    valid = (distances.min(axis=1) <= tolerance**2) & ((distances == distances.min(axis=1)[:,None]).sum(axis=1)==1)
    totals = np.zeros(len(palette), dtype=np.int64)
    np.add.at(totals, nearest[valid], counts[valid])
    matched = totals.sum()
    df = pd.DataFrame({'Class': list(PALETTE), 'Pixels': totals,
        'Coverage of matched pixels (%)': 100*totals/matched if matched else np.full(len(palette), np.nan)})
    print(f'Total pixels: {len(pixels):,}; matched: {matched:,}; unmatched opaque: {opaque.sum()-matched:,}; nonopaque: {(~opaque).sum():,}')
    if not matched:
        print('WARNING: No pixels match the specified palette.')
    return df

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mask')
    parser.add_argument('--tolerance', type=float, default=0)
    parser.add_argument('--output', default='class_distribution.csv')
    args = parser.parse_args()
    df = distribution(args.mask, args.tolerance)
    print(df.to_string(index=False))
    df.to_csv(args.output, index=False)
