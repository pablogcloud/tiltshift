"""Check exact export bytes, including packed tree groups and omitted roofs."""
import gzip
import runpy
import sys
import unittest
from collections import Counter
from pathlib import Path
from shapely.geometry import box

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "compiler"))
from tile import Tile
from wire import encode

landscape = runpy.run_path(str(ROOT / "scripts/monterrey-landscape.py"))["landscape"]


class ExportTests(unittest.TestCase):
    def test_landscape_keeps_relative_order_and_excludes_buildings(self):
        tile = Tile(1, 0, 0)
        tile.surface("park", box(20, 20, 60, 60))
        tile.surface("walkbed", box(20, 35, 60, 37))
        first = bytes(tile.data)
        tile.building((90, 90), 1, 8, 2, 7, [(7, [[(80, 80), (100, 80), (100, 100)]])])
        tile.surface("wood", box(0, 0, 100, 100))
        tile.surface("lawn", box(0, 0, 100, 100))
        split = len(tile.data)
        tile.point("lamp", 74, 72, 5, 11)
        tile.canopies([(42, 44, "tree", 9, 11, 0)])
        expected = first + tile.data[split:]
        for raw in (tile.data, encode(tile.data)):
            counts = Counter()
            self.assertEqual(landscape(gzip.compress(raw), 1, "0_0", counts), expected)
            self.assertEqual(sum(counts.values()), 4)
            with self.assertRaises(ValueError):
                landscape(gzip.compress(raw), 1, "0_1", Counter())
