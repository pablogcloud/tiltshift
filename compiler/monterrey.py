"""Monterrey metropolitan city-pack compiler helpers and integration checks.

See docs/data/monterrey-city-pack.md for bounds, source licensing, INEGI
elevation validation, and how this pack relates to Tiltshift's city_surveys
pipeline. Core frame, terrain, height fusion, and replacement helpers depend
only on the standard library, NumPy, and Shapely so offline checks run in the
lightweight model environment without raster or network dependencies.
"""

import argparse
from datetime import date
import gzip
import json
import math
from pathlib import Path
import struct

import numpy as np
import shapely as sh

from common import RAW, City
from monterrey_sources import SOURCES
from provenance import digest, register, require

# Preserve the live survey extent. The last row and column extend past the
# northern and eastern edges so that every point has a full sampling cell.
ORIGIN = (-100.296, 25.693)
BOUNDS = (-32768, -32768, 47104, 34816)
DISTRICT_SIZE = 2048
# The renderer tessellates 512 m tiles from a common grid. A fractional cell
# at a tile edge makes the base terrain intersect the draped land cover.
TERRAIN_STEP = 64
FINE_STEP = 2
SUBDIVISIONS = TERRAIN_STEP // FINE_STEP
MAX_BH01_VERTICES = 4_000_000

# Latin America building presence threshold from Sirko et al. (arXiv:2310.11622, Table 11).
LATIN_AMERICA_PRESENCE = 0.37

# Eleven already-modeled landmarks whose sloped sites, sunken pitches, or
# two-bank spans require coordinated terrain rather than flat standalone lots.
TERRAIN_LANDMARKS = (
    "antiguo-santuario-de-guadalupe",
    "basilica-de-guadalupe",
    "biblioteca-fray-servando",
    "estadio-borregos",
    "palacio-del-obispado",
    "palacio-municipal-santiago",
    "puente-de-la-unidad",
    "santiago-apostol",
    "teatro-de-la-ciudad",
    "top-corporativo",
    "torre-amatis",
)


# Never generate a separate flat pad under the draped walks or viaducts.
CORRIDOR_LANDMARKS = frozenset({
    "estacion-santa-lucia", "estacion-colonia-obrera",
    "boulevard-acero", "cascada-santa-lucia", "embarcadero-museos",
    "explanadas-santa-lucia", "linea-tres-santa-lucia", "pasarelas-domingo-gayoso",
    "paseo-santa-lucia", "puente-3-museos", "puente-felix-u-gomez",
    "puente-laguna-fundidora",
})


def grading_mode(key: str) -> str:
    if key in CORRIDOR_LANDMARKS:
        return "br01-corridor"
    return "br01-study" if key in TERRAIN_LANDMARKS else "flat-pad"


def city_scale(lat_deg: float = ORIGIN[1]) -> tuple[float, float]:
    """WGS84 local metric scale (metres per degree lon, lat), matching common.City."""
    phi = math.radians(lat_deg)
    w2 = 1.0 - 0.00669437999014 * math.sin(phi) ** 2
    sx = math.pi / 180.0 * 6378137.0 * math.cos(phi) / math.sqrt(w2)
    sy = math.pi / 180.0 * 6378137.0 * (1.0 - 0.00669437999014) / (w2 ** 1.5)
    return sx, sy


SCALE = city_scale(ORIGIN[1])


def to_xy(lon: float, lat: float, origin: tuple[float, float] = ORIGIN) -> tuple[float, float]:
    """Convert WGS84 longitude/latitude into the local east/north frame in metres."""
    sx, sy = city_scale(origin[1])
    return (lon - origin[0]) * sx, (lat - origin[1]) * sy


def to_ll(x: float, y: float, origin: tuple[float, float] = ORIGIN) -> tuple[float, float]:
    """Convert local east/north metres back to WGS84 longitude/latitude."""
    sx, sy = city_scale(origin[1])
    return origin[0] + x / sx, origin[1] + y / sy


def geographic_bounds(
    bounds: tuple[int, int, int, int] = BOUNDS,
    origin: tuple[float, float] = ORIGIN,
) -> tuple[float, float, float, float]:
    """Return (west, south, east, north) WGS84 limits for a metric frame."""
    west, south = to_ll(bounds[0], bounds[1], origin)
    east, north = to_ll(bounds[2], bounds[3], origin)
    return west, south, east, north


