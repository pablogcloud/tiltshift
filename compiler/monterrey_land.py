"""Project INEGI public-space polygons and ESA vegetation to the Monterrey frame."""

import json
import zipfile

import numpy as np
import pyogrio
import pyproj
import rasterio
import shapely as sh
from monterrey_inputs import BASE, CITY, EXTENT, ORIGIN, RAW, SX, SY, register, xy
from scipy import ndimage
from shapely.geometry import mapping

COVER = RAW / "ESA_WorldCover_10m_2021_v200_N24W102_Map.tif"
OUT = BASE / "cover.npz"


def compile_cover():
    x = np.arange(EXTENT[0] + 4, EXTENT[2], 8)
    y = np.arange(EXTENT[1] + 4, EXTENT[3], 8)
    with rasterio.open(COVER) as src:
        t = src.transform
        assert src.crs.to_epsg() == 4326
        r = ((ORIGIN[1] + y / SY - t.f) / t.e).astype(int)
        c = ((ORIGIN[0] + x / SX - t.c) / t.a).astype(int)
        win = ((int(r.min()), int(r.max()) + 1), (int(c.min()), int(c.max()) + 1))
        samples = src.read(1, window=win)
    s = samples[(r - r.min())[:, None], (c - c.min())[None, :]]
    assert np.all(np.isin(s, [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 95, 100]))
    # Land cover is a class, not a survey of individual trunks. At mountain scale
    # retain uninterrupted green regions, and leave bare rock free of added mass.
    mask = np.zeros_like(s)

    def smooth(rows):
        z = ndimage.uniform_filter(rows.astype("f4"), size=5)
        return ndimage.binary_closing(z > 0.44, iterations=2)

    mask[smooth((s == 20) | (s == 30) | (s == 40))] = 2
    mask[smooth(s == 10)] = 1
    mask[(s == 50) | (s == 80)] = 0
    np.savez_compressed(OUT, land=mask)


def text(v):
    s = str(v)
    try:
        return s.encode("latin1").decode("utf-8")
    except UnicodeError:
        return s


def topography():
    rows = []
    for key, record in register(CITY.path).items():
        if not key.startswith("inegi-topo-"):
            continue
        f = (RAW / next(iter(record["sha256"]))).resolve()
        with zipfile.ZipFile(f) as z:
            layers = z.namelist()
        for sub in layers:
            attr = sub.split("/")[-1].lower().split(".")[0]
            if not sub.lower().endswith(".shp") or attr not in (
                "vegeta_dens50_a",
                "area_publica_a",
                "area_ver_ur50_a",
                "canal_a",
                "pista_aviac50_a",
                "pista_aviaci_a",
                "cuerpo_agua_a",
                "cuerpo_agua50_a",
                "corriente_ag_a",
            ):
                continue
            m, ids, geom, cols = pyogrio.raw.read(
                "/vsizip/" + str(f) + "/" + sub, return_fids=True, encoding="latin1"
            )
            if not len(ids):
                continue
            props = dict(zip(m["fields"], cols))
            p = pyproj.Transformer.from_crs(m["crs"], 4326, always_xy=True)
            geom = sh.transform(
                sh.force_2d(sh.from_wkb(geom)), lambda a, b: xy(*p.transform(a, b)), interleaved=False
            )
            for i in np.flatnonzero(sh.intersects(geom, sh.box(*EXTENT))):
                poly = geom[i]
                if poly.area < 80:
                    continue
                rec = {str(k).lower(): text(v[i]) for k, v in props.items() if v[i] is not None}
                rows.append(
                    dict(properties=dict(layer=attr, record=rec), geometry=mapping(sh.make_valid(poly)))
                )
    (BASE / "public-realm.json").write_text(json.dumps(rows))
    print(len(rows), "public features")


if __name__ == "__main__":
    topography()
    compile_cover()
