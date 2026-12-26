# Phoenix, AZ building survey

The [Phoenix register](../../compiler/city_surveys/phoenix.json) uses Phoenix city in AZ (Census GEOID `0455000`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Chase Field.

## Source coverage

The USA Structures selection contains 516,678 footprints. The source supplied 426,131 usable heights. The lidar passes supplied another 55,497 estimates.

- [USGS 3DEP AZ_MaricopaPinal_1_2020](https://usgs-lidar-public.s3.amazonaws.com/AZ_MaricopaPinal_1_2020/ept.json) at octree depth 10 for missing heights in the windows listed in the register.
- [USGS 3DEP AZ_MaricopaPinal_1_2020](https://usgs-lidar-public.s3.amazonaws.com/AZ_MaricopaPinal_1_2020/ept.json) at octree depth 8 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 35,050 records (6.8%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Adjoining roofs

The source groups Chase Field with a large separate block to the south and a low roof at the west entrance. Preserve those two roofs outside the custom stadium. Leave the narrow raised connection over the road out of the solid building layer so it cannot turn into a wall across the street.

The survey uses the point returns from `USGS 3DEP AZ_MaricopaPinal_1_2020` at the same depth as the city pass. Each block digest was checked against the city receipt. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| chase-field | 5568979/south | 11,656 | 18.1 m |
| chase-field | 5568979/west | 758 | 5.3 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=phoenix`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
