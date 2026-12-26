# Houston, TX building survey

The [Houston register](../../compiler/city_surveys/houston.json) uses Houston city in TX (Census GEOID `4835000`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — NRG Stadium, Fondren Library, Lovett Hall.

## Source coverage

The USA Structures selection contains 592,357 footprints. The source supplied 295,509 usable heights. The lidar passes supplied another 257,700 estimates.

- [USGS 3DEP TX_Coastal_B1_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Coastal_B1_2018/ept.json) at octree depth 7 for missing heights in the selected area.
- [USGS 3DEP TX_Coastal_B2_Z15_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Coastal_B2_Z15_2018/ept.json) at octree depth 9 for missing heights in the windows listed in the register.
- [USGS 3DEP TX_Coastal_B1_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Coastal_B1_2018/ept.json) at octree depth 10 for missing heights in the windows listed in the register.
- [USGS 3DEP TX_Coastal_B1_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Coastal_B1_2018/ept.json) at octree depth 9 for missing heights in the windows listed in the register.
- [USGS 3DEP TX_Coastal_B1_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Coastal_B1_2018/ept.json) at octree depth 9 for missing heights in the windows listed in the register.
- [USGS 3DEP TX_Coastal_B1_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Coastal_B1_2018/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP TX_Coastal_B1_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Coastal_B1_2018/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP TX_Coastal_B1_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Coastal_B1_2018/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP TX_Coastal_B1_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Coastal_B1_2018/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP TX_Coastal_B1_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Coastal_B1_2018/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP TX_Coastal_B1_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Coastal_B1_2018/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP TX_Coastal_B1_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Coastal_B1_2018/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP TX_Coastal_B1_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Coastal_B1_2018/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP TX_Coastal_B1_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Coastal_B1_2018/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP TX_Coastal_B1_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Coastal_B1_2018/ept.json) at octree depth 9 for missing heights in the windows listed in the register.
- [USGS 3DEP TX_Coastal_B1_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Coastal_B1_2018/ept.json) at octree depth 9 for missing heights in the windows listed in the register.
- [USGS 3DEP TX_Coastal_B1_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Coastal_B1_2018/ept.json) at octree depth 9 for missing heights in the windows listed in the register.
- [USGS 3DEP TX_Coastal_B1_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Coastal_B1_2018/ept.json) at octree depth 9 for missing heights in the windows listed in the register.

Before filtering tiny polygons and replacing overlaps with custom models, 39,148 records (6.6%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Large selections

The full bounding rectangle contains 1,778,786 candidates. The reader splits a large query along its longer axis and compares the union of child IDs with an independent count. The first split shares 590 IDs along the seam. Each ID is fetched once, in sorted order, before clipping the selection to the city. An incomplete response stops the build.

## Adjoining roofs

The source outline at each end of Rice University’s academic quad covers the landmark and two rows of connected buildings. The Fondren Library and Lovett Hall models occupy only part of these outlines. The survey keeps the adjoining roofs and lower covered walks, leaves the courtyards open and sets the new walls back from each custom model.

The survey uses the point returns from `USGS 3DEP TX_Coastal_B1_2018` at the same depth as the city pass. Each block digest was checked against the city receipt. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| fondren-library | 121875757/north-end | 731 | 10.5 m |
| fondren-library | 121875757/north-link | 123 | 8.2 m |
| fondren-library | 121875757/north-return | 101 | 10.9 m |
| fondren-library | 121875757/north-wing | 1,409 | 10.9 m |
| fondren-library | 121875757/north-walk | 47 | 5.7 m |
| fondren-library | 121875757/south-wing | 1,611 | 11.6 m |
| fondren-library | 121875757/south-end | 1,392 | 15.3 m |
| fondren-library | 121875757/south-return | 602 | 15.6 m |
| fondren-library | 121875757/south-walk | 163 | 5.8 m |
| lovett-hall | 125268707/north-end | 778 | 11.4 m |
| lovett-hall | 125268707/north-walk | 89 | 6.6 m |
| lovett-hall | 125268707/north-wing | 1,762 | 12.5 m |
| lovett-hall | 125268707/north-gate | 25 | 5.9 m |
| lovett-hall | 125268707/south-end | 1,252 | 14.3 m |
| lovett-hall | 125268707/south-return | 90 | 10.6 m |
| lovett-hall | 125268707/south-walk | 65 | 5.9 m |
| lovett-hall | 125268707/south-wing | 2,087 | 12.3 m |
| lovett-hall | 125268707/south-gate | 29 | 5.7 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=houston`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
