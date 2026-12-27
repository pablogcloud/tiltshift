"""Export the ordinary building layer without landmark meshes or placement masks."""

import gzip
import json
from pathlib import Path
import struct
import sys
from zipfile import ZipFile, ZIP_DEFLATED

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "compiler"))
from wire import decode

root, path = map(Path, sys.argv[1:])
manifest = json.loads((root / "city.json").read_bytes())
if manifest["id"] != "philadelphia" or not manifest.get("buildingGrid"):
    raise ValueError(
        "These source and license notices cover only the enriched Philadelphia survey"
    )
source = json.loads((root / "source.json").read_bytes())
lon, lat = manifest["origin"]
sx, sy = manifest["scale"]
license_url = "https://opendatacommons.org/licenses/odbl/1-0/"
notice = f"""Ordinary buildings for {manifest['name']}, OpenFreeMap grid {manifest['buildingGrid']}
This database is available under the Open Database License 1.0 (ODbL).
{license_url}
© OpenStreetMap contributors via OpenFreeMap and OpenMapTiles.
https://www.openstreetmap.org/copyright
USA Structures, Oak Ridge National Laboratory and FEMA. Adapted for 3D display.
https://creativecommons.org/licenses/by/4.0/
See attribution.json for the complete survey credits and source terms.

buildings.geojson has one feature per finest-level building with all its roof faces.
Its coordinates are longitude and latitude. Heights are in metres above grade.
The four directories contain the exact BK01 building commands at each detail
level, including style, seed, anchor, ring and vertex elevation data. Point
commands, custom landmark models and placement masks are excluded.
https://github.com/tiltshift-maps/tiltshift/blob/main/compiler/tile.py
"""
count = 0
with ZipFile(path, "x", compression=ZIP_DEFLATED) as z:
    z.writestr("LICENSE.txt", notice)
    z.writestr(
        "attribution.json",
        json.dumps(
            dict(
                sources=source["sources"],
                attribution=manifest["attribution"],
                origin=[lon, lat],
                scale=[sx, sy],
                buildingGrid=manifest["buildingGrid"],
            ),
            ensure_ascii=False,
            indent=2,
        ),
    )
    for d in range(4):
        for f in sorted((root / str(d)).glob("*.bkt")):
            rows = []
            raw = decode(gzip.decompress(f.read_bytes()), building_commands=rows)
            z.writestr(str(f.relative_to(root)), raw[:9] + b"".join(rows))
    with z.open("buildings.geojson", "w") as out:
        out.write(b'{"type":"FeatureCollection","features":[')
        for f in sorted((root / "3").glob("*.bkt")):
            rows = []
            raw = decode(gzip.decompress(f.read_bytes()), building_commands=rows)
            i, j = struct.unpack_from("<hh", raw, 5)
            for row in rows:
                h, _, _, faces = struct.unpack_from("<HhhH", row, 4)
                pos = 12
                geoms = []
                for _ in range(faces):
                    z0, nr = struct.unpack_from("<HH", row, pos)
                    pos += 4
                    rings = []
                    for r in range(nr):
                        (n,) = struct.unpack_from("<H", row, pos)
                        pos += 2
                        ring = []
                        for _ in range(n):
                            x, y = struct.unpack_from("<hh", row, pos)
                            pos += 4
                            if not z0:
                                pos += 2
                            ring.append(
                                [
                                    lon + ((i + 0.5) * 512 + x / 16) / sx,
                                    lat + ((j + 0.5) * 512 + y / 16) / sy,
                                ]
                            )
                        if len(ring) >= 3:
                            rings.append(ring + [ring[0]])
                        elif r == 0:
                            rings.append([])
                    if rings and rings[0]:
                        geoms.append(dict(type="Polygon", coordinates=rings))
                assert pos == len(row)
                feature = dict(
                    type="Feature",
                    properties=dict(height=h / 10),
                    geometry=dict(type="GeometryCollection", geometries=geoms)
                    if geoms
                    else None,
                )
                if count:
                    out.write(b",")
                out.write(
                    json.dumps(feature, separators=(",", ":"), allow_nan=False).encode()
                )
                count += 1
        out.write(b"]}")
print(count, "buildings", path.stat().st_size, "bytes")
