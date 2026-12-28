"""Build a private, terrain-dependent extension of a compiled Monterrey pack.

Requires a trusted local pack and reviewed recipes. Run the model source gate
before this command. No inputs are fetched. The destination must be new.
"""
import argparse
import base64
import copy
import json
from pathlib import Path
import runpy
import shutil
import struct
import tempfile

import numpy as np
import shapely as sh

from common import City
from monterrey import (BOUNDS, ORIGIN, SUBDIVISIONS, TERRAIN_STEP, decode_bh01,
                       encode_bh01, sample_nw_se_plane, smoothstep)
from provenance import provenance, register, require

POOL = 519.0  # local presentation datum, not an observed operational level
PASEO = "paseo-santa-lucia"


def shore_grid(water, east, north, original, step):
    """Cut the channel below the rigid water mesh. Follow its real corners."""
    from scipy.ndimage import distance_transform_edt

    require(water.is_valid and water.area > 0, "Invalid canal outline")
    wet = sh.contains_xy(water, east, north)
    require(wet.any(), "Canal outside the grade patch")
    distance = distance_transform_edt(~wet) * step
    weight = 1 - smoothstep((distance - 5) / 12)
    # The museums stand above the channel. Keep their terraces level behind
    # the two retaining faces. The lower promenade passes under the bridge.
    throat = (east > -1105) & (east < -1013)
    north_wall = north > -2413 - .07 * (east + 1067)
    south_wall = north < -2428 - .145 * (east + 1081)
    weight[throat & (north_wall | south_wall)] = 0
    weight[(east < -1156) & (north > -2395) & (north < -2337)] = 0
    weight[(east < -998) & (east > -1162) & (north < -2315) & (distance < 7)] = 1
    # Keep the interpolation ramp inside the masonry. The wall endpoints
    # are measured from the bridge recipe's frame (-1074.25, -2419.87).
    upper = -2408.77 - (east + 1099.28) * (4.39 / 69.03)
    lower = -2424.97 - (east + 1125.25) * (6.70 / 95)
    quay = (east >= -1120) & (east <= -1030)
    weight[quay & (north <= upper + 2.85) & (north >= lower - 2.85)] = 1
    # The upper landing bridges the low approach between dock and museum.
    weight[(east >= -1118) & (east <= -1096) & (north <= -2392)
           & (north >= -2416)] = 1
    # Every vertex of a terrain triangle touching water must be low enough,
    # including vertices on land. Protect the hall with a separate masonry
    # plinth and keep its anchor outside the blend. Do not drape the pool.
    margin = step * 2**.5 + .09
    support = sh.intersects_xy(water.buffer(margin), east, north)
    weight[support] = 1
    z = original + weight * (POOL - original)
    return z, wet, support


def detail_payload(cells, n):
    """Serialize only with identical edge samples, including outer borders."""
    require(len(cells) <= 65535, "Too many terrain patches")
    raw = bytearray(struct.pack("<4sHH", b"BR01", n, len(cells)))
    for (i, j), grid in sorted(cells.items()):
        for key, edge, index in (
            ((i-1, j), grid[:, 0], np.s_[:, -1]),
            ((i+1, j), grid[:, -1], np.s_[:, 0]),
            ((i, j-1), grid[0], np.s_[-1, :]),
            ((i, j+1), grid[-1], np.s_[0, :]),
        ):
            expected = cells[key][index] if key in cells else 0
            require(np.all(edge == expected), f"Terrain seam at {(i, j)} / {key}")
        values = np.diff(np.rint(grid * 4 * n), axis=1, prepend=0)
        require(np.max(np.abs(values)) < 32768, "Terrain offset overflow")
        raw.extend(struct.pack("<HH", i, j))
        raw.extend(values.astype("<i2").tobytes())
    return bytes(raw)


