"""Regression tests for the shared packer and isolated survey compiler."""

import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

import shapely as sh

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "compiler"))
import buildings


def roof(key, x=0, h=12, w=10, faces=None):
    return sh.box(x, 0, x + w, 10), [key, h, 0, 0, "", faces or []]


class RoofTests(unittest.TestCase):
    def ids(self, *rows):
        return [data[0] for _, data in buildings.distinct_outlines(rows)]

    def test_exact_footprints_use_the_best_visible_geometry_in_every_city(self):
        shape, tags = roof("plain")
        detailed = roof("detail", faces=[1])
        reversed_ring = sh.reverse(shape), tags
        for rows in ([detailed, reversed_ring], [reversed_ring, detailed]):
            self.assertEqual(self.ids(*rows), ["detail"])
        # Same polygon, different vertex count.
        self.assertEqual(self.ids((shape.segmentize(5), tags), roof("tall", h=30)), ["tall"])

    def test_no_transitive_deletion(self):
        a, b, c = roof("a", h=12.4), roof("b", 1.5), roof("c", 3)
        self.assertEqual(self.ids(a, b, c), ["a", "c"])
        self.assertEqual(self.ids(c, b, a), ["c", "a"])

    def test_courtyards_podiums_wings_and_parallel_towers(self):
        self.assertEqual(self.ids(roof("a"), roof("b", x=10)), ["a", "b"])
        self.assertEqual(self.ids(roof("a"), roof("b", x=2.1)), ["a", "b"])
        self.assertEqual(self.ids(roof("a"), roof("b", x=.1, h=80)), ["a", "b"])
        self.assertEqual(self.ids(roof("a"), roof("b", x=.1, faces=[1])), ["a", "b"])
        self.assertEqual(self.ids(roof("outer"), roof("inner", w=4)), ["outer", "inner"])
        self.assertEqual(self.ids(roof("a", h=0), roof("b", x=.1, h=0)), ["a", "b"])
        outer, tags = roof("shell")
        hollow = outer.difference(sh.box(.5, .5, 9.5, 9.5))
        self.assertEqual(self.ids((hollow, tags), roof("full")), ["shell", "full"])
        self.assertEqual(self.ids(roof("actual", h=74, w=40), roof("offset", 37, 72.9, 40)),
                         ["actual", "offset"])

    def test_both_pack_paths_keep_reference_order(self):
        a, b, c = roof("a"), roof("b", .5, 12.2), roof("c", 20)
        street = ["", 5, 1, 0, "", "", "", "", 0, "existing"]
        rows = [("building", t, p) for p, t in (a, b, c)]
        rows += [("infill", street, a[0]), ("infill", street, roof("f", 40)[0]),
                 ("infill", street[:-1] + ["extra"], roof("g", 40.1)[0])]
        for key in ("nyc", "bos", "sample"):
            refs = []
            selected = buildings.match(rows, SimpleNamespace(key=key, config={}), references=refs)
            self.assertEqual(len(selected), 3)
            self.assertEqual(refs, ["b", "c", "existing"])

    def test_rounding_to_detail_tile_units(self):
        self.assertEqual(self.ids(roof("a", h=7.36), roof("b", .5, 7.94)), ["b"])
        self.assertEqual(self.ids(roof("a"), roof("b", 2.015)), ["a"])

    def test_displaced_tower_is_for_review_only(self):
        from audit_roofs import shifted
        mapped = roof("host", h=74, w=40)
        rows = [mapped, roof("offset", 37, 72.9, 40), roof("low", -37, 6, 40),
                roof("distant", 90, 74, 40)]
        matches = list(shifted(rows, [(mapped[0], 74, "host")]))
        self.assertEqual([a[1][0] for a, _ in matches], ["offset"])
        self.assertEqual(len(self.ids(*rows)), 4)
