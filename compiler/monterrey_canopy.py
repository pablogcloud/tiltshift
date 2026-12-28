"""Estimate 8 m canopy cells from paired INEGI surface and ground surveys."""
from contextlib import contextmanager
from zipfile import ZipFile

import numpy as np
import pyproj
from rasterio.io import MemoryFile
from monterrey_inputs import BASE, CITY, EXTENT, RAW, ll, register, xy
from provenance import digest, require


@contextmanager
def sheet(record):
    [(name, checksum)] = record["sha256"].items()
    require(digest(RAW / name) == checksum, f"Changed survey {name}")
    with ZipFile(RAW / name) as z:
        [member] = [p for p in z.namelist() if p.lower().endswith(".tif")]
        with MemoryFile(z.read(member)) as file, file.open() as src:
            yield src


def classify(cells):
    # Require several elevated returns and variation within each cell.
    valid = np.isfinite(cells).all(axis=-1)
    canopy = (((cells > 1.5) & (cells < 24)).sum(axis=-1) >= 2) & (np.ptp(cells, axis=-1) > .85)
    return valid, valid & canopy


def sample(src, grid, east, north):
    c, r = (~src.transform) * (east, north)
    c, r = np.floor(c).astype(int), np.floor(r).astype(int)
    ok = (c >= 0) & (r >= 0) & (c < src.width) & (r < src.height)
    out = np.full(r.shape, np.nan, dtype="f4")
    out[ok] = grid[r[ok], c[ok]]
    return out


def build():
    datasets = register(CITY.path)
    x0, y0, x1, y1 = EXTENT
    coverage = np.zeros(((y1-y0)//8, (x1-x0)//8), dtype=bool)
    trees = np.zeros_like(coverage)
    for key in sorted(k for k in datasets if k.startswith("inegi-mds-")):
        with sheet(datasets[key]) as s, sheet(datasets[key.replace("-mds-", "-mdt-")]) as d:
            require(s.crs == d.crs, "Survey pair projection mismatch")
            project = pyproj.Transformer.from_crs(4326, s.crs, always_xy=True)
            inverse = pyproj.Transformer.from_crs(s.crs, 4326, always_xy=True)
            west, south, east, north = inverse.transform_bounds(*s.bounds)
            xmin, ymin = xy(west, south)
            xmax, ymax = xy(east, north)
            i = max(0, int((xmin-x0)//8))
            end = min(trees.shape[1], int((xmax-x0)//8)+1)
            top = min(trees.shape[0], int((ymax-y0)//8)+1)
            surface, ground = (r.read(1, masked=True).astype("f4").filled(np.nan) for r in (s,d))
            if end <= i:
                continue
            for j in range(max(0,int((ymin-y0)//8)), top, 64):
                stop = min(j+64, top)
                a,b = np.meshgrid(np.arange(x0+i*8+1,x0+end*8,2),np.arange(y0+j*8+1,y0+stop*8,2))
                e,n = project.transform(*ll(a,b))
                h = sample(s,surface,e,n) - sample(d,ground,e,n)
                cells = h.reshape(stop-j,4,end-i,4).transpose(0,2,1,3).reshape(stop-j,end-i,16)
                valid, canopy = classify(cells)
                trees[j:stop,i:end] |= canopy
                coverage[j:stop,i:end] |= valid
        print(key, coverage.sum(), trees.sum(), flush=True)
    np.savez_compressed(BASE / "canopy.npz", tree=trees, measured=coverage)


if __name__ == "__main__":
    build()
