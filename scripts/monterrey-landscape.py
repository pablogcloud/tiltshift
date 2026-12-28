"""Export the exact landscape database for a reviewed Monterrey release."""
import gzip
import hashlib
import json
import struct
import sys
from collections import Counter
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "compiler"))
import tile
from wire import decode

NOTICE = """Monterrey landscape database · Open Database License 1.0
https://opendatacommons.org/licenses/odbl/1-0/
© OpenStreetMap contributors https://www.openstreetmap.org/copyright
via OpenFreeMap https://openfreemap.org/ and OpenMapTiles https://openmaptiles.org/
Tiltshift selected and clipped parks, paths and pools, adjusted plazas, and
generated illustrative tree and lamp positions. This database license does
not replace the licenses of individual contents. See attribution.json and
source.json for credits, metadata, modifications and original terms.
Fuente: INEGI. Adapted by Tiltshift without INEGI endorsement.
Google Research Open Buildings v3 footprints for clearance · ODbL 1.0
https://sites.research.google/gr/open-buildings/
Separate color and building layers, excluded from this database, use CC BY 4.0.
https://creativecommons.org/licenses/by/4.0/
© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data
(2021) processed by ESA WorldCover consortium.

Directories 0 through 3 contain uncompressed BK01 landscape records at
every detail level in original relative order. Public-space surfaces, road, point,
label and canopy commands are included. Independent buildings, roof fixtures,
landmark meshes, wood/lawn ground tint and elevation rasters are excluded. The overview does not
consume the park supplement. See tile.py for the binary layout and enums.
Positions are relative to each tile centre, east and north, in units per
metre given by UNIT. Divide metres by scale and add origin for lon/lat.
The supplied tile.py implementation is separate MIT-licensed code.
"""


def landscape(payload, level, key, counts):
    rows = []
    raw = decode(gzip.decompress(payload), landscape_commands=rows)
    if raw[:9] != struct.pack("<4sBhh", b"BK01", level, *map(int, key.split("_"))):
        raise ValueError(f"Wrong tile {level}/{key}")
    # Park features are encoded as park, plaza, walkbed and pond. The
    # independent background color surfaces never control tree placement.
    rows = [r for r in rows if not (r[0] == 1 and r[1] in (tile.SURFACE["wood"], tile.SURFACE["lawn"]))]
    counts.update((level, r[0], r[1]) for r in rows)
    return raw[:9] + b"".join(rows)


def export(root, dest):
    city = json.loads((root / "city.json").read_bytes())
    if city["id"] != "monterrey" or not any(
        a["href"] == "https://www.openstreetmap.org/copyright" for a in city["attribution"]
    ):
        raise ValueError("Expected Monterrey with the park supplement")
    source = json.loads((root / "source.json").read_bytes())
    parks = ROOT / "surveys/monterrey/parks"
    if source["landscape"]["openfreemap"] != json.loads((parks / "tiles.json").read_bytes()):
        raise ValueError("Park source mismatch")
    paths = list(root.glob("[0-3]/*.bkt"))
    if (len(paths) != source["counts"]["tiles"] or
            sum(p.stat().st_size for p in paths) != source["counts"]["tile_bytes"]):
        raise ValueError("Incomplete landscape input")
    counts = Counter()
    checks = {}
    with ZipFile(dest, "x", ZIP_DEFLATED) as z:
        z.writestr("LICENSE.txt", NOTICE)
        z.write(ROOT / "compiler/tile.py", "tile.py")
        z.write(ROOT / "LICENSE", "LICENSE-code.txt")
        z.write(root / "source.json", "source.json")
        for name in ("views", "tiles"):
            z.write(ROOT / f"surveys/monterrey/parks/{name}.json", name+".json")
        z.writestr("attribution.json", json.dumps(
            {k: city[k] for k in ("origin", "scale", "bounds", "attribution")}, ensure_ascii=False, indent=2))
        for level in range(4):
            paths = sorted((root / str(level)).glob("*.bkt"))
            if not paths:
                raise ValueError(f"Empty level {level}")
            for path in paths:
                name = path.relative_to(root).as_posix()
                payload = path.read_bytes()
                data = landscape(payload, level, path.stem, counts)
                checks[name] = [hashlib.sha256(b).hexdigest() for b in (payload, data)]
                z.writestr(name, data)
        if not all(counts[3, 1, tile.SURFACE[k]] for k in ("plaza","park","pond","walkbed")):
            raise ValueError("Missing landscape features")
        z.writestr("sha256.json", json.dumps(checks, sort_keys=True))
    with ZipFile(dest) as z:
        if z.testzip() or len(z.namelist()) != len(checks) + 8:
            raise ValueError("Invalid archive")
        for name, (_, expected) in checks.items():
            if hashlib.sha256(z.read(name)).hexdigest() != expected:
                raise ValueError(name)
    print(len(checks), "tiles", sum(counts.values()), "commands")
    print(hashlib.sha256(dest.read_bytes()).hexdigest(), dest)


if __name__ == "__main__":
    export(*map(Path, sys.argv[1:]))
