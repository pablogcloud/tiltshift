"""District-by-district regional map and source archive writer for Monterrey."""

import json
import math
from collections import defaultdict
from hashlib import sha256

import buildings
import numpy as np
import pack
import records
import shapely as sh
import tile
from common import ROOT
from monterrey import trim_retained_footprint
from monterrey_inputs import BASE, CITY, EXTENT, ROAD, TILES, connect, nearby, register
from provenance import data_source, digest, require
from rasterio import Affine
from rasterio.features import shapes
from shapely.geometry import shape
from store import lines, polygons

S = 2048
OUTPUT = CITY.out
DIRECTORY = ROOT / "sources" / CITY.id
FEATURES = BASE / "public-realm.json"


def load(p):
    return json.loads(p.read_text())


def setup():
    global bdb, context, topo, topoidx, treecover, habitat, masktree, cut, datasets, checked
    datasets = register(CITY.path)
    checked = load(CITY.path / "source.json")["checked"]
    bdb = connect(TILES)
    context = connect(ROAD)
    topo = selected_land()
    topoidx = sh.STRtree([r[2] for r in topo])
    cover = np.load(BASE / "cover.npz")
    treecover = cover["tree"]
    habitat = cover["land"]
    import runpy

    from art import rectangle
    from landmarks import provenance, recipes

    rings = []
    for path in recipes(CITY):
        provenance(path.parent, datasets)
        item = runpy.run_path(str(path))["PLACE"]
        x, y = CITY.xy(*item["at"])
        angle = math.radians(item.get("angle", 0))
        u, v = math.cos(angle), math.sin(angle)
        for ring in item.get("replace", []):
            if len(ring) == 4 and isinstance(ring[0], (int, float)):
                ring = rectangle(*ring)
            rings.append(
                sh.Polygon([(round(x + i * u - j * v, 3), round(y + i * v + j * u, 3)) for i, j in ring])
            )
    cut = sh.union_all(rings)
    sh.prepare(cut)
    masktree = sh.STRtree(rings)
    DIRECTORY.mkdir(exist_ok=True, parents=True)
    pack.decks = {}


def realname(s):
    return (
        s
        if s and s not in ("N/D", "S/N", "Ninguno", "Sin Nombre", "Ninguna", "Sin Referencia", "No Aplica")
        else ""
    )


def selected_land():
    result = []
    for obj in load(FEATURES):
        attr = obj["properties"]
        kind = attr["layer"]
        r = attr["record"]
        n = realname(r.get("nom_geo"))
        # Only the named and classified contextual records. Never use a locality or a yard as a roof.
        layer = ""
        if kind == "area_publica_a":
            if n.startswith(("Parque", "Paseo Santa", "Jardín")):
                layer = "park"
            elif n.startswith(("Explanada", "Macroplaza", "Plaza ", "Plazuela", "Paseo Morelos")):
                layer = "plaza"
        elif kind == "area_ver_ur50_a":
            layer = "park"
        elif kind in ("pista_aviac50_a", "pista_aviaci_a"):
            layer = "plaza"
        elif kind in ("cuerpo_agua_a", "cuerpo_agua50_a") and r.get("condicion", "").casefold() == "perenne":
            layer = "water"
        elif kind == "canal_a" and n == "Paseo Santa Lucía":
            layer = "water"
        elif kind == "corriente_ag_a" and r.get("condicion") == "Perenne":
            layer = "water"
        if layer:
            a = shape(obj["geometry"])
            if a.is_valid and not a.is_empty:
                result.append((layer, ["" if n.startswith(("Paseo", "Parque Fundidora")) else n, ""], a))
    return result


def clip_areas(x, y):
    # This is the source region's independent classification, simplified per district.
    i, j = (x - EXTENT[0]) // 8, (y - EXTENT[1]) // 8
    a = habitat[j : j + 256, i : i + 256]
    cover = []
    transform = Affine.translation(x, y) * Affine.scale(8, 8)
    for p, k in shapes(a, mask=a > 0, transform=transform):
        q = shape(p)
        if q.area < 3600:
            continue
        for poly in polygons(q.simplify(9, preserve_topology=False)):
            if poly.area > 3500:
                cover.append(("wood" if k == 1 else "lawn", ["", ""], poly))
    return cover


