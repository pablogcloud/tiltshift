"""Compile the Monterrey basin from two CEM v3 sheets and local survey pads."""

import json
import runpy

import numpy as np
import rasterio
import shapely as sh
from monterrey import (
    CORRIDOR_LANDMARKS,
    TERRAIN_LANDMARKS,
    align_and_mosaic,
    blend_fine_patches,
    encode_bh01,
    sample_nw_se_plane,
    smoothstep, TERRAIN_STEP,
)
from monterrey_corridor import PASEO, grade
from monterrey_inputs import BASE, CITY, EXTENT, RAW, ll, proj, raster, register
from provenance import provenance, require
from rasterio.windows import Window
from scipy import ndimage

# Local terrace controls from the fitted survey studies. Entrances in a
# shared podium must not receive separate grades at each tower center.
LEVELS = {
    # Two neighboring churches share eight edge knots. Use the midpoint
    # of their perimeter estimates (535.25 and 535.50 m) at both sites.
    "dolores": 535.375,
    "perpetuo-socorro": 535.375,
    "salon-fama-beisbol": 521.75,
    "museo-del-noreste": 525.25,
    "museo-de-historia-mexicana": 525.25,
    "torre-koi": 593,
    "liu-este": 593,
    "liu-oeste": 593,
    "la-nube": 622,
    "dana": 622,
    "jw-marriott-valle": 622,
    "top-corporativo": 569.75,
    "torre-amatis": 674.5,
    "estadio-borregos": 523,
    "palacio-del-obispado": 615.5,
    "puente-de-la-unidad": 590.75,
    "santiago-apostol": 491.25,
    "palacio-municipal-santiago": 490.5,
    "antiguo-santuario-de-guadalupe": 554.875,
    "basilica-de-guadalupe": 550.375,
    "biblioteca-fray-servando": 528.125,
    "teatro-de-la-ciudad": 530.75,
}


def basin():
    west, south, east, north = EXTENT
    with raster(RAW / "cem3.zip") as a, raster(RAW / "cem3-05.zip") as b:
        require(a.crs == b.crs and a.nodata == b.nodata, "Mismatched CEM raster definitions")
        i, j = a.index(*ll(west, north))
        k, l = a.index(*ll(east, south))
        rows, cols = k - i + 15, l - j + 15
        window = Window(j - 7, i - 7, cols, rows)
        tr = a.window_transform(window)
        ref = tr * (0.5, 0.5)
        dy, dx = b.index(*ref)
        offset = np.array((~b.transform) * ref) - [dx + 0.5, dy + 0.5]
        secondary = b.read(
            1, window=Window(dx - 1, dy - 1, cols + 2, rows + 2), boundless=True, fill_value=b.nodata
        )
        z, stats = align_and_mosaic(a.read(1, window=window), secondary, a.nodata, offset)
    require(not stats["native_uncovered"], "Missing CEM samples")
    ndimage.gaussian_filter(z, 0.7, output=z)
    lon, lat = ll(np.arange(west, east + TERRAIN_STEP, TERRAIN_STEP), np.arange(south, north + TERRAIN_STEP, TERRAIN_STEP))
    u, v = (lon - tr.c) / tr.a - 0.5, (lat - tr.f) / tr.e - 0.5
    h = ndimage.map_coordinates(z, np.broadcast_arrays(v[:, None], u[None, :]), order=1)
    return np.rint(h.astype(float) * 4) / 4, stats


def sample(sheets, x, y, base):
    u, v = proj.transform(*ll(x, y))
    out = np.full(u.shape, np.nan)
    for src in sheets:
        c, r = ~src.transform * (u, v)
        ok = (c >= 1) & (r >= 1) & (c < src.width - 1) & (r < src.height - 1) & ~np.isfinite(out)
        if not ok.any():
            continue
        left, top = int(c[ok].min()) - 1, int(r[ok].min()) - 1
        data = src.read(1, window=((top, int(r[ok].max()) + 2), (left, int(c[ok].max()) + 2))).astype("f4")
        data[(data < 0) | (data > 5000)] = np.nan
        out[ok] = ndimage.map_coordinates(data, [r[ok] - top - 0.5, c[ok] - left - 0.5], order=1, cval=np.nan)
    return np.where(
        np.isfinite(out), out, sample_nw_se_plane(base, (x - EXTENT[0]) / TERRAIN_STEP, (y - EXTENT[1]) / TERRAIN_STEP)
    )


