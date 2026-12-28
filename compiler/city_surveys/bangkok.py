"""Fit the reviewed Bangkok tower plates and merge them into the pinned base."""

import argparse
from collections import Counter
import csv
import gzip
import json
from pathlib import Path
import shutil
import tempfile

from pyproj import Transformer
import shapely as sh

from city_surveys import open_buildings
from city_surveys.raster import extract, file_hash, verify
from city_surveys.singapore import merge
from city_surveys.temporal_towers import window_hash

ROOT = Path(__file__).parent


def records(table):
    project = Transformer.from_crs(4326, 32647, always_xy=True)
    inverse = Transformer.from_crs(32647, 4326, always_xy=True)
    with table.open() as f:
        for row in csv.DictReader(f):
            x, y = project.transform(float(row["longitude"]), float(row["latitude"]))
            corners = [(x + float(row[f"e{i}"]), y + float(row[f"n{i}"])) for i in range(1, 5)]
            plate = sh.Polygon(corners)
            if not plate.is_valid or not 150 <= plate.area <= 4000 or plate.centroid.distance(sh.Point(x, y)) > 40:
                raise ValueError("Review tower plate for " + row["name"])
            geo = sh.transform(plate, inverse.transform, interleaved=False)
            geo = sh.transform(geo, lambda a: a.round(7))
            yield geo, dict(
                id="bkk:" + row["wikidata"],
                height=float(row["height"]),
                levels=int(row["levels"]),
                source="illustrative-tower+wikidata",
                confidence=None,
            )


def eastern_config(cfg):
    # The adjacent S2 cell shares the same Temporal catalog and UTM zone.
    east = cfg["east"]
    source = next(s for s in cfg["sources"] if s["url"].endswith("/311_buildings.csv.gz"))
    return {
        **cfg,
        **east,
        "sources": [source, cfg["sources"][1]],
        "openBuildings": {**cfg["openBuildings"], "token": "311"},
    }


def reviewed(base, cfg):
    audit = json.loads(base.with_suffix(".audit.json").read_bytes())
    if (
        cfg["id"] != "bangkok" or audit["city"] != "bangkok"
        or file_hash(base) != cfg["baseSha256"] or audit["output_sha256"] != cfg["baseSha256"]
        or window_hash(audit["height_windows"]) != cfg["windowsSha256"]
        or set(audit["archives"].values()) != {s["sha256"] for s in cfg["sources"][:2]}
    ):
        raise ValueError("Expected the reviewed Bangkok base and audit")
    return audit


def build(base, east, target, cfg):
    audit = reviewed(base, cfg)
    other = reviewed(east, eastern_config(cfg))
    receipt = target.with_suffix(".audit.json")
    if target.suffix != ".gz" or target.exists() or receipt.exists():
        raise ValueError("Choose an unused .geojsonl.gz path")
    table = ROOT / "bangkok-towers.csv"
    verify(table, cfg["towerReviewSha256"], audit)
    additions = list(records(table))
    audit.update(base_sha256=cfg["baseSha256"], replaced=[], towers=[p for _, p in additions])
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        path = Path(tmp) / "survey.gz"
        with path.open("wb") as raw, gzip.GzipFile(
            filename="", mode="wb", fileobj=raw, mtime=0, compresslevel=6
        ) as out:
            merge(base, out, additions, audit)
        # S2 partitions by centroid. No reviewed tower is in the eastern cell.
        # Concatenate gzip members so the verified eastern bytes stay intact.
        with east.open("rb") as src, path.open("ab") as dest:
            shutil.copyfileobj(src, dest)
        audit["east"] = other
        counts = dict(Counter(audit["counts"]) + Counter(other["counts"]))
        audit["counts"] = counts
        counts.update(
            base_emitted=counts["emitted"], tower_estimates=len(additions), replaced=len(audit["replaced"])
        )
        counts["emitted"] += len(additions) - counts["replaced"]
        audit["output_sha256"] = file_hash(path)
        if audit["output_sha256"] != cfg["sha256"]:
            raise ValueError("Bangkok extract differs from reviewed release")
        receipt.write_text(json.dumps(audit, indent=2) + "\n")
        path.rename(target)
    print(json.dumps(counts, indent=2))


if __name__ == "__main__":
    cfg = json.loads((ROOT / "bangkok.json").read_bytes())
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    east = commands.add_parser("east")
    east.add_argument("archive", type=Path)
    east.add_argument("output", type=Path)
    east.add_argument("--jobs", type=int, default=3, choices=range(1, 9))
    east.add_argument("--cache", type=Path, default=Path(".cache/city-surveys"))
    east.set_defaults(bbox=None)
    combine = commands.add_parser("combine")
    combine.add_argument("base", type=Path)
    combine.add_argument("east", type=Path)
    combine.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.command == "east":
        spec = cfg["openBuildings"]
        extract(args, "bangkok", spec["epsg"], spec["bounds"], open_buildings.prepare, config=eastern_config(cfg))
    else:
        build(args.base, args.east, args.output, cfg)
