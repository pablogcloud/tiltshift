"""Local Macroplaza roof checks against the paired INEGI 1.5 m surveys."""

import sqlite3
import numpy as np
import pyproj
import rasterio
import shapely as sh
from rasterio.features import shapes, geometry_mask
from rasterio.warp import reproject, Resampling
from rasterio.windows import Window
from scipy.ndimage import binary_closing, label
from monterrey_inputs import CITY, RAW, ll, local, raster, register, xy
from provenance import require, digest

WEST = {
    "plaza-north": (-100.310958, 25.669369),
    "plaza-south": (-100.310798, 25.668561),
}
LOWER = {"867:2200014": 31.5, "867:1859928": 20.7}


def patch(database, masks):
    def sheet(kind):
        [(name, checksum)] = register(CITY.path)["inegi-" + kind + "-g14c26a3"][
            "sha256"
        ].items()
        require(digest(RAW / name) == checksum, "Review Macroplaza survey revision")
        return raster(RAW / name)

    with sheet("mds") as s, sheet("mdt") as t:
        proj = pyproj.Transformer.from_crs(4326, s.crs, always_xy=True)
        inv = pyproj.Transformer.from_crs(s.crs, 4326, always_xy=True)
        y, x = s.index(*proj.transform(-100.3102, 25.669))
        w = Window(x - 240, y - 360, 480, 720)
        tr = s.window_transform(w)
        h = s.read(1, window=w).astype(float)
        base = np.zeros_like(h)
        reproject(
            rasterio.band(t, 1),
            base,
            dst_transform=tr,
            dst_crs=s.crs,
            resampling=Resampling.bilinear,
        )
        h -= base
    groups, _ = label(binary_closing((h > 25) & (h < 200)))
    with sqlite3.connect(database) as db:
        for code, expected in LOWER.items():
            raw, old = db.execute(
                "select geom,z from b where code=?", (code,)
            ).fetchone()
            p = sh.from_wkb(raw)
            pg = sh.transform(
                p, lambda x, y: proj.transform(*ll(x, y)), interleaved=False
            )
            heights = h[geometry_mask([pg], h.shape, tr, invert=True)]
            height = round(float(np.median(heights)), 1)
            require(
                old == expected
                and 7 < height < 17
                and np.percentile(heights, 90) < old - 5,
                "Check measured annex",
            )
            db.execute(
                "update b set z=?,sheet=? where code=?", (height, "g14c26a3", code)
            )
            print(code, old, height)
        for code, point in WEST.items():
            targets = []
            for geo, v in shapes(groups, mask=groups > 0, transform=tr):
                if not sh.geometry.shape(geo).contains(
                    sh.Point(*proj.transform(*point))
                ):
                    continue
                p = (
                    local(
                        sh.transform(
                            sh.geometry.shape(geo), inv.transform, interleaved=False
                        )
                    )
                    .buffer(0)
                    .simplify(1.4)
                )
                targets.append((p, round(float(np.median(h[groups == v])), 1)))
            [(p, height)] = targets
            require(
                p.is_valid
                and p.geom_type == "Polygon"
                and 1000 < p.area < 2000
                and 25 < height < 33
                and p.disjoint(masks),
                "Review plaza envelope",
            )
            if code == "plaza-south":
                # The small existing record is inside this roof. Replace it once.
                old = sh.from_wkb(
                    db.execute(
                        "select geom from b where code='867:4207691'"
                    ).fetchone()[0]
                )
                require(old.intersection(p).area > old.area * 0.86, "Review south roof")
                db.execute("delete from b where code='867:4207691'")
            for other, raw in db.execute(
                "select code,geom from b where ix=-1 and iy=-2"
            ):
                require(p.disjoint(sh.from_wkb(raw)), "Conflict with " + other)
            x, y = p.centroid.coords[0]
            db.execute(
                "INSERT INTO b VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
                (None, code, -1, -2, x, y, height, 3, p.area, p.wkb, "g14c26a3", None),
            )
            print(code, height, p.area)
