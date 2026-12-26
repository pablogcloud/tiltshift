# Monterrey metropolitan city pack — proposal and data specification

This document specifies the geographic inputs, coordinate frame, terrain pipeline,
building height cross-validation, and landmark integration design for a full
Monterrey metropolitan city pack (`cities/monterrey/`), alongside a companion
building-only configuration ([compiler/city_surveys/monterrey.json](../../compiler/city_surveys/monterrey.json))
compatible with Tiltshift's `city_surveys` international façade workflow.

Compiling or registering these helpers does not publish tiles or alter the live
catalog. Raw archives, generated tiles, and cached rasters remain outside Git.

## Two upstream paths and why Monterrey needs both

Tiltshift supports two distinct regional integration models:

1. **International `city_surveys` façade packs** (PR #271 Singapore, PR #278 Mérida):
   A building-only adapter (`compiler/city_survey.py`, `compiler/city_surveys/open_buildings.py`)
   that layers filtered Open Buildings v3 + Open Buildings 2.5D Temporal 2023 façades
   and existing standalone lots onto the hosted world map (`surveyContext: true`).
   It carries no custom terrain grid or street/bridge geometry.
2. **Full city packs** (`cities/austin/`, `cities/washington-dc/`, `cities/new-york/`):
   A complete regional pack with `BH01` + optional `BR01` terrain, streets, parks,
   waterways, per-building provenance tarballs (`sources/<city>/index.json`), and
   first-party landmarks under `cities/<city>/landmarks/<id>/`.

The `city_surveys` façade path can bring Monterrey's ~1.29 million background roofs
and 104 standalone metropolitan lots (PR #428 / companion lot PR) to the hosted
world map quickly once PR #271/#278 land. However, **11 already-modeled landmarks**
span two riverbanks, sit on steep slopes (4–14 m grade change across one block), or
contain sunken athletic bowls and multi-level plazas. They cannot be contributed as
flat standalone lots or building-only façades and require a full `cities/monterrey/`
terrain-backed pack.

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
and SHA-256 directly on `sources[1]`. When plugging Monterrey into `open_buildings.py`,
the reader should prefer `cfg["sources"][1].get("manifest")` before falling back to
`token[:2]`. Once `open_buildings.py` runs end-to-end against `867_buildings.csv.gz`,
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
| Fine grading (`BR01`) | `2 m` patches (`16×` subdivision of `32 m` cells): `5,688` patches (`1,643,832` knots), `0 m` maximum mismatch at shared patch edges, `16.86 m` largest local adjustment |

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

### Fine terrain patches (`BR01`)

The 11 terrain-dependent landmarks rely on `2 m` `BR01` elevation offsets sampled
from paired 1.5 m INEGI MDT sheets (and 5 m LiDAR MDT in Santiago where 1.5 m
coverage does not exist). `compiler/monterrey.py:blend_fine_patches` evaluates every
shared patch-edge knot once so adjacent patches coincide with `0 m` seam mismatch,
and records any overlapping hard-lock transitions (in the regional study: `0.25 m`
at `perpetuo-socorro` and `0.71 m` along the riverbank edge of `puente-de-la-unidad`).

## Pinned geographic inputs, licensing, and `NOTICE.md` credits

All 48 inputs for the full Monterrey pack are pinned with exact URLs, grant terms,
credits, and SHA-256 archive hashes in [compiler/monterrey_sources.py](../../compiler/monterrey_sources.py)
and enforced fail-closed by [compiler/provenance.py](../../compiler/provenance.py)
exclusively for `city == "monterrey"`:

| Dataset family | Keys | Terms | Archive SHA-256 pinning |
| --- | --- | --- | --- |
| INEGI CEM 3.0 15 m terrain (NL & Coahuila) | `inegi-cem3-19`, `inegi-cem3-05` | `INEGI-Libre-Uso` | Whole-ZIP SHA-256 (`cem3.zip`, `cem3-05.zip`) |
| INEGI Marco Geoestadístico 2025 (NL) | `inegi-mg-19-2025` | `INEGI-Libre-Uso` | Whole-ZIP SHA-256 (`19_nuevoleon.zip`) |
| INEGI DENUE Nov 2026 (NL) | `inegi-denue-19-2026-11` | `INEGI-Libre-Uso` | Whole-ZIP SHA-256 (`denue_19_csv.zip`) |
| INEGI Red Nacional de Caminos 2025 | `inegi-rnc-2025` | `INEGI-Libre-Uso` | Whole-ZIP SHA-256 (`794551163030_gpk.zip`) |
| INEGI 1:50,000 Topographic vectors (7 sheets) | `inegi-topo-g14c{15,16,17,25,26,27,36}-*` | `INEGI-Libre-Uso` | Whole-ZIP SHA-256 per sheet |
| INEGI 1.5 m MDS & MDT pairs (12 sheets) | `inegi-{mds,mdt}-g14c{15d4,16d3,16e3,16e4,25b4,25c2,25c3,25c4,26a1,26a3,26a4,26c3}` | `INEGI-Libre-Uso` | Whole-ZIP SHA-256 (24 archives) |
| INEGI 5 m LiDAR MDS & MDT pairs (3 sheets) | `inegi-lidar-{mds,mdt}-g14c{25c4,26a3,36b4}` | `INEGI-Libre-Uso` | Whole-ZIP SHA-256 (6 archives) |
| Google Research Open Buildings v3 (S2 `867`) | `open-buildings-867` | `CC-BY-4.0` | Whole-archive SHA-256 (`867_buildings.csv.gz`) |
| Google Research Open Buildings Temporal 2023 | `open-buildings-temporal-87-2023-manifest` + 3 full GeoTIFFs (`8662c` central/west/santiago) | `CC-BY-4.0` | Whole-file SHA-256 (manifest + 3 tiles) |
| ESA WorldCover 10 m 2021 v200 (`N24W102`) | `esa-worldcover-n24w102` | `CC-BY-4.0` | Whole-TIFF SHA-256 (matches `compiler/us_cover_sources.json`) |

No Google Maps, Google Earth, Street View, or OpenStreetMap geometry enters the
compiler or landmark recipes.

### Required `NOTICE.md` attribution entries (integration PR)

Because `NOTICE.md` is owned by the `integration` area (`scripts/areas.mjs`) and
PR #428 (`ts/data/monterrey-lot-surveys`) already introduces INEGI and Google
Research Open Buildings Temporal credits for Monterrey lots, adding the full city
pack requires updating `NOTICE.md` in the companion integration/city release with:

- **INEGI (Monterrey)** · Fuente: INEGI. *Continuo de Elevaciones Mexicano 3.0*
  (Nuevo León y Coahuila, 15 m), *Marco Geoestadístico 2025* (Nuevo León),
  *DENUE* (noviembre 2026), *Red Nacional de Caminos 2025*, *Conjuntos de Datos
  Vectoriales de Información Topográfica 1:50 000* (`G14C15`–`G14C36`), *Modelos
  Digitales de Elevación de Superficie y Terreno 1.5 m* (12 hojas), y *MDE LiDAR
  5 m* (`G14C25C4`, `G14C26A3`, `G14C36B4`). Reproyección, remuestreo y adaptación
  independientes por Tiltshift bajo los [Términos de Libre Uso de INEGI](https://www.inegi.org.mx/inegi/terminos.html).
  INEGI no certifica ni avala este producto.
- **Google Research Open Buildings (Monterrey)** · [Open Buildings v3](https://sites.research.google/gr/open-buildings/)
  (S2 tile `867`) and [Open Buildings 2.5D Temporal v1](https://sites.research.google/gr/open-buildings/temporal/)
  (June 2023, `87_EPSG_32614`), filtered, cross-checked, and adapted for approximate
  3D display under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
  Contains modified Copernicus Sentinel data 2023. Provided without warranty.
- **ESA WorldCover 2021** · Already credited in `NOTICE.md` under *US land cover*
  (Zanaga et al. 2022, CC BY 4.0); Monterrey uses tile `N24W102` from the same
  source register (`compiler/us_cover_sources.json`).

## Independent INEGI height validation and replacement results

Across the 12 urban INEGI 1.5 m MDS/MDT sheets inside the 63.488 km frame, comparing
Open Buildings 2.5D Temporal v1 (June 2023) against independent INEGI (`MDS − MDT`)
roof elevations on footprints with Temporal presence ≥ 0.37 and both estimates ≥ 2.5 m:

| Metric | Monterrey study result |
| --- | --- |
| Candidate Open Buildings v3 footprints (`conf ≥ 0.765`, `12–200,000 m²`) | `1,642,726` |
| Matched footprints with both INEGI 1.5 m and Temporal 2023 (`p ≥ 0.37`, `h ≥ 2.5 m`) | `446,846` |
| Median absolute height difference `|INEGI − Temporal|` | `1.00 m` (90th percentile: `2.40 m`) |
| Agreement within `3 m` / `5 m` | `95.26%` / `99.12%` |
| Taller matches (`≥ 10 m` in either epoch) | `13,625` (median `|diff|`: `2.80 m`, `78.17%` within `5 m`) |
| Filtered contextual roofs retained (after road/water/median exclusion) | `1,294,680` (`421,553` two-epoch, `848,266` Temporal, `23,909` INEGI, `952` assumed) |
| Replacement mask suppression across 124 site masks | `271` background roofs suppressed; `18` slight-eave sites reviewed; `31` neighbor polygons trimmed/omitted cleanly at all LOD tolerances |

Note: Temporal 2023 height estimates saturate at 100 m and have ~4 m effective
resolution; paired 2016–2017 INEGI 1.5 m photogrammetry predates recent towers in
Valle Oriente, Santa María, and Valle Poniente. Combining both epochs resolves tall
post-2017 towers while anchoring older dense neighborhoods to 1.5 m photogrammetry.

## Landmark integration: 11 terrain-dependent studies and 104 standalone lots

### Eleven terrain-dependent landmarks (`cities/monterrey/landmarks/`)

All 11 recipes live inside the 63.488 km frame and require coordinated `BR01` terrain:

| Landmark ID | Municipality | Local terrain (`m` ASL) | Terrain dependency |
| --- | --- | --- | --- |
| `antiguo-santuario-de-guadalupe` | Monterrey | `554.88` | Hillside church on Loma Larga slope beside Basílica de Guadalupe |
| `basilica-de-guadalupe` | Monterrey | `550.38` | `4.2 m` slope along main axis from front forecourt to sanctuary |
| `biblioteca-fray-servando` | Monterrey | `528.13` | Multi-level Macroplaza deck (`532 m` western plaza vs `528 m` eastern street) |
| `estadio-borregos` | Monterrey | `523.00` | Sunken playing pitch `7 m` below western entry concourse |
| `palacio-del-obispado` | Monterrey | `615.50` | Cerro del Obispado ridge (`>4 m` drop under footprint, `13 m` above 32 m CEM) |
| `palacio-municipal-santiago` | Santiago | `490.50` | `5 m` hillside grade rise along Abasolo from Plaza Principal to uphill annex |
| `puente-de-la-unidad` | Monterrey / San Pedro | `590.75` | `304.4 m` cable-stayed span + slip roads crossing Río Santa Catarina & bank roads |
| `santiago-apostol` | Santiago | `491.25` | `4 m` slope from plaza stairs (`488.7 m`) to apse (`492.7 m`) |
| `teatro-de-la-ciudad` | Monterrey | `530.75` | Multi-level Macroplaza auditorium with sunken open-air theatre and lower Coss frontage |
| `top-corporativo` | Monterrey | `569.75` | `9 m` grade difference between Miguel Hidalgo and Constitución across one podium |
| `torre-amatis` | Santa Catarina | `674.50` | `14 m` mountain-foothill slope (`664 m` north to `678 m` south) with stepped retaining podium |

### Coexistence with the 104 standalone lots

The 104 standalone metropolitan lots (submitted separately under `examples/` via PR
#428's lot survey register) sit on flat or terraced pads inside the same 63.488 km
frame (except `estacion-san-juan` in Cadereyta, which lies east of the frame and
remains a standalone lot). Once a `cities/monterrey/` pack exists, standalone lots
can either be absorbed via `compiler/city_surveys/monterrey.json`'s `lots` list or
ported into `cities/monterrey/landmarks/` with `BR01` perimeter MDT pads.

## Local verification

Run offline unit checks in the model environment (no network or raw archives needed):

```sh
.venv/bin/python -m unittest tests/data/test_monterrey_pack.py tests/test_provenance.py tests/data/test_lot_surveys.py
npm run model -- sources
npm test
```

Once raw archives are staged in `.cache/raw/` and `cities/monterrey/` is present:

```sh
.venv/bin/python compiler/monterrey.py verify
.venv/bin/python compiler/monterrey.py plan
```

## Open maintainer design questions

1. **Sequencing (`city_surveys` vs full city pack):** Should Monterrey ship first as
   a building-only `city_surveys` façade pack (merging the 104 standalone lots once
   PR #271/#278 land), followed by a full terrain-enabled `cities/monterrey/` pack
   for the 11 sloped/bridge landmarks — or directly as a full city pack?
2. **`open_buildings.py` manifest URL override:** Confirm accepting an explicit
   `sources[1].manifest` URL in `compiler/city_surveys/open_buildings.py` so S2
   level-4 cell `867` resolves `87_EPSG_32614_2023_06_30.json` cleanly.
3. **Metropolitan frame & outer municipalities:** The 63.488 km square covers the
   continuous urban core plus Santiago, García, Hidalgo, Apodaca, and Cadereyta
   within BH01's 4M-knot ceiling, while leaving `estacion-san-juan` outside. Should
   an upstream pack narrow to the 12-sheet 1.5 m INEGI footprint (~30 km) or keep
   the full 63.488 km mountain-rimmed basin (Cerro de la Silla, Mitras, Chipinque,
   La Huasteca)?
4. **RNC 2025 divided carriageways & bridge integration:** `Puente de la Unidad`
   and the `Viaducto Santa Catarina` carry stacked road levels in INEGI RNC 2025
   (`NIVEL` stacking order, not surveyed deck heights). Confirm the preferred deck
   clipping / `roadCut` workflow with `compiler/pack.py` before compiling street tiles.
5. **`NOTICE.md` consolidation:** Confirm consolidating INEGI and Google Research
   Open Buildings attribution with PR #428 in a single `integration` commit rather
   than duplicating paragraphs across lot and city-pack PRs.
