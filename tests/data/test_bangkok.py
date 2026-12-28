import gzip
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from city_survey import config_for
from city_surveys.bangkok import ROOT, build, eastern_config, records, window_hash
from city_surveys.raster import file_hash


class BangkokTest(unittest.TestCase):
    def test_towers(self):
        table = ROOT / "bangkok-towers.csv"
        cfg = config_for("bangkok")
        self.assertEqual(file_hash(table), cfg["towerReviewSha256"])
        towers = list(records(table))
        self.assertEqual(len(towers), 8)
        self.assertEqual(len({props["id"] for _, props in towers}), len(towers))
        for shape, props in towers:
            self.assertTrue(shape.is_valid)
            self.assertTrue(100.49 < shape.centroid.x < 100.56 and 13.70 < shape.centroid.y < 13.80)
            self.assertTrue(100 < props["height"] <= 320)
            self.assertTrue(20 <= props["levels"] < 90)

    def test_two_cells_and_wrong_receipt(self):
        cfg = config_for("bangkok")
        self.assertEqual(eastern_config(cfg)["openBuildings"]["token"], "311")
        with TemporaryDirectory() as folder:
            west, east, out = [Path(folder) / name for name in ("west.gz", "east.gz", "merged.gz")]
            for path, part, key, x in [(west, cfg, "30f", 100.4), (east, cfg["east"], "311", 100.7)]:
                row = dict(type="Feature", properties=dict(id=key),
                           geometry=dict(type="Polygon", coordinates=[[
                               [x, 13.7], [x + 0.001, 13.7], [x, 13.701], [x, 13.7]
                           ]]))
                path.write_bytes(gzip.compress((json.dumps(row) + "\n").encode()))
                part.update(baseSha256=file_hash(path), windowsSha256=window_hash([]))
                sources = cfg["sources"] if path == west else eastern_config(cfg)["sources"]
                audit = dict(city="bangkok", output_sha256=file_hash(path), height_windows=[],
                             counts=dict(emitted=1), archives={s["name"]: s["sha256"] for s in sources[:2]})
                path.with_suffix(".audit.json").write_text(json.dumps(audit))
            with self.assertRaisesRegex(ValueError, "base and audit"):
                build(east, west, out, cfg)
            with self.assertRaisesRegex(ValueError, "differs"):
                build(west, east, out, cfg)
            self.assertFalse(out.exists())
