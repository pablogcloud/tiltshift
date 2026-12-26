# Monterrey standalone lot measurements

The [lot survey register](../../compiler/lot_surveys.json) pins specific Nuevo León downloads for projects with IDs beginning with `monterrey-`. It grants no general permission for other layers or for a new city pack. The original archives and metadata stay outside the repository.

## Terms and attribution

On 26 December 2026 we checked the [INEGI terms](https://www.inegi.org.mx/inegi/terminos.html) and [free use notice](https://www.inegi.org.mx/contenidos/inegi/doc/terminos_info.pdf). They permit extraction, adaptation, publication, redistribution and commercial use. Keep the supplied metadata with copies of the data. Credit INEGI, identify the product and edition, and tell users about the transformations. These approximate measurements and illustrations are the contributors’ work. They do not imply INEGI authorship, support or endorsement. Keep the credit in each affected register, model and map. The data retains its own terms.

## Select a site

- [Marco Geoestadístico, Encuesta Intercensal 2025](https://www.inegi.org.mx/app/biblioteca/ficha.html?upc=794551196649), Nuevo León. Look up the statistical block in `19m` by CVEGEO and check named services in `19sip`. A block can contain many buildings. Its edges do not establish property boundaries.
- [DENUE](https://www.inegi.org.mx/app/mapa/denue/), Nuevo León, November 2026. Use only the establishment ID, address, block and site point for identification. Points can be entrances or shared with unrelated tenants. The download URL rolls forward. Check the hash before use and review the new edition separately if it differs.
- [INEGI elevation products](https://www.inegi.org.mx/programas/mde/). Use matching 1.5 m surface (MDS) and bare-earth (MDT) GeoTIFFs for each sheet. G14C15D4 and G14C16D3 (2021 edition) and G14C16E3 and G14C16E4 (2020) use stereo images from 18 November 2016. The G14C25 sheets (2021) and G14C26A sheets (2026) use images from 2 February 2017. The later reconstruction dates of 2019 and 2023 do not date the roofs. See section 2 of the metadata in each ZIP. Section 8 lists public access with no added use restriction.

For a second, older comparison the register also pins matching 5 m ASCII surface and terrain grids for G14C15D4, G14C16D3, G14C16E3, G14C25C3, G14C25C4, G14C26A1, G14C26A3 and G14C26A4. Their auxiliary records report a 2007 LiDAR source, processed in 2008. Use UTM 14N on ITRF92 and compare the two grids at the same easting and northing. Pair by coordinate, never by row number. Several sheets differ in extent at the edges. They establish coarse historical context only. Do not treat a single return as a chimney or as proof of current construction.

For each input download the exact register URL. Verify the ZIP SHA-256 before extracting, including when the publisher reuses a URL. To inspect a site, project its position to the raster's ITRF2008 UTM zone 14N grid. Treat ITRF2008 geographic coordinates as WGS84 at this illustrative precision. Reproject the block layer from its own Lambert grid. Compare surface minus terrain in metres in a window around the block, accounting for grid convergence. Use connected roof areas at several relative heights, fit rectangles or curved outlines and check the result against block edges, known dimensions and other independent evidence. Cite the sheet, selection and any competing interpretations. Roof edges, trees, shadows and interpolation complicate this work. Neither a terrain raster nor the difference surface is an overhead photograph.

Do not use a coarse or obsolete return to invent a new building. An unverified site, a steep parcel or a complex that cannot fit a flat lot needs separate work.

## Checking sites built after the survey

Use the optional [Google Research Open Buildings 2.5D Temporal v1](https://sites.research.google/gr/open-buildings/temporal/) input under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The register covers only the 30 June 2023 release tile named below. Its date identifies the annual estimate. It does not certify occupancy or completion. The numerical model was trained on satellite observations. This entry covers derived estimates only. No underlying images, basemaps or street information are included.

1. Download the [GeoTIFF](https://storage.googleapis.com/open-buildings-temporal-data/v1/geotiffs/8662c_2023_06_30/tile_in1W4gABjiE.tif) and compare the entire file to the registered SHA-256. The file is about 1.4 GB. Its [tile index](https://storage.googleapis.com/open-buildings-temporal-data/v1/manifests/87_EPSG_32614_2023_06_30.json) identifies the grid and bands. Keep the original data outside Git.
2. Check the survey bounds in WGS84 / UTM zone 14N. Cite the tile, window or search radius, selection and transformation. Band 2 gives estimated relative height. Use it together with building presence in band 3. The sample spacing is 0.5 m but the effective spatial resolution is about 4 m. Presence scores are uncalibrated.
3. Check each component against separate records. Reject unstable, displaced or ambiguous detections. Tall buildings can be severely underestimated and neighboring footprints can merge. Do not use these estimates for absolute tower heights, parcel limits or exact corners. Record uncertainty and what changed in the adaptation. See the [technical report](https://arxiv.org/abs/2310.11622).
4. Preserve the register credit, license and source link with the lot and every copy. There is no warranty or endorsement. This review does not cover other years or other tiles.

### Cadereyta Jiménez

For the station locality of Cadereyta Jiménez use G14C27D1 (2007) and the Cadereyta GeoTIFF. Use zone 14N and inspect the paired 5 m ASCII fields as above. The name of a locality does not identify a particular railway building. Check its roof, railway alignment and neighboring streets.

The additional Open Buildings 2.5D Temporal v1 records use the same June 2023 release and license. Each has a separate complete-file hash. Use only the named tile and bands for each estimate. The San Juan file belongs to tile 86634. The other registered files belong to tile 8662c. Do not substitute the resolution of the stored pixels for the effective spatial resolution.

### Historic railway names

Use the two 2021 INEGI 1:50,000 topographic vector collections for historical identity checks. Download and verify the ZIP in the register. Project the features from ITRF2008, UTM 14N. Retain the published object identifier as well as the layer and record selection.

- [G14C27 San Juan](https://www.inegi.org.mx/app/biblioteca/ficha.html?upc=889463855620) identifies the former Cadereyta station as object 7581644 in the station point layer. San Juan has a separate record.
- [G14C15 Hidalgo](https://www.inegi.org.mx/app/biblioteca/ficha.html?upc=889463855606) identifies the Hidalgo railway yard as object 14129113 in the station area layer. Confirm the roof within that property independently before placing a building. Compare the G14C15B2 surface and terrain grids (LiDAR source year 2007) with the separate Hidalgo 2023 numerical GeoTIFF.

These records describe a locality, facility or station property. They cannot supply corners or orientation on their own.

### Apodaca

The northeast 2023 elevation estimate is a separate GeoTIFF from the same release. Use its exact register URL and whole-file digest for the Miguel Alemán and Concordia area only where coverage is confirmed. Check against G14C16E3, observed in 2016. A later roof can establish a change in that interval. Do not infer the final number of floors or a completion date from one numerical roof.

### Santa Catarina

The west 2023 elevation estimate adds a neighbouring tile of the same numerical release. The study area includes the Alfonso Reyes corridor near the west edge of sheet G14C25C3. The 2017 surface alone cannot locate newer construction. Use the register URL and full GeoTIFF digest. Do not infer floor count, completion date or identity from a numerical height.

### García

The García entry is the 2023 numerical height and presence tile west of the Monterrey core. Verify the full GeoTIFF against the register and use bands two and three. Compare with the G14C15D4 terrain and surface products and the INEGI block and street data. Treat an interior courtyard suggested by these grids as an approximation. Identify the former town hall by its historical street frontage independently.

### Northern municipalities

For the Aeropuerto Internacional del Norte use the 1.5 m G14C16D2 pair (18 November 2016, edition 2021). The municipal and block boundaries are better identifiers than a postal locality. Do not assume either an airport point or the center of its boundary places a specific terminal.

### San Juan railway station, Cadereyta Jiménez

Use the source year recorded in each G14C27E3 ASCII archive (2008). The surface and terrain are on a 5 m grid. The improved ground test for this station uses the separate 86634 numerical tile at the east of the metropolitan area. Use the original June 2023 GeoTIFF, bands two and three, after verifying the file hash. Check the long railway building against the earlier pair and identify the complex with the topographic station polygon in G14C27. Keep canopy estimates distinct from the main enclosed volume.

### Abasolo

Use the 2007 LiDAR observations in the two G14C15C1 archives for surface and ground at 5 m. For a separate comparison use bands two and three from the June 2023 tile in the 8662c group that covers Abasolo. Check presence and building height together. Grid cells are too coarse to resolve the tips of narrow spires or reliably separate shallow roofs and porches. Locate each building independently of its directory point.
