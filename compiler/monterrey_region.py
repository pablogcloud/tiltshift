"""Rebuild the inland region offline from the city's pinned register.

Run npm run model -- sources before executing any recipes. Use a clean
TILTSHIFT_OUT, with other pinned cities present for a global release audit.
"""

import base64

import bounds
import landmarks
import monterrey_overview
import monterrey_relief
import monterrey_tiles
import records
from common import ROOT, compact_json, place_links
from monterrey_inputs import CITY, roofs, store, verify_inputs
from monterrey_land import compile_cover, topography
from provenance import provenance, read, receipt, require
from world import territory


def finalize(city):
    manifest = city.out / "city.json"
    scene = read(manifest)
    items = scene["landmarks"]
    expected = {p.parent.name for p in landmarks.recipes(city)}
    require(
        len(expected) == len(items) and expected == {m["id"] for m in items}, "Missing or duplicate objects"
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
        home=dict(center=city.config["center"], zoom=16.75, pitch=55, bearing=-28, altitude=23),
        attribution=city.config["sources"] + [city.config["credit"]],
        ceilings=base64.b64encode((city.out / "bounds.bki").read_bytes()).decode(),
    )
    manifest.write_bytes(compact_json(scene) + b"\n")
    catalog = city.out.parent / "catalog.json"
    data = read(catalog) if catalog.exists() else dict(version=1, cities=[])
    entry = {
        k: scene[k]
        for k in ("id", "name", "origin", "bounds", "scale", "home", "attribution", "overview", "terrain")
    }
    entry.update(places=place_links(items), coverage=territory(city), absorbedLots=origins)
    data["cities"] = [row for row in data["cities"] if row["id"] != city.id] + [entry]
    tmp = catalog.with_suffix(".json.part")
    tmp.write_bytes(compact_json(data) + b"\n")
    tmp.replace(catalog)
    print(len(items), "models,", len(ids), "aliases,", len(data["cities"]), "catalog entries")


def build():
    print(verify_inputs(CITY), "verified input files")
    landmarks.run(CITY)
    store()
    roofs()
    topography()
    compile_cover()
    monterrey_tiles.run()
    monterrey_overview.build(*monterrey_overview.prepare())
    monterrey_relief.terrain()
    bounds.run(CITY)
    finalize(CITY)
    print(
        records.audit_archives(CITY.path, CITY.out, ROOT / "sources" / CITY.id, deep=True), "verified roofs"
    )


if __name__ == "__main__":
    build()
