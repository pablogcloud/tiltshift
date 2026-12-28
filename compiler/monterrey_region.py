"""Rebuild the inland region offline from the city's pinned register.

Run npm run model -- sources before executing any recipes. Use a clean
TILTSHIFT_OUT, with other pinned cities present for a global release audit.
"""

import argparse
import base64

import bounds
import landmarks
import monterrey_overview
import monterrey_relief
import monterrey_tiles
import records
from common import compact_json, place_links
from monterrey_inputs import CITY, RAW, raster, register, store, verify_inputs
from monterrey_survey import import_survey, restore_macroplaza
from monterrey_land import compile_cover, topography
from provenance import provenance, read, receipt, require
from world import territory
from monterrey_canopy import build as canopy


def landscape_metadata(city, scene):
    source = read(city.path / "source.json")
    source["datasets"]["inegi-cem3-19"]["use"] = (
        f"Primary 15 m regional elevation grid across Nuevo León, resampled to {city.config['terrainStep']} m BH01 terrain."
    )
    source["landscape"] = {
        "attribution": city.config["sources"],
        "openfreemap": read(city.path / "parks/tiles.json"),
        "license": "https://opendatacommons.org/licenses/odbl/1-0/",
        "clearance": "Google Research Open Buildings v3 footprints under ODbL 1.0. Temporal elevations are not part of the landscape.",
        "trees": "Fuente: INEGI MDS and MDT 1.5 m. Canopies inferred by Tiltshift. Unmeasured park areas have illustrative trees.",
        "ground": "Separate ESA WorldCover background colors only. Excluded from the landscape database.",
        "use": "Tiltshift clipped and combined parks, paths, basins and plazas and generated illustrative vegetation and lights. ODbL 1.0 covers the landscape database. Individual contents retain their source terms.",
    }
    tiles = list(city.out.glob("[0-3]/*.bkt"))
    source["counts"] = dict(tiles=len(tiles), tile_bytes=sum(t.stat().st_size for t in tiles),
                            landmarks=len(scene["landmarks"]))
    (city.out / "source.json").write_bytes(compact_json(source) + b"\n")


def finalize(city):
    manifest = city.out / "city.json"
    scene = read(manifest)
    items = scene["landmarks"]
    expected = {p.parent.name for p in landmarks.recipes(city)}
    require(
        len(expected) == len(items) and expected == {m["id"] for m in items},
        "Missing or duplicate objects",
    )
    origins = city.config["absorbedLots"]
    ids = [p for places in origins.values() for p in places]
    require(len(ids) == len(set(ids)) and set(ids) <= expected, "Invalid lot aliases")
    for item in items:
        src = city.path / "landmarks" / item["id"]
        doc = provenance(src)
        require(
            read(city.out / "landmarks" / item["id"] / "source.json")
            == receipt(landmarks.recipe(src), doc, city.out, item),
            "Stale mesh: " + item["id"],
        )
    # Existing packs may already have these keys in a different order.
    # Keep the wire bytes identical on fresh and incremental builds.
    for field in ("terrain", "overview", "ceilings"):
        scene.pop(field, None)
    scene.update(
        terrain="terrain.bkh",
        overview="overview.bka",
        home=dict(
            center=city.config["center"], zoom=16.75, pitch=55, bearing=-28, altitude=23
        ),
        attribution=city.config["sources"] + [city.config["credit"]],
        ceilings=base64.b64encode((city.out / "bounds.bki").read_bytes()).decode(),
    )
    if monterrey_tiles.park_review is not None:
        landscape_metadata(city, scene)
    manifest.write_bytes(compact_json(scene) + b"\n")
    catalog = city.out.parent / "catalog.json"
    data = read(catalog) if catalog.exists() else dict(version=1, cities=[])
    entry = {
        k: scene[k]
        for k in (
            "id",
            "name",
            "origin",
            "bounds",
            "scale",
            "home",
            "attribution",
            "overview",
            "terrain",
        )
    }
    entry.update(
        places=place_links(items), coverage=territory(city, inland=True), absorbedLots=origins
    )
    # The surrounding towers occlude the original standalone DANA camera.
    for place in entry["places"]:
        if place["id"] == "dana":
            place.update(bearing=132, zoom=18.35)
        elif place["id"] in {
            "levana-oriente",
            "levana-poniente",
            "liu-este",
            "liu-oeste",
            "equus-333",
            "trebol-park",
            "el-arbol",
            "torre-altreca",
            "torre-koi",
            "lovft-valle-poniente",
            "torre-sofia",
        }:
            # Retain headroom above the rooftop labels in the regional view.
            source = next(m for m in items if m["id"] == place["id"])
            place["zoom"] = round(
                source["zoom"] - (0.72 if place["id"] == "liu-este" else 0.38), 2
            )
    data["cities"] = [row for row in data["cities"] if row["id"] != city.id] + [entry]
    tmp = catalog.with_suffix(".json.part")
    tmp.write_bytes(compact_json(data) + b"\n")
    tmp.replace(catalog)
    print(
        len(items),
        "models,",
        len(ids),
        "aliases,",
        len(data["cities"]),
        "catalog entries",
    )


def terrain_inputs():
    data = register(CITY.path)
    return [
        k
        for k in data
        if k.startswith(("inegi-cem3", "inegi-mg", "inegi-topo", "esa-world", "inegi-mds-"))
        or (k.startswith("inegi-mdt-") and k.replace("mdt", "mds") in data)
    ]


def build(survey, records_path, jobs=1):
    keys = terrain_inputs()
    print(verify_inputs(CITY, keys=keys), "verified input files")
    landmarks.run(CITY)
    store()
    import_survey(survey, records_path)
    restore_macroplaza()
    topography()
    compile_cover()
    canopy()
    # Fetch and verify pinned geometry once before starting the worker pool.
    from monterrey_parks import collect
    from monterrey_plaza import patch
    supplement = collect(CITY.temp / "parks", CITY.path / "parks")
    monterrey_tiles.setup()
    monterrey_tiles.bdb.close()
    patch(monterrey_tiles.TILES, monterrey_tiles.cut)
    monterrey_tiles.run(jobs, supplement)
    if jobs > 1:
        monterrey_tiles.setup()
    monterrey_overview.build(*monterrey_overview.prepare())
    # Unpack ground rasters previously materialized by the raw roof stage.
    datasets = register(CITY.path)
    for key in keys:
        if key.startswith("inegi-mdt-"):
            for name in datasets[key]["sha256"]:
                with raster(RAW / name):
                    pass
    monterrey_relief.terrain()
    bounds.run(CITY)
    finalize(CITY)
    print(
        records.audit_archives(
            CITY.path, CITY.out, monterrey_tiles.DIRECTORY, deep=True
        ),
        "verified roofs",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--survey", required=True, help="Audited full-detail Monterrey survey folder"
    )
    parser.add_argument("--records", required=True, help="Matching .records.jsonl.gz")
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    build(args.survey, args.records, args.jobs)
