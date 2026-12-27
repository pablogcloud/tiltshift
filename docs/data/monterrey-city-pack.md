# Monterrey metropolitan terrain pack

The inland city covers the basin, its mountain rim and the central Santa Lucía corridor.
The build uses the survey compiler in [monterrey_region.py](../../compiler/monterrey_region.py)
and the [city register](../../cities/monterrey/source.json). A separate
[building-only configuration](../../compiler/city_surveys/monterrey.json)
remains available for survey development. Do not enable both layers over the same city.

## Reproduce the pack

Use the repository's full Python 3.13 survey environment and the model requirements.
Stage the 69 unchanged archives in the cache's raw directory under the filenames in
the register. They include the original 48 inputs and 21 additional pinned inputs for
the imported landmarks. Each entry gives its original URL, rights and SHA-256.
A build reads the local files and does not contact providers.

Run in an isolated checkout. The compiler regenerates the tracked source archives
and coverage count. It writes SDK artifacts to the selected output and preserves
other catalog entries. Use fresh cache and output directories for a clean build.

```sh
npm run model -- sources
python compiler/monterrey.py verify
python compiler/monterrey.py plan
python compiler/monterrey_region.py
python compiler/records.py monterrey --verify
python -m unittest discover -s tests/data -p 'test_monterrey*.py'
```

For an isolated regional release audit set TILTSHIFT_PROJECT to a directory
containing only cities/monterrey, and TILTSHIFT_OUT and TILTSHIFT_CACHE to
separate output and cache directories before running the commands. The full
repository audit requires matching compiled packs for all other cities too.

## Landmark ownership

There are 163 city recipes. Of these, 139 originated as standalone lots, 11
depend on local slopes or stepped plazas, and 13 belong to the public corridor
and park. The coordinate and source transfer for lots is in
[monterrey_lots.py](../../compiler/monterrey_lots.py). The tracked city recipes
are sufficient for a clean build. Initial migration inputs are unnecessary.

The city's absorbedLots map keeps original links addressable through the
regional explorer. It includes 130 in-frame published origins and nine new
origins. Estación San Juan in Cadereyta lies east of the frame and remains
standalone. No changes to the hosted lot manifest are needed. The regional
pack has native terrain and uses the full city rendering path.

## Source records and exclusions

The district reader projects the public INEGI street, water and public-space
layers and ESA WorldCover. Each selected Open Buildings polygon is tested at
interior sample points. The height selector distinguishes two-source agreement,
Temporal evidence, paired INEGI surface and ground returns, and fallback heights
based on area. The last category has no measured height. A Temporal observation
uses the raster cited in that individual record. The full pack uses the eight
pinned raster files. The building-only survey uses the separate manifest below.

Footprints with a center inside an authored mask or a substantial overlap are
excluded. The geometry of retained neighbors is trimmed against nearby masks.
The writer re-reads every final level-three tile, compares the building commands
with their encoded bytes, then archives one source record per surviving roof.
The index covers all 15,376 detail tiles across 961 districts. In this build
1,163,889 background roofs remain. The checked-in source archives are separate
from generated tiles and the raw snapshots. See [NOTICE.md](../../NOTICE.md)
for credits and rights. No reference photographs are included.

### Important `open_buildings.py` manifest detail for Monterrey

In PR #271/#278, `compiler/city_surveys/open_buildings.py` derives the Temporal
2023 manifest URL from `token[:2]` (`f"{token[:2]}_EPSG_{crs}_2023_06_30.json"`).
That convention holds for Mérida (`8f5` → `8f_EPSG_32616_2023_06_30.json`) and
Singapore (`31d` → `31_EPSG_32648_2023_06_30.json`), **but returns HTTP 404 for
Monterrey**:

