"""Offline regression tests for the Santa Lucía terrain extension."""
from pathlib import Path
import sys
import unittest
import numpy as np
import shapely as sh

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "compiler"))
from monterrey import decode_bh01, encode_bh01, grading_mode, sample_nw_se_plane
from monterrey_corridor import detail_payload, shore_grid, POOL


class CanalTests(unittest.TestCase):
    def test_interpolation_along_an_oblique_shore(self):
        y, x = np.mgrid[-32:34:2, -32:34:2]
        # Sub-grid boundary, deliberately off all sample centers.
        water = sh.Polygon([(-9, -4.2), (8, 2.1), (8, 4.1), (-9, -2.2)])
        z, wet, support = shore_grid(water, x, y, np.full(x.shape, 522.), 2)
        self.assertGreater(support.sum(), wet.sum())
        for ring in [water.exterior, water.buffer(-.15).exterior]:
            pts = sh.get_coordinates(sh.segmentize(ring, .05))
            h = sample_nw_se_plane(z, (pts[:, 0]+32)/2, (pts[:, 1]+32)/2)
            np.testing.assert_allclose(h, POOL, atol=1e-9)
        self.assertEqual(z[0,0], 522.)

    def test_seam_and_round_trip(self):
        west = np.zeros((17,17))
        east = west.copy()
        west[7,-1] = -2.75
        with self.assertRaisesRegex(ValueError, "seam"):
            detail_payload({(0,0): west}, 16)
        east[7,0] = -2.75
        cells = {(0,0): west, (1,0): east}
        data = detail_payload(cells, 16)
        encoded, _ = encode_bh01(np.full((2,3), 521.75), 32, (0,0), data)
        *_, decoded = decode_bh01(encoded)
        for key, array in cells.items():
            np.testing.assert_array_equal(decoded[key], array)

    def test_rejects_bad_offsets_and_missing_water(self):
        cell = np.zeros((17,17))
        cell[8,8] = 512.
        with self.assertRaisesRegex(ValueError, "overflow"):
            detail_payload({(1,1):cell}, 16)
        y, x = np.mgrid[0:4:2, 0:4:2]
        with self.assertRaisesRegex(ValueError, "outside"):
            shore_grid(sh.box(10,10,20,20), x, y, x+0., 2)

    def test_classification(self):
        for key in ("paseo-santa-lucia", "boulevard-acero", "puente-3-museos",
                    "linea-tres-santa-lucia", "puente-laguna-fundidora"):
            self.assertEqual(grading_mode(key), "br01-corridor")
        self.assertEqual(grading_mode("puente-de-la-unidad"), "br01-study")
        self.assertEqual(grading_mode("nave-ruedas"), "flat-pad")
