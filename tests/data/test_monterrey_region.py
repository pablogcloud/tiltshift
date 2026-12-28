"""Small offline checks of the regional writer, independent of raw rasters."""

import base64
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import numpy as np
import shapely as sh

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "compiler"))
import monterrey_inputs as inputs
import monterrey_tiles as tiles
from monterrey_region import finalize
from provenance import register, validate
from world import territory


class RegionTests(unittest.TestCase):
    def test_no_height_masquerades_as_a_measurement(self):
        values = {
            "survey": np.array([101, 0, 101, 0, 0]),
            "recent": np.array([111, 101, 0, 0, 0]),
            "presence": np.array([90, 90, 255, 255, 255]),
        }
        modes, heights = inputs.decide(values, np.array([0.9, 0.9, 0.9, 0.9, 0.77]), np.full(5, 100))
        np.testing.assert_array_equal(modes, [1, 2, 3, 4, 0])
        np.testing.assert_allclose(heights, [10.6, 10, 10, 4.2, 0])

    def test_records_name_the_actual_rasters(self):
        datasets = register(inputs.CITY.path)
        with (
            patch.object(tiles, "datasets", datasets, create=True),
            patch.object(tiles, "checked", "2026-12-27", create=True),
        ):
            args = (42, "75QXMPH2+9X53", 1, "g14c26a3", "open-buildings-temporal-8662c-2023", True)
            doc = tiles.record("0_-3", 7, args)
            validate(doc, "monterrey/3/0_-3/7", datasets)
            self.assertEqual(len(doc["sources"]), 4)
            self.assertIn("trimmed", doc["sources"][0]["record"])
            with self.assertRaisesRegex(ValueError, "Missing elevation"):
                tiles.record("0_-3", 7, (42, args[1], 1, "", args[4], False))

    def test_reviewed_tower_fragments(self):
        mask = sh.box(0, 0, 10, 10)
        roof = sh.box(8, 0, 30, 10)

        class Rows:
            def execute(self, query, params):
                for n, (code, (_, height, _)) in enumerate(tiles.REVIEWED.items()):
                    yield (n, code, 19, 5, height, 0, roof.area, roof.wkb, None, None)

        datasets = register(inputs.CITY.path)
        with (
            patch.object(tiles, "bdb", Rows(), create=True),
            patch.object(tiles, "cut", mask, create=True),
            patch.object(tiles, "masktree", sh.STRtree([mask]), create=True),
            patch.object(tiles, "datasets", datasets, create=True),
            patch.object(tiles, "checked", "2026-12-27", create=True),
        ):
            rows = tiles.select_buildings(0, 0)
            self.assertEqual(len(rows), 7)
            for body, ref in rows:
                self.assertEqual(body[2], tiles.REVIEWED[ref[1]][2])
                doc = tiles.record("0_0", 1, ref)
                validate(doc, "monterrey/3/0_0/1", datasets)
                self.assertEqual(len(doc["sources"]), 3)

    def test_corner_contact_clears_visible_landmark(self):
        mask = sh.box(0, 0, 10, 10)
        roof = sh.box(9, 9, 19, 19)

        class Rows:
            def execute(self, query, params):
                yield (1, "edge", 14, 14, 6, 4, 100, roof.wkb, "", "")
                factory = sh.box(5, 0, 1005, 10)
                yield (3, "factory", 505, 5, 9, 4, factory.area, factory.wkb, "", "")
                yield (2, "duplicate", 5, 5, 6, 4, 100, mask.wkb, "", "")

        with (
            patch.object(tiles, "bdb", Rows(), create=True),
            patch.object(tiles, "cut", mask, create=True),
            patch.object(tiles, "masktree", sh.STRtree([mask]), create=True),
        ):
            result = tiles.select_buildings(0, 0)
            self.assertEqual(len(result), 2)
            self.assertGreater(result[1][0][0].area, 9900)
            self.assertTrue(result[1][0][0].disjoint(mask))
            self.assertGreater(result[0][0][0].distance(mask), 0.19)
            self.assertTrue(result[0][1][-1])

    def test_inland_catalog(self):
        city = inputs.CITY
        with patch("world.land", side_effect=AssertionError("unexpected coastal lookup")):
            coverage = territory(city, inland=True)
        self.assertEqual((coverage["width"], coverage["height"]), (312, 264))
        data = base64.b64decode(coverage["values"])
        self.assertEqual(len(data), 312 * 264)
        self.assertLess(data[0], 255)
        self.assertEqual(data[132 * 312 + 156], 255)

    def test_rejects_partial_region(self):
        with TemporaryDirectory() as tmp, patch.object(inputs.CITY, "out", Path(tmp)):
            (Path(tmp) / "city.json").write_text(json.dumps({"version": 1, "landmarks": []}))
            with self.assertRaisesRegex(ValueError, "Missing or duplicate"):
                finalize(inputs.CITY)
