# Jacksonville, FL building survey

The [Jacksonville register](../../compiler/city_surveys/jacksonville.json) uses Jacksonville city in FL (Census GEOID `1235000`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — EverBank Stadium.

## Source coverage

The USA Structures selection contains 328,490 footprints. The source supplied 154,674 usable heights. The lidar passes supplied another 158,256 estimates.

- [USGS 3DEP FL_Peninsular_FDEM_Duval_2018](https://usgs-lidar-public.s3.amazonaws.com/FL_Peninsular_FDEM_Duval_2018/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP FL_Peninsular_FDEM_Duval_2018](https://usgs-lidar-public.s3.amazonaws.com/FL_Peninsular_FDEM_Duval_2018/ept.json) at octree depth 6 for missing heights in the selected area.
- [USGS 3DEP FL_Peninsular_FDEM_Clay_2018](https://usgs-lidar-public.s3.amazonaws.com/FL_Peninsular_FDEM_Clay_2018/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP FL_Peninsular_FDEM_StJohns_2018](https://usgs-lidar-public.s3.amazonaws.com/FL_Peninsular_FDEM_StJohns_2018/ept.json) at octree depth 9 for missing heights in the windows listed in the register.
- [USGS 3DEP FL_Peninsular_FDEM_Duval_2018](https://usgs-lidar-public.s3.amazonaws.com/FL_Peninsular_FDEM_Duval_2018/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP FL_Peninsular_FDEM_Duval_2018](https://usgs-lidar-public.s3.amazonaws.com/FL_Peninsular_FDEM_Duval_2018/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP FL_Peninsular_FDEM_Duval_2018](https://usgs-lidar-public.s3.amazonaws.com/FL_Peninsular_FDEM_Duval_2018/ept.json) at octree depth 7 for missing heights in the windows listed in the register.
- [USGS 3DEP FL_Peninsular_FDEM_Duval_2018](https://usgs-lidar-public.s3.amazonaws.com/FL_Peninsular_FDEM_Duval_2018/ept.json) at octree depth 7 for missing heights in the windows listed in the register.
- [USGS 3DEP FL_Peninsular_FDEM_Duval_2018](https://usgs-lidar-public.s3.amazonaws.com/FL_Peninsular_FDEM_Duval_2018/ept.json) at octree depth 7 for missing heights in the windows listed in the register.
- [USGS 3DEP FL_Peninsular_FDEM_Duval_2018](https://usgs-lidar-public.s3.amazonaws.com/FL_Peninsular_FDEM_Duval_2018/ept.json) at octree depth 7 for missing heights in the windows listed in the register.
- [USGS 3DEP FL_Peninsular_FDEM_Duval_2018](https://usgs-lidar-public.s3.amazonaws.com/FL_Peninsular_FDEM_Duval_2018/ept.json) at octree depth 7 for missing heights in the windows listed in the register.
- [USGS 3DEP FL_Peninsular_FDEM_Duval_2018](https://usgs-lidar-public.s3.amazonaws.com/FL_Peninsular_FDEM_Duval_2018/ept.json) at octree depth 7 for missing heights in the windows listed in the register.
- [USGS 3DEP FL_Peninsular_FDEM_Duval_2018](https://usgs-lidar-public.s3.amazonaws.com/FL_Peninsular_FDEM_Duval_2018/ept.json) at octree depth 7 for missing heights in the windows listed in the register.
- [USGS 3DEP FL_Peninsular_FDEM_Duval_2018](https://usgs-lidar-public.s3.amazonaws.com/FL_Peninsular_FDEM_Duval_2018/ept.json) at octree depth 7 for missing heights in the windows listed in the register.

Before filtering tiny polygons and replacing overlaps with custom models, 15,560 records (4.7%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=jacksonville`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
