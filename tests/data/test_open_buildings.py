from collections import Counter
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import numpy as np
import shapely as sh
from city_surveys import open_buildings as ob


class OpenBuildingsTest(unittest.TestCase):
    def test_csv_identity_and_filtering(self):
        src = BytesIO(
            b"latitude,longitude,area_in_meters,confidence,geometry,full_plus_code\n"
            b'3,8,55,0.8,"POLYGON((0 0,2 0,2 2,0 0))",foo\n'
            b'3,4,55,0.2,"POLYGON((0 0,2 0,2 2,0 0))",foo\n'
            b'3,4,55,0.8,"POLYGON((0 0,2 0,2 2,0 0))",foo\n'
        )
        counts = Counter()
        rows = list(ob.candidates(src, (2, 2, 6, 4), "abc", counts))
        self.assertEqual(rows, [(b"POLYGON((0 0,2 0,2 2,0 0))", "abc:4", 0.8)])
        self.assertEqual(counts["small_or_low_confidence"], 1)

    def test_prepare_selects_pinned_or_default_manifest(self):
        config = Path(ob.__file__).with_name("monterrey.json")
        cfg = json.loads(config.read_text())
        source = cfg["sources"][1]
        digest = source["sha256"]
        pinned = f"{ob.TEMPORAL}/manifests/87_EPSG_32614_2023_06_30.json"
        default = f"{ob.TEMPORAL}/manifests/86_EPSG_32614_2023_06_30.json"
        forward = SimpleNamespace(transform_bounds=lambda *bounds: bounds)
        with TemporaryDirectory() as folder, patch.object(ob, "outlines", return_value=[]), \
                patch.object(ob, "reference") as reference, patch.object(ob, "manifest", return_value=[]):
            args = SimpleNamespace(cache=Path(folder), bbox=(-101, 25, -100, 26))
            audit = {"counts": Counter()}
            ob.prepare(args, cfg, forward, audit)
            reference.assert_called_once_with(args.cache / (digest + ".json"), pinned, digest, audit)
            del source["manifest"]
            reference.reset_mock()
            ob.prepare(args, cfg, forward, audit)
            reference.assert_called_once_with(args.cache / "86_EPSG_32614.json", default, digest, audit)

    def test_manifest_joins_partial_s2_token(self):
        source = {
            "affineTransform": dict(scaleX=0.5, scaleY=-0.5, translateX=20, translateY=60),
            "dimensions": {"width": 20, "height": 40},
            "uris": ["da4_2023/tile.tif"],
        }
        catalog = {
            "bands": [
                {"id": v} for v in ["building_fractional_count", "building_height", "building_presence"]
            ],
            "uriPrefix": "gs://open-buildings-temporal-data/v1/geotiffs/31",
            "tilesets": [{"sources": [source]}],
        }
        url, bounds = next(ob.manifest(catalog))
        self.assertTrue(url.endswith("/31da4_2023/tile.tif"))
        self.assertEqual(bounds, (20, 40, 30, 60))
        catalog["bands"].reverse()
        with self.assertRaisesRegex(ValueError, "band order"):
            list(ob.manifest(catalog))

    def test_snap_duplicates_keep_best_score(self):
        poly = sh.box(0, 0, 4, 4)
        counts = Counter()
        groups = {(0, 0): [(poly, "low", 0.71, "test"), (poly.reverse(), "high", 0.93, "test")]}
        ob.deduplicate(groups, counts)
        self.assertEqual([p[1] for p in groups[0, 0]], ["high"])
        self.assertEqual(counts["duplicate_after_snapping"], 1)

    def test_overlap_selects_best_valid_pixel(self):
        a = np.array([[[12, 16, 21]], [[0.8, 0.8, 0.7]]])
        b = np.array([[[9, -99, 65]], [[0.6, 0.9, 0.95]]])
        bounds = (0, 0, 6, 2)
        with patch.object(ob, "read_grid", side_effect=[(a, {}), (b, {})]):
            z, _, _, _, _ = ob.raster(32648, [("a", bounds), ("b", bounds)], 0, 0, bounds)
        self.assertEqual(z.tolist(), [[12.0, 16.0, 65.0]])


if __name__ == "__main__":
    unittest.main()