def grade(blob, water, anchors):
    step, x, y, coarse, n, cells = decode_bh01(blob)
    require((step, x, y, n) == (TERRAIN_STEP, *BOUNDS[:2], SUBDIVISIONS),
            "Expected the Monterrey regional grid with 2 m detail")
    spacing = step // n
    lo, south, hi, north = water.bounds
    i0, j0 = int((lo-x)//step)-1, int((south-y)//step)-1
    i1, j1 = int((hi-x)//step)+2, int((north-y)//step)+2
    require(0 <= i0 < i1 < coarse.shape[1] and 0 <= j0 < j1 < coarse.shape[0],
            "Canal extends outside base terrain")
    v, u = np.mgrid[j0*n:j1*n+1, i0*n:i1*n+1]
    east, up = x + u * spacing, y + v * spacing
    base = sample_nw_se_plane(coarse, u/n, v/n)
    # At fine knots the piecewise linear coarse surface and BR01 offsets
    # are both integer multiples of 1/(4*n) metre. Keep comparisons exact
    # for non-power-of-two subdivisions without accepting a one-unit error.
    units = 4*n
    base_units = np.rint(base*units)
    require(np.max(np.abs(base*units-base_units)) < 1e-6, "Misaligned terrain samples")
    base = base_units/units
    original = base.copy()
    patches = {}
    for j in range(j0, j1):
        for i in range(i0, i1):
            a, b = (i-i0)*n, (j-j0)*n
            patch = np.s_[b:b+n+1, a:a+n+1]
            patches[i, j] = patch
            if (i, j) in cells:
                original[patch] = (base_units[patch] + np.rint(cells[i, j]*units))/units
    z, wet, support = shore_grid(water, east, up, original, spacing)
    ticks = np.rint(z*units)
    offsets = (ticks-base_units)/units
    final = ticks/units
    require(np.all(final[support] == POOL), "Shoreline rises above the pool")
    levels = {}
    for name, (px, py) in anchors.items():
        sx, sy = (px-east.min())/spacing, (py-up.min())/spacing
        require(0 <= sx < east.shape[1]-1 and 0 <= sy < east.shape[0]-1,
                f"Bad control point for {name}")
        before, after = (float(sample_nw_se_plane(grid, sx, sy)) for grid in (original, final))
        levels[name] = [before, after]
        if name == PASEO:
            require(after == POOL, "Water anchor off datum")
        else:
            require(before == after, f"Moved anchor for {name}")
    for key, patch in patches.items():
        if offsets[patch].any():
            cells[key] = offsets[patch]
        else:
            cells.pop(key, None)
    packed, _ = encode_bh01(coarse, step, (x, y), detail_payload(cells, n))
    report = dict(anchor_levels=levels, water_knots=int(wet.sum()), supported_knots=int(support.sum()),
                  max_water_error_m=float(np.abs(final[support]-POOL).max()),
                  changed_knots=int(np.count_nonzero(final-original)))
    return packed, report


def build(city, source, destination):
    """Stage the base maps and new assets atomically, preserving all old IDs."""
    import bounds
    from landmarks import one, recipes

    source, destination = source.resolve(), destination.resolve()
    require(not destination.exists() and not destination.is_relative_to(source),
            "Choose a fresh output directory outside the base")
    scene = json.loads((source/"city.json").read_text())
    require(scene["id"] == city.id and tuple(scene["origin"]) == ORIGIN
            and tuple(scene["bounds"]) == BOUNDS and np.allclose(scene["scale"], city.scale, rtol=1e-10),
            "Unexpected regional frame")
    old = {m["id"]: m for m in scene["landmarks"]}
    paths = {p.parent.name: p for p in recipes(city)}
    require(PASEO in paths and not old.keys() & paths.keys(), "Missing canal or duplicate model")
    datasets = register(city.path)
    for p in paths.values():
        provenance(p.parent, datasets)
    canal = runpy.run_path(str(paths[PASEO]))
    place = canal["PLACE"]
    require(not place.get("angle") and not place.get("offset"), "Expected an east/north canal frame")
    anchor = city.xy(*place["at"])
    water = sh.union_all([sh.Polygon(shell, holes) for shell, holes in canal["WATER"]])
    water = sh.transform(water, lambda a: a + np.round(anchor, 3))
    controls = {k: old[k]["position"][:2] for k in
                ["museo-de-historia-mexicana", "museo-del-noreste", "salon-fama-beisbol"]}
    controls[PASEO] = tuple(np.round(anchor, 3))
    packed, report = grade((source/"terrain.bkh").read_bytes(), water, controls)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as tmp:
        city = copy.copy(city)
        city.out = Path(tmp)/"monterrey"
        shutil.copytree(source, city.out)
        (city.out/"terrain.bkh").write_bytes(packed)
        bounds.run(city)
        scene["ceilings"] = base64.b64encode((city.out/"bounds.bki").read_bytes()).decode()
        scene["landmarks"].extend(one(city, p) for p in paths.values())
        scene["landmarks"].sort(key=lambda m: (m["order"], m["id"]))
        shutil.copyfile(city.path/"source.json", city.out/"source.json")
        (city.out/"city.json").write_text(json.dumps(scene, ensure_ascii=False, indent=2)+"\n")
        city.out.rename(destination)
    return dict(report, added=sorted(paths), total=len(scene["landmarks"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("regional_base", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    from monterrey_inputs import CITY
    print(json.dumps(build(CITY, args.regional_base, args.destination), indent=2))
