"""Reproduce weighted RGB grayscale preprocessing, preserving raster geometry.
Usage: python code/grayscale_conversion.py input.tif output.tif
Assumes bands 1, 2, 3 are R, G, B. Output is float32, in original intensity units.
"""
import argparse
from pathlib import Path
import numpy as np
import rasterio

def convert(source, destination):
    if Path(source).resolve() == Path(destination).resolve():
        raise ValueError('Input and output must differ.')
    with rasterio.open(source) as src:
        if src.count < 3:
            raise ValueError('Expected at least three RGB bands.')
        profile = src.profile.copy()
        profile.pop('photometric', None)
        profile.update(driver='GTiff', count=1, dtype='float32', nodata=-9999, compress='deflate')
        with rasterio.open(destination, 'w', **profile) as dst:
            for _, window in src.block_windows(1):
                rgb = src.read([1,2,3], window=window, masked=True).astype('float32')
                gray = 0.299*rgb[0] + 0.587*rgb[1] + 0.114*rgb[2]
                dst.write(gray.filled(-9999).astype('float32'), 1, window=window)
            dst.set_band_description(1, 'Weighted grayscale')
    print(f'Saved {destination}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source')
    parser.add_argument('destination')
    args = parser.parse_args()
    convert(args.source, args.destination)
