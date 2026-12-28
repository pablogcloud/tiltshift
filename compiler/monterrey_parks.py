"""Pinned park supplement. Never take buildings or road networks from the basemap."""

import hashlib, json, subprocess, re

import shapely as sh, pyogrio, pyproj
from monterrey_inputs import xy, local
from store import lines, polygons


to_geo = pyproj.Transformer.from_crs(3857, 4326, always_xy=True)


def read_land(root, manifest_dir):
    register = json.loads((manifest_dir / "tiles.json").read_text())
    for rel, digest in register["sha256"].items():
        if (
            register["url"]
            != "https://tiles.openfreemap.org/planet/20261220_080001_pt/"
            or not re.fullmatch(r"14/[0-9]+/[0-9]+[.]pbf", rel)
        ):
            raise ValueError("Unexpected review tile")
        p = root / rel
        if not p.exists():
            p.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(
                [
                    "curl",
                    "--compressed",
                    "-fsSL",
                    "--max-time",
                    "60",
                    "--retry",
                    "2",
                    register["url"] + rel,
                    "-o",
                    str(p),
                ],
                check=True,
            )
        if hashlib.sha256(p.read_bytes()).hexdigest() != digest:
            raise ValueError("Changed basemap input " + rel)
        x, y = int(p.parent.name), int(p.stem)
        step = 40075016.68557849 / 16384
        box = sh.box(
            (x - 8192) * step, (8191 - y) * step, (x - 8191) * step, (8192 - y) * step
        )
        for layer in sorted(
            set(pyogrio.list_layers(p)[:, 0]).intersection(
                {"landcover", "transportation", "water"}
            )
        ):
            meta, _, geom, cols = pyogrio.raw.read(p, layer=layer, CLIP="NO")
            fields = dict(zip(meta["fields"], cols))
            for i, kind in enumerate(fields["class"]):
                sub = fields.get("subclass", fields["class"])[i]
                if (
                    layer == "landcover"
                    and kind in ("grass", "wood")
                    and sub
                    in (
                        "park",
                        "grass",
                        "garden",
                        "recreation_ground",
                        "wood",
                        "forest",
                        "grassland",
                        "meadow",
                    )
                ):
                    role = "green"
                elif (
                    layer == "transportation"
                    and kind == "path"
                    and sub in ("footway", "path", "pedestrian", "cycleway", "steps")
                ):
                    if "brunnel" in fields and fields["brunnel"][i]:
                        continue
                    role = "path"
                elif (
                    layer == "water"
                    and kind in ("lake", "pond", "swimming_pool")
                    and ("intermittent" not in fields or not fields["intermittent"][i])
                ):
                    role = "pool"
                else:
                    continue
                if geom[i] is None:
                    continue
                g = sh.make_valid(sh.from_wkb(geom[i])).intersection(box)
                if not g.is_empty:
                    yield (
                        role,
                        local(sh.transform(g, to_geo.transform, interleaved=False)),
                    )


def collect(root, manifest_dir):
    views = json.loads((manifest_dir / "views.json").read_text())
    zone = sh.union_all(
        [
            sh.Point(*xy(lon, lat)).buffer(
                1030 if zoom < 15.5 else 540 if zoom <= 16 else 300
            )
            for lon, lat, zoom, *_ in views.values()
        ]
    )
    parts = {"green": [], "path": [], "pool": []}
    for k, g in read_land(root, manifest_dir):
        if zone.intersects(g):
            parts[k].append(g.intersection(zone))
    green = sh.union_all(
        [q for g in parts["green"] for q in polygons(g) if q.area > 12], grid_size=0.05
    )
    park = green.buffer(8)
    paths = sh.union_all(
        [p for g in parts["path"] for p in lines(g)], grid_size=0.05
    ).intersection(park)
    # Do not cover the modelled Santa Lucia canal or reclassify seasonal rivers.
    pool = sh.union_all(
        [
            p
            for g in parts["pool"]
            for p in polygons(g)
            if 12 < p.area < 5000
            and park.intersects(p)
            and p.centroid.x < xy(-100.308, 25.67)[0]
            and p.distance(sh.Point(*xy(-100.3101, 25.669))) < 480
        ]
    )
    walks = paths.buffer(1.38, quad_segs=2).difference(pool)
    rows = [
        (k, p)
        for k, g in [("park", green), ("parkpath", walks), ("pond", pool)]
        for p in polygons(g)
        if p.area > 4
    ]
    rows.sort(key=lambda r: (r[0], r[1].bounds))
    print(
        "green m2",
        round(green.area),
        "path m",
        round(paths.length),
        "pool m2",
        round(pool.area),
        len(rows),
    )
    return rows


def enhance(rows, land, roads, water, structures, masks=None):
    green = sh.union_all([p for k, p in rows if k == "park"])
    walks = sh.union_all([p for k, p in rows if k == "parkpath"])
    # Leave nearby hardscape intact. A plaza can have separate gardens and paving.
    result = []
    for k, m, g in land:
        if k == "plaza" and green.intersects(g):
            result.extend(
                (k, m, p) for p in polygons(g.difference(green)) if p.area > 2
            )
        else:
            result.append((k, m, g))
    excluded = sh.union_all(
        [
            b[0]
            for b in structures
            if b[0].intersects(walks)
            or any(k == "pond" and b[0].intersects(p) for k, p in rows)
        ]
        + [p for k, m, p in water]
        + [
            p.buffer(m[1] * 0.5)
            for k, m, p in roads
            if k == "road" and p.intersects(walks)
        ]
    )
    if masks is not None:
        excluded = excluded.union(masks)
    for k, p in rows:
        if k == "parkpath":
            result.extend(
                (k, ["", ""], q) for q in polygons(p.difference(excluded)) if q.area > 2
            )
        elif k == "pond":
            water.extend(
                (k, ["", ""], q)
                for q in polygons(p.difference(excluded.buffer(0.3)))
                if q.area > 12
            )
        else:
            result.append((k, ["", ""], p))
    return result
