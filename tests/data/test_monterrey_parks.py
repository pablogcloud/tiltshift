"""The supplemental park geometry must respect existing structures and hardscape."""

from pathlib import Path
import sys
import unittest
from unittest.mock import patch
import shapely as sh

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "compiler"))
import monterrey_tiles as tiles
from monterrey_parks import enhance


class ParkTests(unittest.TestCase):
    def test_named_park_and_paved_square(self):
        def area(name):
            return dict(
                properties=dict(layer="area_publica_a", record=dict(nom_geo=name)),
                geometry=sh.geometry.mapping(sh.box(0, 0, 10, 10)),
            )

        with patch.object(
            tiles,
            "load",
            return_value=[
                area("Alameda Alfonso Reyes"),
                area("Macroplaza"),
                area("Explanada de los Héroes"),
            ],
        ):
            self.assertEqual(
                [k for k, _, _ in tiles.selected_land()], ["park", "plaza", "plaza"]
            )

    def test_mixed_square(self):
        lawn = sh.box(0, 0, 10, 20)
        square = sh.box(0, 0, 30, 20)
        result = enhance([("park", lawn)], [("plaza", ["", ""], square)], [], [], [])
        self.assertEqual({k: p.area for k, _, p in result}, {"park": 200, "plaza": 400})

    def test_path_exclusions(self):
        path = sh.box(0, 0, 40, 4)
        roof = sh.box(7, 0, 10, 6)
        mask = sh.box(14, 0, 18, 5)
        pond = sh.box(25, 0, 27, 5)
        road = sh.LineString([(32, -3), (32, 9)])
        result = enhance(
            [("parkpath", path)],
            [],
            [("road", ["primary", 4], road)],
            [("water", [], pond)],
            [(roof,)],
            mask,
        )
        kept = sh.union_all([p for k, _, p in result if k == "parkpath"])
        self.assertEqual(kept.area, 108)
        for forbidden in (roof, mask, pond, road.buffer(2)):
            self.assertEqual(kept.intersection(forbidden).area, 0)

    def test_pool_skips_roof(self):
        water = []
        roof = sh.box(1, 1, 5, 7)
        enhance([("pond", sh.box(0, 0, 10, 20))], [], [], water, [(roof,)])
        self.assertTrue(water and water[0][2].disjoint(roof))


class ChannelTests(unittest.TestCase):
    def test_intermittent_river_is_a_bed_not_open_water(self):
        line = sh.LineString([(0, 0), (20, 10)])
        for name in ("Río Santa Catarina", "Arroyo Elizondo", "Arroyo"):
            kind, _, area = tiles.channel_surface("seasonal", name, 2.6, line)
            self.assertEqual(kind, "beach")
            self.assertTrue(area.covers(line))

    def test_river_and_canal_survive_stroke_culling(self):
        line = sh.LineString([(0, 0), (20, 10)])
        for kind, name in (("stream", "La Silla"), ("stream", "Santa Catarina"), ("canal", "Canal")):
            role, _, area = tiles.channel_surface(kind, name, 6.8, line)
            self.assertEqual(role, "water")
            self.assertTrue(area.covers(line))
        self.assertIsNone(tiles.channel_surface("road", "La Silla", 6.8, line))
        self.assertIsNone(tiles.channel_surface("stream", "Arroyo", 2.6, line))

    def test_surveyed_bank_overrides_parallel_line(self):
        bank = sh.box(12, 3, 55, 9)
        self.assertEqual(tiles.west_channel(sh.LineString([(14, 0), (44, 0)]), bank), [])
        [joined] = tiles.west_channel(sh.LineString([(1, 0), (32, 0)]), bank)
        self.assertAlmostEqual(joined.distance(bank), 0)
        self.assertEqual(joined.bounds[2], 12)


class SurveyCanopyTests(unittest.TestCase):
    def test_no_canopy_from_ground_flat_roofs_or_nodata(self):
        import numpy as np
        from monterrey_canopy import classify
        cells = np.array([[0., 0., 0.], [7., 7., 7.], [0., 5., 8.], [np.nan, 5., 8.]])
        valid, tree = classify(cells)
        self.assertEqual(valid.tolist(), [True, True, True, False])
        self.assertEqual(tree.tolist(), [False, False, True, False])
