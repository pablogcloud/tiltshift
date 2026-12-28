"""Import an audited full-detail survey so terrain and flat views share roof decisions."""

import gzip
import hashlib
import json
import sqlite3
import struct
from pathlib import Path

import shapely as sh
from monterrey_inputs import CITY, TILES, register
from provenance import require
from tile import UNIT, SIZE
from wire import decode


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def footprint(cmd, x, y):
    height, _, _, parts, elevation, paths = struct.unpack_from("<HhhHHH", cmd, 4)
    require(parts == 1 and elevation and paths, "Expected a flat survey roof")
    start = 16
    rings = []
    for _ in range(paths):
        (n,) = struct.unpack_from("<H", cmd, start)
        start += 2
        vertices = struct.iter_unpack("<hh", cmd[start : start + 4 * n])
        rings.append([(x + a / UNIT[3], y + b / UNIT[3]) for a, b in vertices])
        start += 4 * n
    poly = sh.Polygon(rings[0], rings[1:])
    require(start == len(cmd) and poly.area > 0, "Invalid survey roof")
    if not poly.is_valid:
        # A 1/16 m vertex can snap onto the adjacent edge during encoding.
        clean = poly.buffer(0)
        print("Repair", sh.is_valid_reason(poly), poly.area, clean.area, flush=True)
        require(
            clean.geom_type == "Polygon" and abs(clean.area - poly.area) < 0.1,
            "Review snapped footprint",
        )
        poly = clean
    return poly, height / 10


def import_survey(folder, records):
    folder, records = Path(folder), Path(records)
    meta = json.loads((folder / "city.json").read_bytes())
    receipt = json.loads((folder / "source.json").read_bytes())
    require(
        meta["id"] == CITY.id
        and tuple(meta["bounds"]) == CITY.bounds
        and tuple(meta["origin"]) == CITY.origin
        and tuple(meta["scale"]) == CITY.scale,
        "Different city frame",
    )
    sources = register(CITY.path)
    for source, key in zip(
        receipt["sources"],
        ("open-buildings-867", "open-buildings-temporal-87-2023-manifest"),
        strict=True,
    ):
        require(
            source["sha256"] in sources[key]["sha256"].values(),
            "Different survey input",
        )
    require(digest(records) == receipt["recordsSha256"], "Unverified survey provenance")
    require(
        receipt["recordsSha256"]
        == "390453b3bfbe9468eb150fabcd9293df3e0348dc94efcea58a978cef893b0ee6",
        "Review tower corrections against the new survey",
    )
    refs = {}
    with gzip.open(records) as stream:
        for line in stream:
            i, j, k, ref, kind = json.loads(line)
            rows = refs.setdefault((i, j), [])
            require(
                k == len(rows) and kind == "flat" and ref.startswith("867:"),
                "Unexpected survey record",
            )
            rows.append(ref)
    tmp = TILES.with_suffix(".import")
    db = sqlite3.connect(tmp)
    db.executescript("""
        pragma journal_mode=off;
        pragma temp_store=memory;
        drop table if exists b;
        create table b(id integer primary key, code text, ix integer, iy integer, x real, y real,
                       z real, src integer, area real, geom blob, sheet text, scene text);
    """)
    count = 0
    for n, path in enumerate(sorted((folder / "3").glob("*.bkt"))):
        commands = []
        packed = decode(gzip.decompress(path.read_bytes()), building_commands=commands)
        level, i, j = struct.unpack_from("<Bhh", packed, 4)
        require(level == 3 and path.stem == f"{i}_{j}", "Invalid tile address")
        batch = []
        for row, cmd in zip(refs.pop((i, j), []), commands, strict=True):
            poly, h = footprint(cmd, (i + 0.5) * SIZE[3], (j + 0.5) * SIZE[3])
            x, y = poly.centroid.coords[0]
            require(CITY.contains(x, y), "Survey extends beyond terrain")
            batch.append(
                (
                    None,
                    row,
                    int(x // 2048),
                    int(y // 2048),
                    x,
                    y,
                    h,
                    0,
                    poly.area,
                    poly.wkb,
                    None,
                    None,
                )
            )
        db.executemany("INSERT INTO b VALUES(?,?,?,?,?,?,?,?,?,?,?,?)", batch)
        count += len(batch)
        if n % 1000 == 0:
            db.commit()
            print(n, count, flush=True)
    require(
        not refs and count == receipt["counts"]["buildings"], "Incomplete survey import"
    )
    db.execute("CREATE INDEX district ON b(ix,iy)")
    db.commit()
    db.close()
    tmp.replace(TILES)
    print("Imported", count)


def restore_macroplaza():
    """The old survey deferred this tower to the host map, absent in terrain mode.

    Measure one independent roof using the paired INEGI rasters. Do not copy
    basemap geometry or restore the three displaced Open Buildings records.
    """
    import numpy as np
    import pyproj
    import rasterio
    from rasterio.features import shapes
    from rasterio.warp import reproject, Resampling
    from rasterio.windows import Window
    from scipy.ndimage import binary_closing, label
    from monterrey_inputs import local, xy, RAW, raster

    sources = register(CITY.path)

    def sheet(kind):
        [(name, checksum)] = sources["inegi-" + kind + "-g14c26a3"]["sha256"].items()
        path = RAW / name
        require(digest(path) == checksum, "Macroplaza raster changed")
        return raster(path)

    point = (-100.3104, 25.6705)
    with sheet("mds") as surface, sheet("mdt") as ground:
        project = pyproj.Transformer.from_crs(4326, surface.crs, always_xy=True)
        inverse = pyproj.Transformer.from_crs(surface.crs, 4326, always_xy=True)
        y, x = surface.index(*project.transform(*point))
        window = Window(x - 140, y - 140, 280, 280)
        tr = surface.window_transform(window)
        heights = surface.read(1, window=window).astype(float)
        base = np.zeros_like(heights)
        reproject(
            rasterio.band(ground, 1),
            base,
            dst_transform=tr,
            dst_crs=surface.crs,
            resampling=Resampling.bilinear,
        )
        heights -= base
        groups, _ = label(binary_closing((heights > 50) & (heights < 150)))
        target = groups[140, 140]
        require(target != 0, "Survey no longer shows the Macroplaza tower")
        hit = groups == target
        geom, _ = next(shapes(hit.astype("uint8"), mask=hit, transform=tr))
        poly = local(
            sh.transform(sh.geometry.shape(geom), inverse.transform, interleaved=False)
        )
        poly = sh.Polygon(poly.exterior).simplify(1.6)
        height = round(float(np.median(heights[hit])), 1)
        require(
            poly.is_valid
            and poly.contains(sh.Point(*xy(*point)))
            and 1500 < poly.area < 2100
            and 58 < height < 70,
            "Review Macroplaza survey fit",
        )
    x, y = poly.centroid.coords[0]
    i, j = int(x // 2048), int(y // 2048)
    key = "macroplaza-g14c26a3"
    with sqlite3.connect(TILES) as db:
        db.execute("delete from b where code=?", (key,))
        for code, raw in db.execute(
            "select code,geom from b where ix=? and iy=?", (i, j)
        ):
            require(
                poly.intersection(sh.from_wkb(raw)).area < 1,
                "Macroplaza roof conflict with " + code,
            )
        db.execute(
            "INSERT INTO b VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
            (None, key, i, j, x, y, height, 3, poly.area, poly.wkb, "g14c26a3", None),
        )
    print(key, poly.area, height, (i, j))
