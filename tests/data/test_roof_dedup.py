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

    def test_nested_tiers_keep_the_lower_ledge(self):
        lower = roof("ledge", h=51.1)
        upper = roof("top", x=.9, w=8.2, h=52.8)
        self.assertEqual(self.ids(lower, upper), ["ledge", "top"])
        self.assertEqual(self.ids(upper, lower), ["top", "ledge"])
        self.assertEqual(self.ids(lower, roof("flat", x=.9, w=8.2, h=51.1)), ["ledge"])

    def test_identical_packed_bases_at_different_heights(self):
        tall = roof("tall", h=31.4)
        self.assertEqual(self.ids(roof("short", .01, 3.1), tall), ["tall"])
        self.assertEqual(self.ids(roof("wing", .04, 3.1), tall), ["wing", "tall"])
        self.assertEqual(self.ids(roof("faces", .01, 3.1, faces=[1]), tall), ["faces", "tall"])

    def test_displaced_tower_is_for_review_only(self):
        from audit_roofs import shifted
        mapped = roof("host", h=74, w=40)
        rows = [mapped, roof("offset", 37, 72.9, 40), roof("low", -37, 6, 40),
                roof("distant", 90, 74, 40)]
        matches = list(shifted(rows, [(mapped[0], 74, "host")]))
        self.assertEqual([a[1][0] for a, _ in matches], ["offset"])
        self.assertEqual(len(self.ids(*rows)), 4)


class CompareTests(unittest.TestCase):
    def test_only_unchanged_commands_count_as_survivors(self):
        from compare_roofs import removed
        self.assertEqual(removed([b"a", b"b", b"a"], [b"a", b"b"]), [(2, b"a")])
        self.assertEqual(removed([b"a", b"b"], [b"b", b"a"]), [])
        for after in ([b"a", b"a"], [b"a", b"c"]):
            with self.assertRaisesRegex(ValueError, "New or modified"):
                removed([b"a", b"b"], after)

    def test_comparison_finds_survivor_in_adjacent_tile(self):
        from compare_roofs import compare
        from tempfile import TemporaryDirectory
        from tile import Tile, rings
        import json
        with TemporaryDirectory() as tmp:
            before, after = [Path(tmp) / name for name in ("before", "after")]
            for folder in (before, after):
                (folder / "3").mkdir(parents=True)
                (folder / "city.json").write_text(json.dumps(dict(id="test", origin=[0, 0], scale=[1, 1])))
                for i in ([0, 1] if folder == before else [1]):
                    x = 511.5 + i
                    t = Tile(3, i, 0)
                    if i == 1:
                        # The podium covers more of the lost area, but the
                        # other tower is a much closer match to its outline.
                        t.building((x, 10), 1, 0, 1, 3, [(3, list(rings(sh.box(x-20, 0, x+20, 20))))])
                    t.building((x, 10), 1, 0, 3, 10, [(10, list(rings(sh.box(x-5, 5, x+5, 15))))])
                    t.save(folder / "3" / f"{i}_0.bkt")
            self.assertEqual(list(compare(before, after)), [
                ["test", "0_0:0", "1_0:1", 10, 10, .9, .9, 10]
            ])
