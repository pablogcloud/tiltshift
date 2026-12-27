"""A tree or statue in a landmark's courtyard can pass for a building."""

from collections import Counter
import json
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import Mock

import shapely as sh

from city_survey import check_court, ingest


class LandmarkCourts(TestCase):
    def setUp(self):
        # Two wings with open ground between them.
        self.wings = [sh.box(0, 0, 20, 100), sh.box(80, 0, 100, 100)]
        masks = [dict(layers=["building"], ring=list(wing.exterior.coords)) for wing in self.wings]
        self.models = [dict(id="station", masks=masks)]
        self.cfg = dict(landmarkCourts={"7": "station"})
        self.city = SimpleNamespace(
            config=self.cfg, xy=lambda x, y: (x * 100000, y * 100000), contains=lambda x, y: True
        )

    @staticmethod
    def row(key, x):
        geom = sh.box(x, 0.0005, x + 0.00008, 0.00058)
        return dict(properties=dict(id=key, height=24), geometry=json.loads(sh.to_geojson(geom)))

    def test_exclude_only_the_reviewed_shape(self):
        db, counts = Mock(), Counter()
        ingest(self.city, db, [self.row("7", 0.0005), self.row("8", 0.0003)], counts, models=self.models)
        self.assertEqual((counts["input"], counts["indexed"], counts["landmark_courts"]), (2, 1, 1))
        self.assertEqual(db.add.call_args.args[2][0], "8")

    def test_missing_shapes_landmarks_and_shared_reviews_fail(self):
        with self.assertRaisesRegex(ValueError, "Missing reviewed footprint"):
            ingest(self.city, Mock(), [self.row("8", 0.0003)], Counter(), models=self.models)
        with self.assertRaisesRegex(ValueError, "no building masks"):
            ingest(self.city, Mock(), [self.row("7", 0.0005)], Counter(), models=[])
        self.cfg.update(landmarkFragments={"7": "station"}, worldReplacements=["station"])
        with self.assertRaisesRegex(ValueError, "cannot also be part"):
            ingest(self.city, Mock(), [self.row("7", 0.0005)], Counter(), models=self.models)

    def test_large_or_outlying_shapes_are_never_dropped(self):
        court = sh.union_all(self.wings).convex_hull
        check_court("7", sh.box(45, 45, 54, 54), court)
        for geom in (sh.box(30, 30, 41, 41), sh.box(96, 40, 104, 48), sh.box(120, 0, 125, 5)):
            with self.subTest(bounds=geom.bounds), self.assertRaisesRegex(ValueError, "no longer matches"):
                check_court("7", geom, court)
