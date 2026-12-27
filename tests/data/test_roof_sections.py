"""A survey outline can cover several roofs without hosting a custom model."""

from collections import Counter
import json
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import Mock

import shapely as sh

from city_survey import ingest


class RoofSections(TestCase):
    def setUp(self):
        def ring(x, y, u, v):
            return list(sh.box(x / 100000, y / 100000, u / 100000, v / 100000).exterior.coords)

        self.outline = sh.Polygon(ring(0, 0, 55, 30))
        self.source = dict(properties=dict(id=17, height=12), geometry=json.loads(sh.to_geojson(self.outline)))
        self.sections = [
            dict(name="tower", ring=ring(30, 20, 70, 40), height=75.2),
            dict(name="podium", ring=ring(20, -10, 60, 40)),
        ]
        self.cfg = dict(roofSections={"17": self.sections})
        self.city = SimpleNamespace(
            config=self.cfg, xy=lambda x, y: (x * 100000, y * 100000), contains=lambda x, y: True
        )

    def build(self, **kwargs):
        db, counts = Mock(), Counter()
        ingest(self.city, db, [self.source], counts, **kwargs)
        return [call.args[1:] for call in db.add.call_args_list], counts

    def test_excludes_cleared_area_and_clips_to_original_outline(self):
        rows, counts = self.build()
        self.assertEqual(counts["input"], 1)
        self.assertEqual(counts["split_roofs"], 1)
        self.assertEqual(counts["shared_roofs"], 0)
        self.assertEqual([r[:2] for _, r in rows], [["17/tower", 75.2], ["17/podium", 12]])
        tower, base = [p for p, _ in rows]
        self.assertAlmostEqual(tower.area, 250)
        self.assertAlmostEqual(base.area, 800)
        self.assertAlmostEqual(tower.intersection(base).area, 0)
        self.assertAlmostEqual(tower.union(base).symmetric_difference(sh.box(20, 0, 55, 30)).area, 0)
        self.assertEqual(self.build()[1], counts)

    def test_invalid_omissions_fail_closed(self):
        for settings, error in [
            ({"72": self.sections}, "Missing reviewed roof"),
            ({"17": []}, "nonempty list"),
            ({"17": None}, "nonempty list"),
            ({"17": [self.sections[0]] * 2}, "duplicate"),
            ({"17": [{**self.sections[0], "height": 800}]}, "section height"),
            ({"17": [{**self.sections[0], "ring": list(sh.box(1, 1, 2, 2).exterior.coords)}]}, "misses"),
        ]:
            with self.subTest(settings=settings), self.assertRaisesRegex(ValueError, error):
                self.cfg["roofSections"] = settings
                self.build()

    def test_landmark_edits_cannot_target_the_same_row(self):
        self.cfg["worldReplacements"] = ["arena"]
        arena = dict(id="arena", masks=[dict(layers=["building"], ring=list(sh.box(5, 0, 40, 20).exterior.coords))])
        for field in ("retainedWings", "landmarkFragments"):
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "landmark host or fragment"):
                self.cfg[field] = {"17": "arena"}
                self.build(models=[arena])
            del self.cfg[field]