def add_trees(x, y, structures, rawfeatures):
    parks = [g for k, m, g in rawfeatures if k in ("park", "garden") and g.area > 450]
    if not parks:
        return []
    # Sample a representative canopy at some classified cells only inside a documented park.
    i, j = (x - EXTENT[0]) // 8, (y - EXTENT[1]) // 8
    v, u = np.where(treecover[j : j + 256, i : i + 256])
    if not len(v):
        return []
    xx = x + u * 8 + 4
    yy = y + v * 8 + 4
    choice = ((xx // 8 * 49279) ^ (yy // 8 * 18749)) % 7 < 4
    xx, yy = xx[choice], yy[choice]
    q = sh.points(xx, yy)
    tree = sh.STRtree(parks)
    k = np.unique(tree.query(q, predicate="within")[0])
    q = q[k]
    if not len(q):
        return []
    exclusions = [
        g for role, m, g in rawfeatures if role in ("water", "pond", "plaza", "road", "rail", "court")
    ]
    extras = [t[0] for t in structures]
    exclusions.extend(extras)
    if exclusions:
        k = sh.STRtree(exclusions).query(q, predicate="dwithin", distance=4.5)[0]
        q = np.delete(q, np.unique(k))
    if len(q):
        m = masktree.query(q, predicate="dwithin", distance=6)[0]
        q = np.delete(q, np.unique(m))
    trees = []
    for a, b in sh.get_coordinates(q):
        v = buildings.seed(a, b)
        trees.append((a, b, "tree", 5.5 + (v % 14) * 0.32, v, 0))
    return trees


def avenue_lights(x, y, roads, structures, water):
    """Indicative street lighting at level 3, in the spirit of pack.features."""
    avoid = sh.STRtree([g[0] for g in structures] + [p for k, m, p in water])
    lamps = []
    points = []
    angles = []
    for k, (kind, width, _, _, flags, rowid), g in roads:
        if flags or kind not in ("primary", "secondary", "tertiary", "residential", "pedestrian"):
            continue
        if kind == "residential" and (abs(x + 2048) > 7700 or abs(y + 2048) > 5600):
            continue
        if g.length < 28:
            continue
        for dist in np.arange(17, g.length - 6, 47 if kind == "residential" else 38):
            p = g.interpolate(dist)
            if not (x - 9 < p.x < x + S + 9 and y - 9 < p.y < y + S + 9):
                continue
            q = g.interpolate(dist + 1)
            angle = math.atan2(q.y - p.y, q.x - p.x)
            sign = -1 if (rowid + round(dist / 38)) % 2 else 1
            offset = sign * (0.55 * width + 0.9)
            a = p.x - math.sin(angle) * offset
            b = p.y + math.cos(angle) * offset
            if x <= a < x + S and y <= b < y + S:
                points.append(sh.Point(a, b))
                angles.append(angle)
    if not points:
        return lamps
    allowed = np.ones(len(points), dtype=bool)
    for tree, d in ((avoid, 1.75), (masktree, 3.5)):
        allowed[tree.query(points, predicate="dwithin", distance=d)[0]] = False
    for i in np.flatnonzero(allowed):
        lamps.append(("light", [angles[i]], points[i]))
    return lamps


def paint_context(x, y, structures):
    region = sh.box(x - 72, y - 72, x + S + 72, y + S + 72)
    land = clip_areas(x, y)
    docs = [topo[i] for i in sorted(topoidx.query(region))]
    land.extend(t for t in docs if t[0] != "water")
    src = []
    water = []
    roads = []
    extras = []
    bridges = []
    for layer, idx, op, k, name, width, g in nearby(
        context, region.bounds, "land", "road", "stream", "bridge", "regional"
    ):
        if op == "land":
            if k in ("grass", "island"):
                k = "lawn" if k == "grass" else "curb"
            if k in ("lawn", "curb") and g.area < 50:
                continue
            for p in polygons(g):
                if not p.is_valid:
                    p = p.buffer(0)
                label = (
                    name
                    if name not in ("Parque", "Jardín", "Plaza", "Área Verde", "Ninguno", "Sin Nombre")
                    and layer != "m"
                    else ""
                )
                (water if k == "water" else land).append((k, [label, ""], p))
            continue
        for q in lines(g):
            if op == "stream":
                src.append(("stream", [width], q))
            elif op == "bridge":
                if k == "footway":
                    bridges.append(("road", [k, 3, 0, "", 1, 3_000_000 + idx], q))
                # Vehicular lines are not always complete decks. Do not fabricate a deck height.
                else:
                    extras.append(("road", [k, width, 0, "", 0, 2_000_000 + idx], q))
            elif op == "regional":
                extras.append(("road", [k, width, 0, realname(name), 0, 1_000_000 + idx], q))
            elif k == "rail":
                src.append(("rail", [width], q))
            else:
                roads.append(("road", [k, width, 0, realname(name), 0, idx], q))
    roadtree = sh.STRtree([r[2] for r in roads])
    for row in extras:
        if not roadtree.query(
            row[2].interpolate(0.5, normalized=True), predicate="dwithin", distance=5.0
        ).size:
            roads.append(row)
    # The more recent MG canal and the historical reach overlap. Use the latter only for its extension.
    for k, m, p in docs:
        if k != "water":
            continue
        if m[0] == "Paseo Santa Lucía" or p.area < 82000 and p.distance(sh.Point(0, -2200)) < 1300:
            for _, _, b in water:
                if p.intersects(b):
                    p = p.difference(b.buffer(0.45))
        for a in polygons(p):
            if a.area > 28:
                water.append((k, m, a))
    land += water
    features = land + src + roads + bridges
    trees = add_trees(x, y, structures, features)
    features += avenue_lights(x, y, roads, structures, water)
    return features, trees


def select_buildings(i, j):
    query = "select id,code,x,y,z,src,area,geom,sheet,scene from b where ix=? and iy=? order by id"
    result = []
    for row, code, x, y, h, src, area, wkb, sheet, scene in bdb.execute(query, (i, j)):
        poly = sh.from_wkb(wkb)
        if sh.intersects_xy(cut, x, y):
            continue
        clipped = cut.intersects(poly)
        pieces = [poly]
        if clipped:
            if poly.intersection(cut).area > min(area * 0.18, 30):
                continue
            # Preserve the remainder of an adjoining roof at every detail
            # level. Keep the surveyed origin for deterministic tile ownership.
            local = sh.union_all(
                [masktree.geometries[k] for k in masktree.query(poly, predicate="dwithin", distance=5)]
            )
            pieces, _ = trim_retained_footprint(poly, local)
        seed = buildings.seed(x, y)
        style = buildings.skin(h, 0, "warehouse" if area > 2300 and h < 16 else "", "", seed, "monterrey")
        levels = max(1, round(h / (3.8 if style in (3, 4, 5) else 3.15)))
        for piece in pieces:
            result.append(
                (
                    (piece, (x, y), h, style, seed, levels, [], "assumed" if src == 4 else "flat", True),
                    (row, code, src, sheet, scene, clipped),
                )
            )
    return result


def record(key, ordinal, ref):
    row, code, src, sheet, scene, clipped = ref
    refid = f"Plus Code {code}, row {row} in polygon tile 867"
    if clipped:
        refid += " (trimmed at landmark boundary)"
    sources = [data_source(datasets, "open-buildings-867", refid, "Footprint, confidence and area.")]
    if sheet:
        for kind in ["mds", "mdt"]:
            key_id = "inegi-" + kind + "-" + sheet
            sources.append(
                data_source(
                    datasets,
                    key_id,
                    sheet.upper() + ", " + code,
                    "Compare surface and terrain at interior samples.",
                )
            )
    if scene:
        sources.append(data_source(datasets, scene, refid, "June 2023 height and presence samples."))
    reason = {
        1: "Blend of consistent survey and temporal heights.",
        2: "Temporal height estimate.",
        3: "Survey surface minus bare earth.",
        4: "Estimated height from footprint area.",
    }[src]
    require((src not in (1, 2) or scene) and (src not in (1, 3) or sheet), "Missing elevation source")
    return dict(
        version=1,
        id=f"monterrey/3/{key}/{ordinal}",
        license="MIT",
        origin="survey",
        checked=checked,
        description=reason + " Facade and lights are illustrative.",
        sources=sources,
    )


def district(i, j):
    x, y = i * S, j * S
    pairs = select_buildings(i, j)
    bodies = [b for b, _ in pairs]
    features, trees = paint_context(x, y, bodies)
    index = sh.STRtree([p for _, _, p in features])
    detail = defaultdict(list)
    for value, ref in pairs:
        a, b = (math.floor(v / tile.SIZE[3]) for v in value[1])
        detail[a, b].append((value, ref))
    for level in range(3):
        size = min(S, tile.SIZE[level])
        for a, b in pack.sections((x, y, x + S, y + S), size):
            t = tile.Tile(level, a if level else a // 4, b if level else b // 4)
            pack.draw_block(t, a * size, b * size, size, features, bodies, trees, index, None)
            if level:
                t.save(OUTPUT / f"{level}/{a}_{b}.bkt")
            else:
                if bodies:
                    pack.blocks.fill(t, x, y, bodies, features)
                t.save(BASE / f"far/{a}_{b}.bkt")
    packed = {}
    archive = DIRECTORY / f"{i}_{j}.tar.gz"
    tmp = archive.with_suffix(".partial")
    with records.writer(tmp) as tar:
        for a, b in sorted(pack.sections((x, y, x + S, y + S), 512), key=lambda q: f"{q[0]}_{q[1]}"):
            key = f"{a}_{b}"
            t = tile.Tile(3, a, b)
            pack.draw_block(t, a * 512, b * 512, 512, features, [], trees, index, None)
            matches = []
            for value, ref in detail.pop((a, b), []):
                start = len(t.data)
                if buildings.write(t, value):
                    matches.append((t.data[start:], ref))
            path = OUTPUT / f"3/{key}.bkt"
            t.save(path)
            payload = path.read_bytes()
            rows = records.commands(payload, key)
            for n, (command, (original, ref)) in enumerate(zip(rows, matches, strict=True)):
                require(command == original, f"Building command mismatch {key}/{n}")
                records.append(tar, key, n, record(key, n, ref))
            packed[key] = dict(count=len(rows), sha256=sha256(payload).hexdigest())
    require(not detail, "Unassigned roof")
    tmp.replace(archive)
    return dict(sha256=digest(archive), tiles=packed)


def run():
    setup()
    archives = {}
    total = 0
    for n, (i, j) in enumerate(pack.sections(EXTENT, S)):
        entry = district(i, j)
        archives[f"{i}_{j}"] = entry
        total += sum(row["count"] for row in entry["tiles"].values())
        if n % 10 == 0:
            print(n + 1, len(archives), total, flush=True)
    pack.join_far(CITY, EXTENT)
    index = dict(
        version=1,
        city=CITY.id,
        registerSha256=digest(CITY.path / "source.json"),
        count=total,
        archives=archives,
    )
    (DIRECTORY / "index.json").write_text(json.dumps(index, sort_keys=True, indent=2) + "\n")
    (CITY.path / "coverage.json").write_text(
        json.dumps(
            dict(footprints=total, fine_tiles=sum(len(v["tiles"]) for v in archives.values())), indent=2
        )
        + "\n"
    )
    print("Generated", total, "records")


if __name__ == "__main__":
    run()
