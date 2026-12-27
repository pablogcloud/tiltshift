"""Read-only check of the full-detail building commands in one pack or catalog."""

import argparse
import csv
import gzip
import json
from pathlib import Path
import struct
import sys

import numpy as np
import shapely as sh

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "compiler"))
from buildings import distinct_outlines
from tile import SIZE, UNIT
from wire import decode


def flat_roof(command, x, y):
    """Read the same quantized vertices as the viewer. Preserve holes."""
    height, _, _, count = struct.unpack_from("<HhhH", command, 4)
    if count != 1:
        return None
    elevation, paths = struct.unpack_from("<HH", command, 12)
    if not elevation or not paths:
        return None
    at, rings = 16, []
    for _ in range(paths):
        n = struct.unpack_from("<H", command, at)[0]
        at += 2
        if n < 3:
            return None
        points = struct.iter_unpack("<hh", command[at:at+4*n])
        rings.append([(x+u/UNIT[3], y+v/UNIT[3]) for u, v in points])
        at += 4*n
    if at != len(command):
        raise ValueError("Unexpected roof encoding")
    return sh.Polygon(rings[0], rings[1:]), height / 10


def shifted(records, references):
    """Triage only. A similar tower could be a real neighbor or a newer structure."""
    tall = [(g, t) for g, t in records if t[1] >= 25 and g.is_valid and g.area >= 80]
    tree = sh.STRtree([p for p, _ in tall])
    for target, height, key in references:
        if height < 25 or target.area < 80 or not target.is_valid:
            continue
        reach = min(75, .7 * height)
        for i in tree.query(target.centroid.buffer(reach)):
            p, t = tall[i]
            distance = target.centroid.distance(p.centroid)
            if not 5 <= distance <= reach or abs(t[1] - height) > .1 * height:
                continue
            if not .5 <= p.area / target.area <= 2:
                continue
            if p.intersection(target).area <= .15 * min(p.area, target.area):
                yield (p, t), (target, [key, height])


def scan(folder, reference=None):
    meta = json.loads((folder / "city.json").read_bytes())
    origin, scale = meta["origin"], meta["scale"]
    if not (folder / "3").is_dir():
        raise ValueError(f"Missing detail directory in {folder}")
    records, findings = [], []
    count = 0
    for tile in sorted((folder / "3").glob("*.bkt")):
        commands = []
        data = decode(gzip.decompress(tile.read_bytes()), building_commands=commands)
        level, i, j = struct.unpack_from("<Bhh", data, 4)
        if level != 3 or tile.stem != f"{i}_{j}":
            raise ValueError(f"Unexpected tile address {tile}")
        count += len(commands)
        for index, command in enumerate(commands):
            row = flat_roof(command, (i+.5)*SIZE[3], (j+.5)*SIZE[3])
            if row:
                poly, height = row
                records.append((poly, [f"{tile.stem}:{index}", height, 0, 0, "", []]))

    def report(kind, a, b):
        p, t = a
        q, u = b
        lng, lat = np.array(p.centroid.coords[0]) / scale + origin
        overlap = p.intersection(q).area / max(p.area, q.area)
        findings.append([meta["id"], kind, t[0], u[0], t[1], u[1], round(100 * overlap, 3),
                         round(p.centroid.distance(q.centroid), 2), round(lng, 7), round(lat, 7)])

    discarded = []
    distinct_outlines(records, discarded=discarded, packed=True)
    for a, b in discarded:
        report("overlap", a, b)
    if reference:
        def refs():
            for f in json.loads(reference.read_bytes())["features"]:
                props = f["properties"]
                g = sh.from_geojson(json.dumps(f["geometry"]))
                local = sh.transform(sh.force_2d(g), lambda xy: (xy - origin) * scale)
                yield local, float(props["height"]), f.get("id", props.get("id", "reference"))
        for a, b in shifted(records, refs()):
            report("review-shift", a, b)
    return [meta["id"], count, count-len(records), len(discarded), len(findings)-len(discarded)], findings


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("root", type=Path, help="Directory with city.json or catalog.json")
    cli.add_argument("output", type=Path, help="New output directory")
    cli.add_argument("--reference", type=Path, help="Single city only. Independent WGS84 GeoJSON roofs with height in metres.")
    args = cli.parse_args()
    folders = [args.root]
    if not (args.root / "city.json").exists():
        if args.reference:
            cli.error("Choose a single city for the reference check")
        folders = [args.root / city["id"] for city in json.loads((args.root / "catalog.json").read_bytes())["cities"]]
    args.output.mkdir(parents=True, exist_ok=False)
    with (args.output / "cities.csv").open("w", newline="") as log, (args.output / "roofs.csv").open("w", newline="") as file:
        totals, rows = csv.writer(log), csv.writer(file)
        totals.writerow(["city", "commands", "complex_or_degenerate", "overlap", "review_shift"])
        rows.writerow(["city", "check", "tile_command", "other", "height_m", "other_m", "mutual_percent",
                       "distance_m", "longitude", "latitude"])
        for folder in folders:
            summary, findings = scan(folder, args.reference)
            totals.writerow(summary)
            rows.writerows(findings)
            print(*summary, flush=True)


if __name__ == "__main__":
    main()