- Open Buildings v3 S2 level-4 tile for Monterrey is **`867`** (`867_buildings.csv.gz`).
- Google Research's Temporal 2023 EPSG:32614 manifest covering `8662c`, `86634`,
  and `86884` is **`87_EPSG_32614_2023_06_30.json`** (whose `uriPrefix` is
  `gs://open-buildings-temporal-data/v1/geotiffs/86`).

`compiler/city_surveys/monterrey.json` therefore pins the verified `manifest` URL
and SHA-256 directly on `sources[1]`. The compiler uses this pinned URL and verifies the downloaded or cached
manifest against that digest. Configurations without a manifest URL use the
first two characters of the footprint token. Once `open_buildings.py` runs end-to-end against `867_buildings.csv.gz`,
the resulting extract's `output_sha256` and `windows_sha256` from `.audit.json`
populate the top-level `sha256` and `windowsSha256` fields in `monterrey.json`.

## Coordinate frame and terrain resolution

| Parameter | Value |
| --- | --- |
| Local origin (WGS84) | `-100.296°`, `25.693°` |
| Metric scale at origin | `100,376.504423 m/° lon`, `110,783.309205 m/° lat` |
| Metric bounds | `[-30720, -30720, 32768, 32768]` (63.488 km × 63.488 km) |
| Geographic extent | `-100.60205°` to `-99.96955°` lon · `25.41570°` to `25.98878°` lat |
| Level-1 districts | `31 × 31 = 961` districts at `2,048 m` (`20,245` tiles across levels 0–3) |
| Coarse terrain (`BH01`) | `1,985 × 1,985 = 3,940,225` knots at `32 m` spacing, quantized to `0.25 m` (`289.25 m` to `3,289.25 m` ASL; under BH01's `4,000,000` knot limit) |
| Fine grading (`BR01`) | `2 m` patches (`16×` subdivision of `32 m` cells): `6,524` patches (`1,885,436` knots), `0 m` maximum mismatch at shared patch edges, `21.35 m` largest pad adjustment |

### Coarse terrain mosaic (`INEGI CEM 3.0`)

The regional elevation surface combines INEGI's 15 m Continuo de Elevaciones
Mexicano 3.0 sheets for Nuevo León (`E19`) and Coahuila (`E05`, filling `364,566`
western border cells where `E19` is NoData, with `0` uncovered cells). Because the
two state rasters share a 15 m native spacing (`EPSG:8999`) with a sub-pixel origin
offset of `(+0.3222927, +0.00632688)` native cells, `compiler/monterrey.py:align_and_mosaic`
shifts `E05` onto `E19` native pixel centers by weighted bilinear interpolation
(ignoring NoData and renormalizing weights), applies a `sigma = 0.7` native-cell
Gaussian filter, resamples bilinearly SW-to-NE onto the 32 m compiler frame, and
quantizes to quarter-metre `BH01` deltas. No synthetic peaks or vertical exaggeration
are added.

### Local terrain and corridor

The two-metre BR01 grid uses perimeter heights, sloped survey patches and
shared terraces. The T.OP approach interpolates across the construction cut.
The two adjacent churches Dolores and Perpetuo Socorro use the midpoint of
their perimeter estimates on a shared pad. The anchoring and interpolation
rules live in [monterrey_relief.py](../../compiler/monterrey_relief.py).

An apron at least a terrain-cell diagonal wide keeps land triangles below the
independently level water plane. The ground datum of 519 m and the museum
terraces at 525.25 m are presentation estimates. The channel mesh sits
12 cm above the datum before quantization. The Salón de la Fama terrace is
supported by a separate curved wall at 521.75 m. The two stations follow
the elevated corridor without independent flat pads.

The rail model covers the section between the outer seats of Santa Lucía and
Colonia Obrera. Station ends, water level, mooring, staircase, crossing heights
and park paths remain survey-based approximations. They are unsuitable for
engineering or navigation. Historical-only chimney estimates are excluded.

The earlier standalone corridor experiment used a separate precompiled base.
Use the full pack entry point above for this project. The previous overlay
command rejects the existing IDs by design.
