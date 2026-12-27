# Checking for duplicate buildings

Run from the repository root using the compiler environment. Choose a fresh output directory each time.

```sh
python tests/data/audit_roofs.py tiles /tmp/roof-audit
python tests/data/audit_roofs.py pack/monterrey /tmp/mty-audit --reference host.geojson
```

The first command checks each catalog entry independently. The second checks one city and also screens for misplaced towers against an independent WGS84 GeoJSON FeatureCollection of building polygons with numeric `properties.height` in metres. Give each reference a feature ID. Use whole footprints, without tile buffers.

* Read `cities.csv` for full-detail command counts and skipped complex or degenerate commands. The overlap check compares flat roofs in the same pack, including across tile boundaries. It cannot assess overlaps between separate packs or live basemap features.
* Use `roofs.csv` to locate each candidate. Tile addresses use the detail tile stem and zero-based command index. Look up original records in the pack's records archive. The percentage is intersection divided by the larger footprint area.
* An overlap indicates a match under the compiler rule. A shift is a review lead only. Empty results apply only to eligible geometry and supplied references. Inspect nearby towers, courtyards, stepped roofs and the live basemap at multiple zooms.

## Which geometry survives

The shared building compiler resolves equal outlines by height, roof detail and stable tie breakers. Near matches need at least 80% coverage of both footprints and compatible heights within 0.5 m or 5% of the lower height, whichever is larger. Heights use packed decimetres. Borderline overlap is rechecked after detail simplification and snapping. Unknown heights and detailed roof faces are excluded from near matching. A discarded match cannot eliminate a third neighbor. The city survey compiler includes a 72 m margin across district boundaries, then emits each survivor in its centroid district.

A shadow or displaced roof can be tens of metres away. Compare independent terrain and surface measurements, imagery dates and the host geometry before excluding it. Never remove a tower based on proximity alone. For confirmed errors, record the exact survey hash in `displacedSurveySha256` and each source ID, expected height and reason in `displacedRoofs`. See the Monterrey configuration. Recheck those decisions on source changes.

Rebuild with the original inputs and assets. Run `tests/data/verify_city_survey.py` and repeat the audit on the finished tiles. Reconcile indexed records against emitted buildings, landmark replacements and duplicates. Reviewed shifts were excluded before indexing. Compare the landmark mesh files and test the active map with adjacent tiles loading and unloading. The viewer handles basemap fragments separately from the compiler.

## Verify a removal-only rebuild

Run this alongside the audit, using the directories containing each city's `city.json` file.

```sh
python tests/data/compare_roofs.py original/berlin rebuilt/berlin > berlin-changes.csv
```

Use the same source and landmark release on both sides. The comparison checks the landmark mesh inventory and bytes, then compares the full-detail command multisets tile by tile. Reordering is allowed. A new or modified command, changed mesh, or removed complex roof stops the comparison. Use a separate review for deliberate changes of that kind.

Each CSV row identifies one missing command and the surviving flat roof with the highest intersection over union in the same or eight neighboring tiles. The two coverage fractions have different denominators. Inspect both, the heights, and the square metres outside that survivor. An empty survivor calls for explicit evidence such as a landmark courtyard exclusion. The comparison does not use the compiler's duplicate predicate. It can measure geometric loss but cannot verify physical identity, historical survey dates or separate basemap geometry.

For example, in Berlin two parts of building DEBE02YY200000iX rise to 51.1 and 52.8 metres. Removing the lower footprint would lose about 143 square metres of ledge. When the upper roof is at least 99% contained and occupies less than 98% of the lower footprint's area, keep both heights. Conversely, two nearly identical ground outlines can become identical at the detail tile precision. With at least 98% reciprocal coverage and exactly coincident packed bases, only the taller ground-up extrusion is needed.
