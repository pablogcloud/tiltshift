"""Offline migration checks. No model recipe is executed."""
import ast
from copy import deepcopy
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/"compiler"))
from monterrey import build_source_record
from monterrey_lots import city_citations, convert_recipe, stage
from provenance import data_source


class LotMigrationTests(unittest.TestCase):
    def test_bbox_in_both_fields_preserves_geometry(self):
        source = (
            'PLACE = dict(name="Salón", at=[1, 2], replace=[[-26, -34, 27, 45]],\n'
            '             lot=dict(ground=[-27, -35, 28, 46], surface="plaza"))\n'
            'def build(m):\n'
            '    m.prism(PLACE["lot"]["ground"], 0, .1, "abcdef")\n'
        )
        converted = convert_recipe(source, [1, 2])
        tree = ast.parse(converted)
        place = {kw.arg: ast.literal_eval(kw.value) for kw in tree.body[0].value.keywords}
        self.assertEqual(place["replace"], [[(-26, -34), (27, -34), (27, 45), (-26, 45)]])
        self.assertEqual(place["clear"], [[(-27, -35), (28, -35), (28, 46), (-27, 46)]])
        self.assertEqual(place["name"], "Salón")
        self.assertNotIn("lot", place)
        self.assertIn('PLACE["clear"][0]', converted)

    def test_unreviewed_options_and_wrong_origin(self):
        source = "PLACE = dict(at=[1,2], lot={'ground': GROUND, 'driveway': {}})"
        with self.assertRaisesRegex(ValueError, "driveway"):
            convert_recipe(source, [1, 2])
        with self.assertRaisesRegex(ValueError, "origin"):
            convert_recipe(source, [2, 3])

    def test_pinned_snapshot_and_credit(self):
        key = "inegi-topo-g14c27-2021"
        target = build_source_record(keys=[key])["datasets"]
        original = deepcopy(target)
        original[key]["credit"] += " Prior use in a local example."
        source = data_source(original, key, "Topographic site", "Broad placement check")
        doc = dict(version=1, id="monterrey-test/test", origin="survey", license="MIT",
                   description="A test model for a conversion test.", checked="2026-12-26", sources=[source])
        converted = city_citations(doc, "test", original, target)
        self.assertEqual(converted["id"], "monterrey/test")
        self.assertEqual(converted["sources"][0]["credit"], target[key]["credit"])
        original[key]["sha256"] = {"wrong.zip": "0"*64}
        with self.assertRaisesRegex(ValueError, "snapshot"):
            city_citations(doc, "test", original, target)

    def test_idempotence_and_no_overwrites(self):
        with TemporaryDirectory() as td:
            base = Path(td)
            original = {"first": ("# original", {"version": 1})}
            self.assertEqual(stage(base, original), 1)
            self.assertEqual(stage(base, original, check=True), 0)
            (base/"first/model.py").write_text("# manual edit")
            with self.assertRaisesRegex(ValueError, "Conflicting"):
                stage(base, {"new": ("", {}), **original})
            self.assertEqual((base/"first/model.py").read_text(), "# manual edit")
            self.assertFalse((base/"new").exists())