def pad(m, base, sheets):
    name = m["id"]
    cx, cy = m["position"][:2]
    rings = [sh.Polygon(a["ring"]) for a in m["masks"] if "building" in a["layers"]]
    geom = sh.union_all(rings) if rings else sh.Point(cx, cy)
    if name in TERRAIN_LANDMARKS:
        radius = 348 if name == "puente-de-la-unidad" else 174
        # Smooth at survey resolution before sampling the two metre grid.
        a = np.arange(-radius, radius + 1, 2)
        x, y = np.meshgrid(a, a)
        raw = sample(sheets, x + cx, y + cy, base)
        if name == "top-corporativo":
            from math import cos, radians, sin

            angle = radians(
                runpy.run_path(str(CITY.path / "landmarks" / name / "model.py"))["PLACE"]["angle"]
            )
            u, v = x * cos(angle) + y * sin(angle), y * cos(angle) - x * sin(angle)
            # The survey sees an excavation between the two approach roads.
            w = np.clip(np.minimum(61 - abs(v), 51 - abs(u)) / 9, 0, 1)
            raw = (1 - w) * raw + w * (569.75 + np.clip(0.095 * v, -5.1, 4.6) + 0.002 * u)
        field = ndimage.gaussian_filter(raw, 1.15)
        field += LEVELS[name] - field[radius // 2, radius // 2]

        def slope(x, y):
            d = np.maximum(abs(x - cx), abs(y - cy))
            w = smoothstep((radius - d) / min(82, radius * 0.41))
            z = sample_nw_se_plane(field, (x - cx + radius) / 2, (y - cy + radius) / 2)
            edge = sh.distance(sh.points(x, y), geom)
            return z, w, (w == 1) & (edge <= 4), 0.1 + 0.9 * smoothstep((30 - edge) / 25)

        return (name, (cx - radius, cy - radius, cx + radius, cy + radius), slope)
    if name in LEVELS:
        level = LEVELS[name]
    else:
        points = sh.get_coordinates(sh.segmentize(geom.boundary if rings else geom, 1.25))
        level = round(float(np.median(sample(sheets, *points.T, base))) * 4) / 4

    def flat(x, y):
        d = sh.distance(sh.points(x, y), geom)
        return np.full(x.shape, level), smoothstep((66 - d) / 62), d <= 2.85, 1.0

    return name, geom.buffer(67).bounds, flat


def terrain():
    base, stats = basin()
    records = register(CITY.path)
    items = json.loads((CITY.out / "city.json").read_text())["landmarks"]
    models = {m["id"]: m for m in items}
    for key in models:
        provenance(CITY.path / "landmarks" / key, records)
    sheets = [
        rasterio.open(BASE / (next(iter(records[k]["sha256"])).split(".")[0] + ".tif"))
        for k in sorted(records)
        if k.startswith("inegi-mdt-g14") and k.replace("mdt", "mds") in records
    ]
    try:
        patches = [pad(m, base, sheets) for k, m in sorted(models.items()) if k not in CORRIDOR_LANDMARKS]
    finally:
        for src in sheets:
            src.close()
    raw, detail = blend_fine_patches(base, TERRAIN_STEP, EXTENT[:2], patches)
    require(detail["seam_max_m"] == 0, "Unmatched fine terrain edge")
    blob, _ = encode_bh01(base, br01_payload=raw)
    canal = runpy.run_path(str(CITY.path / "landmarks" / PASEO / "model.py"))
    water = sh.union_all([sh.Polygon(shell, holes) for shell, holes in canal["WATER"]])
    anchor = models[PASEO]["position"][:2]
    water = sh.transform(water, lambda a: a + anchor)
    controls = {
        k: models[k]["position"][:2]
        for k in ("museo-de-historia-mexicana", "museo-del-noreste", "salon-fama-beisbol", PASEO)
    }
    packed, report = grade(blob, water, controls)
    (CITY.out / "terrain.bkh").write_bytes(packed)
    (BASE / "relief.json").write_text(json.dumps(dict(mosaic=stats, pads=detail, corridor=report), indent=2))
    print(report)


if __name__ == "__main__":
    terrain()