def in_bounds(
    x: float,
    y: float,
    bounds: tuple[int, int, int, int] = BOUNDS,
    pad: float = 0.0,
) -> bool:
    """Test whether local metric coordinates lie within the half-open city frame."""
    a, b, c, d = bounds
    return a - pad <= x < c + pad and b - pad <= y < d + pad


def district_index(x: float, y: float, size: int = DISTRICT_SIZE) -> tuple[int, int]:
    """Return the level-1 district address (ix, iy) containing local point (x, y)."""
    return math.floor(x / size), math.floor(y / size)


def grid_shape(
    bounds: tuple[int, int, int, int] = BOUNDS,
    step: int = TERRAIN_STEP,
) -> tuple[int, int]:
    """Return (rows, cols) for the BH01 terrain grid and verify alignment and limits."""
    west, south, east, north = bounds
    require(step > 0 and east > west and north > south, "Invalid terrain bounds")
    cols = (east - west + step - 1) // step + 1
    rows = (north - south + step - 1) // step + 1
    require(rows * cols <= MAX_BH01_VERTICES, f"Terrain grid exceeds {MAX_BH01_VERTICES:,} vertices")
    return rows, cols


# ---------------------------------------------------------------------------
# Terrain mosaic alignment, BH01 codec, NW-SE sampling and BR01 fine grading
# ---------------------------------------------------------------------------


def align_and_mosaic(
    primary: np.ndarray,
    secondary_padded: np.ndarray,
    nodata: float,
    offset_xy: tuple[float, float],
) -> tuple[np.ndarray, dict]:
    """Align a secondary CEM 3.0 state sheet onto the primary sheet's native pixel centers.

    secondary_padded must have shape (rows + 2, cols + 2) surrounding primary's
    shape (rows, cols). offset_xy = (dx, dy) in native cells (each in [-0.5, 0.5])
    specifies the sub-pixel shift from the secondary grid to the primary centers.
    NoData samples are ignored and remaining bilinear weights are renormalized.
    """
    rows, cols = primary.shape
    require(secondary_padded.shape == (rows + 2, cols + 2), "secondary_padded must pad primary by 1 cell on each side")
    dx, dy = float(offset_xy[0]), float(offset_xy[1])
    require(abs(dx) <= 0.5 and abs(dy) <= 0.5, "Sub-pixel alignment offset must stay within [-0.5, 0.5] cells")

    out = primary.astype(np.float32, copy=True)
    primary_missing = (out == nodata) | ~np.isfinite(out)

    shifted = np.zeros((rows, cols), dtype=np.float32)
    weights = np.zeros((rows, cols), dtype=np.float32)
    ix = int(np.sign(dx))
    iy = int(np.sign(dy))
    for j_off, fy in ((1, 1.0 - abs(dy)), (1 + iy, abs(dy))):
        if fy == 0.0:
            continue
        for i_off, fx in ((1, 1.0 - abs(dx)), (1 + ix, abs(dx))):
            if fx == 0.0:
                continue
            sample = secondary_padded[j_off : j_off + rows, i_off : i_off + cols].astype(np.float32)
            valid = (sample != nodata) & np.isfinite(sample)
            w = np.where(valid, fx * fy, 0.0).astype(np.float32)
            shifted += np.where(valid, sample * w, 0.0)
            weights += w

    covered = weights > 0
    np.divide(shifted, weights, out=shifted, where=covered)

    fill = primary_missing & covered
    overlap = (~primary_missing) & covered
    uncovered = primary_missing & ~covered
    out[fill] = shifted[fill]
    delta_max = float(np.max(np.abs(out[overlap] - shifted[overlap]))) if np.any(overlap) else 0.0

    stats = dict(
        rows=int(rows),
        cols=int(cols),
        alignment_offset_native_cells=[round(dx, 8), round(dy, 8)],
        native_covered_secondary=int(fill.sum()),
        native_shared=int(overlap.sum()),
        native_uncovered=int(uncovered.sum()),
        covered_delta_max_m=round(delta_max, 4),
    )
    return out, stats


