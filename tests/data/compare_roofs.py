"""Check a removal-only rebuild independently of the compiler's selection rules."""

import argparse
from collections import Counter
import csv
from functools import lru_cache
import gzip
import json
from pathlib import Path
import sys

from audit_roofs import flat_roof
from tile import SIZE
from wire import decode


def commands(path):
    result = []
    if path.exists():
        decode(gzip.decompress(path.read_bytes()), building_commands=result)
    return result


def removed(before, after):
    """Require every new command to have existed byte-for-byte in this tile."""
    counts = Counter(after)
    lost = []
    for i, cmd in enumerate(before):
        if counts[cmd]:
            counts[cmd] -= 1
        else:
            lost.append((i, cmd))
    if any(counts.values()):
        raise ValueError("New or modified building command")
    return lost


def footprint(cmd, x, y):
    row = flat_roof(cmd, (x + .5) * SIZE[3], (y + .5) * SIZE[3])
    if row is None:
        return None
    p, h = row
    # A narrow ring can touch itself after tile quantization.
    return (p if p.is_valid else p.buffer(0)), h


def compare(before, after):
    old, new = [json.loads((folder / "city.json").read_bytes()) for folder in (before, after)]
    if any(old[key] != new[key] for key in ("id", "origin", "scale")):
        raise ValueError("Different cities or coordinate frames")
    def paths(folder):
        return {p.name for p in (folder / "landmarks").glob("*.bkm")}

    if paths(before) != paths(after):
        raise ValueError("Different model inventories")
    for name in paths(before):
        if (before / "landmarks" / name).read_bytes() != (after / "landmarks" / name).read_bytes():
            raise ValueError(f"Changed landmark mesh {name}")

    @lru_cache(24)
    def nearby(x, y):
        rows = []
        for i, cmd in enumerate(commands(after / "3" / f"{x}_{y}.bkt")):
            roof = footprint(cmd, x, y)
            if roof:
                rows.append((f"{x}_{y}:{i}", *roof))
        return rows

    names = [{p.name for p in (folder / "3").glob("*.bkt")} for folder in (before, after)]
    if not all(names):
        raise ValueError("Missing detail tiles")
    for name in sorted(names[0] | names[1]):
        a, b = before / "3" / name, after / "3" / name
        if a.exists() and b.exists() and a.read_bytes() == b.read_bytes():
            continue
        x, y = map(int, a.stem.split("_"))
        for index, cmd in removed(commands(a), commands(b)):
            key = f"{a.stem}:{index}"
            row = footprint(cmd, x, y)
            if not row or not row[0].area:
                raise ValueError(f"Inspect changed complex roof {key}")
            p, height = row
            best, match, top, area, score = 0, "", "", 0, 0
            for u in range(x - 1, x + 2):
                for v in range(y - 1, y + 2):
                    for address, q, h in nearby(u, v):
                        if p.intersects(q):
                            overlap = p.intersection(q).area
                            # A whole podium can also cover the lost roof.
                            # Prefer its actual counterpart over a larger host.
                            iou = overlap / (p.area + q.area - overlap)
                            if iou > score:
                                best, match, top, area, score = overlap, address, h, q.area, iou
            yield [old["id"], key, match, height, top, round(best / p.area, 5),
                   round(best / area, 5) if area else 0, round(p.area - best, 2)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()
    rows = list(compare(args.before, args.after))
    writer = csv.writer(sys.stdout)
    writer.writerow(["city", "removed", "survivor", "old_m", "kept_m", "old_covered",
                     "kept_covered", "outside_survivor_m2"])
    writer.writerows(rows)
