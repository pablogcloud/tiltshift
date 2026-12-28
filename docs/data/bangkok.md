# Bangkok building survey

The [register](../../compiler/city_surveys/bangkok.json) covers a rectangular window from 100.32° to 100.73° E and 13.56° to 13.96° N. It includes adjacent suburbs and excludes outer parts of metropolitan Bangkok. It does not follow administrative boundaries. ICONSIAM keeps its published mesh and place link. The host map supplies the Chao Phraya, canals, streets, parks and other ground detail.

The two input archives yielded 2,997,529 candidate outlines after initial filtering. Of those, 563,614 lacked reliable height evidence. The western cell contributed 1,785,636 accepted records and the eastern cell 648,279. Eight reviewed tower estimates replaced eight overlapping detections, leaving 2,433,915 records before compiler deduplication and the ICONSIAM mask.

## Rebuild

Use the existing compiler environment. Allow room for 4.3 GB of source archives plus the extracts and tiles. Keep the downloads and audit receipts outside Git.

```sh
export PYTHONPATH=compiler
mkdir -p .cache
work=$(mktemp -d .cache/bangkok.XXXXXX)
city=bangkok
for id in 30f 311; do
  curl -fL --retry 3 "https://storage.googleapis.com/open-buildings-data/v3/polygons_s2_level_4_gzip/${id}_buildings.csv.gz" -o "$work/$id.gz"
done
python compiler/city_surveys/open_buildings.py --city bangkok "$work/30f.gz" "$work/base.geojsonl.gz"
python compiler/city_surveys/bangkok.py east "$work/311.gz" "$work/east.geojsonl.gz"
python compiler/city_surveys/bangkok.py combine "$work/base.geojsonl.gz" "$work/east.geojsonl.gz" "$work/survey.geojsonl.gz"
python -m unittest discover -s tests/data -p 'test_bangkok.py'
```

Continue with [compile, check and photograph](city-surveys.md#compile-check-and-photograph). Use the same revision of the lot directory. Before publishing, compare the full registry against the live one and retain all other regions and retired IDs. In the site directory preserve ICONSIAM’s original standalone menu group (`building`) and framing width (`frame: 840`) from [lotRegion](../../src/lot.ts). The model manifest gives 499, which places the river tower under the zoom buttons at 390 × 844. Test the original `bangkok-iconsiam` place link and search from another city.

## Evidence and limits

Both S2 footprint cells use the 2023 Temporal manifest for 31 in UTM zone 47N. The reader keeps detections of at least 15 m² and confidence 0.70. It samples interior pixels on a 2 m overview and takes the median of heights at least 2.5 m with presence at least 0.34. Detections below 0.85 confidence need that evidence over at least half their sampled area. These are approximate roof positions and heights. Dense blocks can merge, tall roofs can lean and recent buildings can be missing.

The [tower review](../../compiler/city_surveys/bangkok-towers.csv) records eight exceptions to the 100 m prediction ceiling. Each row gives a Wikidata item and revision for its point, reported height in metres and floor count (P625, P2048, P1101). The four corner pairs are estimated east and north offsets in metres from that point in EPSG:32647. For example, [King Power Mahanakhon](https://www.wikidata.org/wiki/Q1640197?oldid=2586347174) uses 314 m and 77 floors. Heights do not reproduce crown details. Sathorn Unique is an unfinished structure.

For review, compare a 300 m square around each point in the 2022 and 2023 Temporal grids. Look for persistent connected areas with predicted heights at least 80 m and presence at least 0.4. Fit a rectangle to the 2023 pixel centres and scale it to the area of the high pixels. Adjust Four Seasons, Mahanakhon and The River towards their reference points to account for displacement. State Tower uses a smaller core to avoid neighboring roofs. These simplified plates omit setbacks and podiums. No adjustment was made for Baiyoke II or KingBridge because the two grids did not corroborate the locations at that threshold. The two years share a prediction model.

The merge checks the reviewed table and both extracts, rejects marginal overlaps, and records the replaced IDs. The eastern cell is added as a second gzip member. All tower edits are in the western cell.

## Credits

Google Research [Open Buildings v3](https://sites.research.google/gr/open-buildings/) and [Open Buildings 2.5D Temporal](https://sites.research.google/gr/open-buildings/temporal/), filtered and adapted for approximate 3D display under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Contains modified Copernicus Sentinel data 2022 and 2023. Selected tower facts from [Wikidata](https://www.wikidata.org/wiki/Wikidata:Licensing) under CC0.
