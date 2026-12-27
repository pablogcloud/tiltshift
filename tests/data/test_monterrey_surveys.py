"""Registration is specific to the named lots, source snapshots and credits."""
from copy import deepcopy
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "compiler"))
from provenance import LOT_SURVEYS, data_source, register


class MonterreySurveys(unittest.TestCase):
    def test_reviewed_inputs(self):
        with TemporaryDirectory() as folder:
            city = Path(folder) / "monterrey-test"
            city.mkdir()
            path = city / "source.json"
            items = {k: dict(item, use="Confirm landmark position")
                     for k, (prefix, item) in LOT_SURVEYS.items() if prefix == "monterrey"}
            self.assertIn("inegi-mg-19-2025", items)
            self.assertIn("open-buildings-temporal-8662c-2023", items)
            for sheet in (
                "g14c15d4", "g14c16d2", "g14c16d3", "g14c16e3", "g14c16e4",
                "g14c25c3", "g14c25c4", "g14c26a1", "g14c26a3", "g14c26a4",
            ):
                for kind in ("mds", "mdt"):
                    record = items[f"inegi-{kind}-{sheet}"]
                    self.assertIn(sheet.upper(), record["name"])
                    self.assertEqual(len(record["sha256"]), 1)
            for sheet in (
                "g14c15b2", "g14c15c1", "g14c15d4", "g14c16d3", "g14c16e3",
                "g14c25c3", "g14c25c4", "g14c26a1", "g14c26a3", "g14c26a4",
                "g14c27d1", "g14c27e3",
            ):
                for kind in ("mds", "mdt"):
                    record = items[f"inegi-lidar-{kind}-{sheet}"]
                    self.assertIn(sheet.upper(), record["name"])
                    self.assertEqual(len(record["sha256"]), 1)
                    self.assertIn("2008" if sheet == "g14c27e3" else "2007", record["name"])
            self.assertIn("inegi-topo-g14c27-2021", items)
            self.assertIn("inegi-topo-g14c15-2021", items)
            temporal = {
                "open-buildings-temporal-8662c-2023-abasolo": "tile_63LjVIo0wQI.tif",
                "open-buildings-temporal-86634-2023-san-juan": "tile_U0qSIrXxmhA.tif",
                "open-buildings-temporal-8662c-2023-garcia": "tile_Z-UqzrYVZyU.tif",
                "open-buildings-temporal-8662c-2023-west": "tile_2zXsb-BTGbs.tif",
                "open-buildings-temporal-8662c-2023-northeast": "tile_6MwCNC1ZmVU.tif",
                "open-buildings-temporal-8662c-2023-hidalgo": "tile_afxFNPWg2PE.tif",
                "open-buildings-temporal-8662c-2023": "tile_in1W4gABjiE.tif",
                "open-buildings-temporal-8662c-2023-cadereyta": "tile_QtKGAomnfe0.tif",
            }
            self.assertTrue(temporal.keys() <= items.keys())
            for key, item in items.items():
                if key in temporal:
                    self.assertEqual(item["terms"], "CC-BY-4.0")
                    self.assertIn("Google Research", item["credit"])
                    self.assertEqual(set(item["sha256"]), {temporal[key]})
                else:
                    self.assertTrue(key.startswith("inegi-"))
                    self.assertEqual(item["terms"], "INEGI-Libre-Uso")
                if "-mds-" in key:
                    self.assertIn(key.replace("mds", "mdt"), items)
            doc = dict(version=1, city=city.name, checked="2026-12-26",
                       scope="Test the approved Monterrey survey snapshots", datasets=items)
            path.write_text(json.dumps(doc))
            datasets = register(city)
            for key, item in items.items():
                record = data_source(datasets, key, "Test selection", "Confirm landmark position")
                self.assertEqual(record["credit"], item["credit"])
                for field in ("credit", "sha256", "url", "termsUrl", "terms"):
                    bad = deepcopy(doc)
                    del bad["datasets"][key][field]
                    path.write_text(json.dumps(bad))
                    with self.assertRaises(ValueError):
                        register(city)
            other = Path(folder) / "elsewhere"
            other.mkdir()
            (other / "source.json").write_text(json.dumps(dict(doc, city=other.name)))
            with self.assertRaisesRegex(ValueError, "Wrong city"):
                register(other)


if __name__ == "__main__":
    unittest.main()