def sample_nw_se_plane(grid: np.ndarray, u: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Interpolate a terrain grid along the NW-to-SE diagonal used by the SDK."""
    h, w = grid.shape
    u_arr = np.clip(np.asarray(u, dtype=float), 0.0, w - 1.0)
    v_arr = np.clip(np.asarray(v, dtype=float), 0.0, h - 1.0)
    i = np.minimum(np.floor(u_arr).astype(int), w - 2)
    j = np.minimum(np.floor(v_arr).astype(int), h - 2)
    a = u_arr - i
    b = v_arr - j
    return np.where(
        a + b <= 1.0,
        (1.0 - a - b) * grid[j, i] + a * grid[j, i + 1] + b * grid[j + 1, i],
        (a + b - 1.0) * grid[j + 1, i + 1] + (1.0 - a) * grid[j + 1, i] + (1.0 - b) * grid[j, i + 1],
    )


def encode_bh01(
    heights_m: np.ndarray,
    step: int = TERRAIN_STEP,
    sw: tuple[int, int] = BOUNDS[:2],
    br01_payload: bytes = b"",
) -> tuple[bytes, np.ndarray]:
    """Encode a SW-to-NE elevation grid (metres) to Tiltshift gzipped BH01 (+ optional BR01)."""
    arr = np.asarray(heights_m, dtype=float)
    require(arr.ndim == 2 and min(arr.shape) >= 2, "Terrain grid must be 2D with at least 2x2 knots")
    rows, cols = arr.shape
    require(step >= 8 and rows * cols <= MAX_BH01_VERTICES, "Terrain grid violates BH01 size bounds")
    require(np.isfinite(arr).all() and float(np.max(np.abs(arr))) < 8191.0, "Terrain elevations out of BH01 range")

    quantized = np.rint(arr * 4.0).astype("<i2")
    buf = bytearray(struct.pack("<4sHHHii", b"BH01", step, cols, rows, int(sw[0]), int(sw[1])))
    diffs = np.diff(quantized.astype(np.int32), axis=1, prepend=0).ravel()
    require(int(np.max(np.abs(diffs))) < 32767, "Horizontal delta out of int16 range")
    for delta in diffs.tolist():
        if -127 <= delta <= 127:
            buf.append(delta & 255)
        else:
            buf.extend(struct.pack("<bh", -128, delta))
    if br01_payload:
        buf.extend(br01_payload)
    return gzip.compress(bytes(buf), compresslevel=9, mtime=0), quantized


def decode_bh01(blob: bytes) -> tuple[int, int, int, np.ndarray, int, dict[tuple[int, int], np.ndarray]]:
    """Decode a gzipped BH01 (+ optional BR01) terrain payload without external dependencies."""
    data = gzip.decompress(blob)
    magic, step, w, h, x, y = struct.unpack_from("<4sHHHii", data)
    require(magic == b"BH01" and step >= 8 and min(w, h) >= 2 and w * h <= MAX_BH01_VERTICES, "Invalid BH01 header")
    grid = np.zeros((h, w), dtype=float)
    pos = 18
    for row in range(h):
        z = 0
        for col in range(w):
            d = data[pos]
            pos += 1
            if d == 128:
                (d,) = struct.unpack_from("<h", data, pos)
                pos += 2
            elif d > 128:
                d -= 256
            z += d
            grid[row, col] = 0.25 * z
    if pos == len(data):
        return step, x, y, grid, 1, {}
    magic, n, count = struct.unpack_from("<4sHH", data, pos)
    require(magic == b"BR01" and 2 <= n <= 32 and step % n == 0, "Invalid BR01 detail header")
    pos += 8
    cells: dict[tuple[int, int], np.ndarray] = {}
    size = (n + 1) ** 2
    for _ in range(count):
        i, j = struct.unpack_from("<HH", data, pos)
        pos += 4
        require(i < w - 1 and j < h - 1 and (i, j) not in cells, "Invalid or duplicate BR01 cell")
        raw = np.frombuffer(data, dtype="<i2", count=size, offset=pos).reshape(n + 1, n + 1)
        cells[(i, j)] = np.cumsum(raw, axis=1) / (4 * n)
        pos += size * 2
    require(pos == len(data), "Trailing bytes in terrain payload")
    return step, x, y, grid, n, cells


def smoothstep(t: np.ndarray) -> np.ndarray:
    """Cubic Hermite blend on [0, 1] for seam-free grading transitions."""
    u = np.clip(np.asarray(t, dtype=float), 0.0, 1.0)
    return u * u * (3.0 - 2.0 * u)


def blend_fine_patches(
    coarse_grid: np.ndarray,
    step: int,
    sw: tuple[int, int],
    patches: list[tuple[str, tuple[float, float, float, float], object]],
    subdivisions: int = SUBDIVISIONS,
) -> tuple[bytes, dict]:
    """Blend local fine terrain patches onto a coarse BH01 grid and emit BR01 bytes.

    Each entry in patches is (site_id, (x0, y0, x1, y1), fn) where
    fn(xs, ys) -> (target_z, weight, hard_lock, priority_factor).
    Shared patch boundary knots are computed exactly once so adjacent patches
    never produce a vertical seam.
    """
    require(step % subdivisions == 0 and 2 <= subdivisions <= 32, "Invalid BR01 subdivision factor")
    fine_step = step // subdivisions
    rows, cols = coarse_grid.shape
    selected: set[tuple[int, int]] = set()
    for _, (x0, y0, x1, y1), _ in patches:
        i0 = math.floor((x0 - sw[0]) / step)
        j0 = math.floor((y0 - sw[1]) / step)
        i1 = math.floor((x1 - sw[0]) / step)
        j1 = math.floor((y1 - sw[1]) / step)
        require(0 <= i0 and 0 <= j0 and i1 < cols - 1 and j1 < rows - 1, "Fine terrain patch extends outside coarse grid")
        for jj in range(j0, j1 + 1):
            for ii in range(i0, i1 + 1):
                selected.add((ii, jj))

    if not selected:
        return b"", dict(patches=0, knots=0, seam_max_m=0.0, largest_adjustment_m=0.0, overlaps=[])

    cells = sorted(selected, key=lambda cell: (cell[1], cell[0]))
    stride = (cols - 1) * subdivisions + 1
    uv = np.array(cells, dtype=np.int64) * subdivisions
    u_off, v_off = np.meshgrid(np.arange(subdivisions + 1), np.arange(subdivisions + 1))
    knot_ids = (uv[:, 1, None, None] + v_off) * stride + (uv[:, 0, None, None] + u_off)
    unique_ids, inverse = np.unique(knot_ids.ravel(), return_inverse=True)

    xs = (unique_ids % stride) * fine_step + sw[0]
    ys = (unique_ids // stride) * fine_step + sw[1]
    anchor = sample_nw_se_plane(coarse_grid, (xs - sw[0]) / step, (ys - sw[1]) / step)

    delta_num = np.zeros_like(anchor)
    weights = np.zeros_like(anchor)
    opaque = np.zeros_like(anchor)
    fixed = np.zeros(len(xs), dtype=bool)
    locked_target = np.zeros_like(anchor)
    overlaps = []

    for site_id, (x0, y0, x1, y1), fn in patches:
        subset = np.flatnonzero((xs >= x0) & (xs <= x1) & (ys >= y0) & (ys <= y1))
        if not len(subset):
            continue
        z, w, hard, factor = fn(xs[subset], ys[subset])
        diff = np.abs(z - locked_target[subset])
        collision = hard & fixed[subset] & (diff > 0.035)
        if np.any(collision):
            overlaps.append(
                dict(
                    id=site_id,
                    vertices=int(collision.sum()),
                    vertical_m=round(float(diff[collision].max()), 2),
                )
            )
        new_lock = hard & ~fixed[subset]
        fixed[subset[new_lock]] = True
        locked_target[subset[new_lock]] = z[new_lock]
        power = (w ** 2) * factor
        delta_num[subset] += power * (z - anchor[subset])
        weights[subset] += power
        opaque[subset] = np.maximum(opaque[subset], w)

    delta = opaque * delta_num / np.maximum(weights, 1e-9)
    delta[fixed] = locked_target[fixed] - anchor[fixed]
    quantized = np.rint(delta * (4 * subdivisions)).astype(np.int32)[inverse].reshape(knot_ids.shape)

    active = {cell: block for cell, block in zip(cells, quantized) if np.any(block)}
    seam_max_q = 0
    for (i, j), block in active.items():
        for neighbor, edge, other_edge in (
            ((i - 1, j), block[:, 0], (slice(None), -1)),
            ((i + 1, j), block[:, -1], (slice(None), 0)),
            ((i, j - 1), block[0, :], (-1, slice(None))),
            ((i, j + 1), block[-1, :], (0, slice(None))),
        ):
            expected = active[neighbor][other_edge] if neighbor in active else 0
            seam_max_q = max(seam_max_q, int(np.max(np.abs(edge - expected))))

    raw = bytearray(struct.pack("<4sHH", b"BR01", subdivisions, len(active)))
    for (i, j), block in active.items():
        diff = np.diff(block, axis=1, prepend=0)
        require(int(np.max(np.abs(diff))) < 32767, f"BR01 delta overflow at cell ({i}, {j})")
        raw.extend(struct.pack("<HH", i, j))
        raw.extend(diff.astype("<i2").tobytes())

    stats = dict(
        patches=len(active),
        knots=len(active) * (subdivisions + 1) ** 2,
        seam_max_m=round(seam_max_q / (4.0 * subdivisions), 4),
        largest_adjustment_m=round(float(np.max(np.abs(delta))) if len(delta) else 0.0, 2),
        overlaps=overlaps,
    )
    return bytes(raw), stats


# ---------------------------------------------------------------------------
# Building height selection (Open Buildings v3 + Temporal 2023 + INEGI 1.5 m)
# ---------------------------------------------------------------------------


def classify_building_height(
    temporal_m: float | None,
    presence: float | None,
    inegi_m: float | None,
    confidence: float,
    area_m2: float,
    min_presence: float = 0.42,
) -> tuple[str | None, float]:
    """Select a background roof height from June 2023 Temporal and INEGI 1.5 m epochs.

    Returns (source_label, height_m) where source_label is one of
    'two_epochs', 'temporal', 'inegi', 'assumed', or None when rejected.
    """
    t = -1.0 if temporal_m is None else float(temporal_m)
    p = 2.55 if presence is None else float(presence)
    s = -1.0 if inegi_m is None else float(inegi_m)

    ok_t = t >= 2.3 and min_presence <= p <= 1.0
    ok_s = 2.25 <= s < 240.0
    recent = ok_t and (p >= 0.61 or ok_s or confidence >= 0.818)
    prior = ok_s and (p > 1.0 or p >= 0.28 or confidence >= 0.85)
    agree = recent and prior and abs(s - t) < max(2.7, max(s, t) * 0.32)

    if agree:
        label, height = "two_epochs", 0.6 * t + 0.4 * s
    elif recent:
        label, height = "temporal", t
    elif prior:
        label, height = "inegi", s
    elif confidence >= 0.818 and p > 1.0 and s < 0:
        label, height = "assumed", 4.2 if area_m2 < 130.0 else 6.5
    else:
        return None, 0.0

    # Guard against single-pixel height bleeding onto vast industrial aprons or tiny sheds.
    if area_m2 > 6500.0 and height > 27.0 and not agree:
        return None, 0.0
    if area_m2 < 50.0 and height >= 22.0:
        return None, 0.0
    if label == "inegi" and 0.0 <= t < 2.0 and p < 0.25:
        return None, 0.0
    if confidence < 0.818 and label != "two_epochs" and p < 0.50 and p <= 1.0 and s < 2.9:
        return None, 0.0
    if label == "temporal" and t > 80.0 and p < 0.60:
        return None, 0.0
    if height < 2.2 or height > 300.0:
        return None, 0.0
    return label, round(height, 1)


def cross_validate_heights(
    inegi_m: np.ndarray,
    temporal_m: np.ndarray,
    presence: np.ndarray,
    min_presence: float = LATIN_AMERICA_PRESENCE,
    min_height: float = 2.5,
    tall_threshold: float = 10.0,
) -> dict:
    """Compare Open Buildings Temporal 2023 heights against independent INEGI (MDS - MDT)."""
    s = np.asarray(inegi_m, dtype=float)
    t = np.asarray(temporal_m, dtype=float)
    p = np.asarray(presence, dtype=float)
    valid = (
        np.isfinite(s)
        & np.isfinite(t)
        & np.isfinite(p)
        & (p >= min_presence)
        & (p <= 1.0)
        & (s >= min_height)
        & (s <= 300.0)
        & (t >= min_height)
        & (t <= 100.0)
    )
    if not np.any(valid):
        return dict(
            matched=0,
            median_abs_diff_m=None,
            p90_abs_diff_m=None,
            within_3m_pct=0.0,
            within_5m_pct=0.0,
            tall_matched=0,
            tall_median_abs_diff_m=None,
        )
    diff = np.abs(s[valid] - t[valid])
    tall = (s[valid] >= tall_threshold) | (t[valid] >= tall_threshold)
    return dict(
        matched=int(valid.sum()),
        median_abs_diff_m=round(float(np.median(diff)), 2),
        p90_abs_diff_m=round(float(np.percentile(diff, 90)), 2),
        within_3m_pct=round(float(100.0 * np.mean(diff <= 3.0)), 2),
        within_5m_pct=round(float(100.0 * np.mean(diff <= 5.0)), 2),
        tall_matched=int(tall.sum()),
        tall_median_abs_diff_m=round(float(np.median(diff[tall])), 2) if np.any(tall) else None,
    )


# ---------------------------------------------------------------------------
# Replacement mask evaluation and LOD-safe neighboring footprint trimming
# ---------------------------------------------------------------------------


def evaluate_replacements(
    masks: dict[str, sh.Geometry],
    footprints: list[tuple[int, str, float, sh.Geometry]],
) -> dict:
    """Evaluate which contextual footprints are suppressed by authored landmark masks.

    A footprint is suppressed when its centroid lies inside a mask, overlap covers
    >= 25% of the footprint, >= 33% of the mask, or (> 39 m^2 and > 11% of the
    footprint). Smaller retained overlaps (> 5 m^2) are flagged for review.
    """
    suppressed: set[int] = set()
    records = []
    for landmark_id, mask in sorted(masks.items()):
        require(mask.is_valid and mask.area > 2.0, f"Invalid replacement mask for {landmark_id}")
        overlaps = []
        for oid, code, height_m, geom in footprints:
            if not geom.intersects(mask):
                continue
            area = geom.intersection(mask).area
            if area < 0.25:
                continue
            centroid_in = bool(mask.covers(geom.centroid))
            building_share = area / geom.area
            mask_share = area / mask.area
            remove = bool(
                centroid_in
                or building_share >= 0.25
                or mask_share >= 0.33
                or (area > 39.0 and building_share > 0.11)
            )
            if remove:
                suppressed.add(oid)
            overlaps.append(
                dict(
                    id=oid,
                    code=code,
                    remove=remove,
                    centroid_in=centroid_in,
                    overlap_m2=round(area, 2),
                    building_share=round(building_share, 4),
                    mask_share=round(mask_share, 4),
                    roof_m=round(height_m, 1),
                )
            )
        retained_edges = [o["code"] for o in overlaps if not o["remove"] and o["overlap_m2"] > 5.0]
        records.append(
            dict(
                id=landmark_id,
                area_m2=round(mask.area, 1),
                removed=sum(1 for o in overlaps if o["remove"]),
                retainedEdges=retained_edges,
                overlap=overlaps,
            )
        )
    return dict(
        suppressed=sorted(suppressed),
        inspect=sum(1 for r in records if r["retainedEdges"]),
        records=records,
    )


def _polygon_parts(geom: sh.Geometry) -> list[sh.Polygon]:
    if geom.is_empty:
        return []
    if geom.geom_type == "Polygon":
        return [geom]
    if hasattr(geom, "geoms"):
        out: list[sh.Polygon] = []
        for part in geom.geoms:
            out.extend(_polygon_parts(part))
        return out
    return []


def trim_retained_footprint(
    footprint: sh.Polygon,
    mask_union: sh.Geometry,
    clearances: tuple[float, ...] = (0.75, 1.05, 1.4, 1.9, 2.6, 3.8),
    min_area: float = 18.0,
    min_core_buffer: float = 1.1,
    simplify_tolerances: tuple[float, ...] = (3.5, 1.70, 0.62, 0.14),
) -> tuple[list[sh.Polygon], float]:
    """Trim a retained neighbor footprint so no LOD simplification re-enters the mask."""
    last_gap = clearances[-1]
    for gap in clearances:
        cut = footprint.difference(mask_union.buffer(gap, quad_segs=2, join_style="round"))
        pieces = [
            p.simplify(0.065)
            for p in _polygon_parts(cut)
            if p.area >= min_area and not p.buffer(-min_core_buffer).is_empty
        ]
        if all(
            all(mask_union.distance(p.simplify(tol)) > 0.19 for tol in simplify_tolerances)
            for p in pieces
        ):
            return pieces, gap
        last_gap = gap
    return [], last_gap


# ---------------------------------------------------------------------------
# Source register sealing, input verification, and landmark integration hooks
# ---------------------------------------------------------------------------


def build_source_record(checked: str | None = None, keys: list[str] | tuple[str, ...] | None = None) -> dict:
    """Create the pinned surveys/monterrey/source.json register document."""
    selected = list(SOURCES) if keys is None else list(keys)
    datasets = {key: SOURCES[key].register_entry() for key in selected}
    return dict(
        version=1,
        city="monterrey",
        checked=checked or date.today().isoformat(),
        scope=(
            "Geographic inputs for the Monterrey metropolitan city pack: INEGI CEM 3.0 15 m terrain, "
            "INEGI 1.5 m MDS/MDT and 5 m LiDAR elevation sheets, INEGI Marco Geoestadístico 2025, "
            "DENUE November 2026, Red Nacional de Caminos 2025, INEGI 1:50,000 topographic vectors, "
            "Google Research Open Buildings v3 (S2 tile 867) and 2.5D Temporal v1 (June 2023, CC BY 4.0), "
            "and ESA WorldCover 10 m 2021 v200 (N24W102, CC BY 4.0). Original recipes and code are MIT; "
            "third-party credits and terms remain separate. Neither INEGI nor Google certifies or endorses this work."
        ),
        datasets=datasets,
    )


def verify_inputs(city: City, raw_dir: Path = RAW, keys: list[str] | tuple[str, ...] | None = None) -> int:
    """Verify every registered archive on disk against surveys/monterrey/source.json."""
    datasets = register(city.path)
    selected = list(datasets) if keys is None else list(keys)
    checked_files = 0
    for key in selected:
        layer = datasets[key]
        for filename, expected in layer["sha256"].items():
            path = raw_dir / filename
            require(
                path.is_file() and digest(path) == expected,
                f"Input snapshot missing or changed: {filename}. Review before rebuilding.",
            )
            checked_files += 1
    return checked_files


def landmark_integration_plan(city: City) -> list[dict]:
    """Audit surveys/monterrey/landmarks/* for coordinate frame fit and grading mode."""
    from landmarks import recipe, recipes
    from provenance import provenance
    import runpy

    datasets = register(city.path)
    plan = []
    for path in recipes(city):
        folder = path.parent
        provenance(folder, datasets)
        if path.suffix == ".py":
            meta = runpy.run_path(str(path))["PLACE"]
        else:
            meta = json.loads(path.read_text())["place"]
        lon, lat = meta["at"]
        x, y = city.xy(lon, lat)
        require(city.contains(x, y), f"{folder.name}: location outside {city.id} bounds")
        plan.append(
            dict(
                id=folder.name,
                name=meta["name"],
                at=[lon, lat],
                xy=[round(x, 3), round(y, 3)],
                district=list(district_index(x, y)),
                grading=grading_mode(folder.name),
                recipe=recipe(folder).name,
            )
        )
    return plan


def seal(city: City, checked: str | None = None) -> Path:
    """Write surveys/monterrey/source.json from the reviewed Monterrey source register."""
    record = build_source_record(checked=checked)
    target = city.path / "source.json"
    target.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf8")
    return target


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=["verify", "register", "plan"])
    args = parser.parse_args()
    from monterrey_inputs import CITY as mty
    if args.stage == "verify":
        print(f"Verified {verify_inputs(mty)} Monterrey archives")
    elif args.stage == "register":
        print(f"Wrote {seal(mty)}")
    else:
        rows = landmark_integration_plan(mty)
        print(json.dumps(rows, indent=2, ensure_ascii=False))
