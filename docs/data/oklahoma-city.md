# Oklahoma City, OK building survey

The [Oklahoma City register](../../compiler/city_surveys/oklahoma-city.json) uses Oklahoma City city in OK (Census GEOID `4055000`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Paycom Center.

## Source coverage

The USA Structures selection contains 290,279 footprints. The source supplied 192,258 usable heights. The lidar passes supplied another 77,553 estimates.

- [USGS 3DEP OK_Panhandle_B1B_2018](https://usgs-lidar-public.s3.amazonaws.com/OK_Panhandle_B1B_2018/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP OK_Panhandle_B1B_2018](https://usgs-lidar-public.s3.amazonaws.com/OK_Panhandle_B1B_2018/ept.json) at octree depth 7 for missing heights in the selected area.
- [USGS 3DEP OK_Statewide_2_D22](https://usgs-lidar-public.s3.amazonaws.com/OK_Statewide_2_D22/ept.json) at octree depth 10 for missing heights in the windows listed in the register.
- [USGS 3DEP OK_Pottawatomie_2011](https://usgs-lidar-public.s3.amazonaws.com/OK_Pottawatomie_2011/ept.json) at octree depth 7 for missing heights in the windows listed in the register.

Before filtering tiny polygons and replacing overlaps with custom models, 20,468 records (7.1%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Downtown roof sections

Two USA Structures outlines connect separate buildings across streets. The unedited survey would extrude the covered links down to street level and assign a single height to each group. The `roofSections` register selects the roofs to keep. The compiler intersects each WGS84 window with the remaining footprint in order. Earlier sections take priority. Unselected areas stay empty. This leaves the public input, the catalog of landmarks and the Paycom Center mask unchanged.

For `102513069`, the block between Reno and Sheridan was cleared for the new arena. [Oklahoma City describes the site and construction schedule](https://www.okc.gov/News-articles/Oklahoma-City-and-Thunder-break-ground-on-Continental-Coliseum). The selection retains the buildings north of Sheridan. It excludes the former convention center. No finished building is assumed for the construction site.

For `103226724`, the tall triangular roof at the southern end and the neighboring low roofs have separate heights. Covered links and narrow crossings are omitted where a solid extrusion would block a street.

### Height estimates

The first registered 3DEP pass (`OK_Panhandle_B1B_2018`, depth 8) covers both footprints. All block digests matched the city receipt. The estimates use non-ground returns at least 2 m inside each selected section after subtracting preceding sections. Ground at each point is the median elevation of its eight nearest classified ground samples. The median return height represents an ordinary section. On three tall towers with strong wall returns, the 95th percentile better represents the roofline. These are simplified, flat roof heights. The full-detail verifier checks each section ID and encoded height.

| Source and section | Interior returns | Percentile | Height |
| --- | ---: | ---: | ---: |
| 102513069/sheridan | 1,388 | 50 | 48.4 m |
| 102513069/sheridan-base | 375 | 50 | 5.6 m |
| 102513069/middle-rise | 514 | 95 | 79.8 m |
| 102513069/elevated-block | 158 | 50 | 5.7 m |
| 102513069/east | 2,688 | 50 | 21.4 m |
| 102513069/north-rise | 964 | 50 | 46.3 m |
| 102513069/north-base | 497 | 50 | 12.3 m |
| 103226724/devon-tower | 14,063 | 95 | 255.6 m |
| 103226724/devon-podium | 1,827 | 50 | 30.4 m |
| 103226724/devon-link | 780 | 50 | 33.6 m |
| 103226724/west-block | 3,227 | 50 | 31.9 m |
| 103226724/west-side | 234 | 50 | 12.2 m |
| 103226724/plaza | 340 | 50 | 40.3 m |
| 103226724/north-block | 1,331 | 50 | 24.3 m |
| 103226724/office | 970 | 50 | 54.8 m |
| 103226724/central-rise | 6,000 | 95 | 124.6 m |
| 103226724/central-east | 541 | 50 | 41.8 m |
| 103226724/middle-rise | 2,434 | 95 | 124.0 m |
| 103226724/middle-east | 1,711 | 50 | 52.4 m |
| 103226724/middle-base | 185 | 50 | 48.0 m |
| 103226724/middle-south | 2,860 | 50 | 25.4 m |
| 103226724/east-rise | 641 | 50 | 49.8 m |
| 103226724/east-podium | 2,864 | 50 | 13.9 m |
| 103226724/far-north | 927 | 50 | 77.6 m |
| 103226724/far-north-west | 199 | 50 | 34.7 m |
| 103226724/far-north-east | 195 | 50 | 62.0 m |
| 103226724/far-north-court | 405 | 50 | 12.5 m |
| 103226724/far-north-south | 1,676 | 50 | 55.0 m |

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=oklahoma-city`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
