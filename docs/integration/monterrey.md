# Monterrey regional survey

This native terrain pack replaces the flat Monterrey entry in the web survey directory. Its 164 landmarks include 140 destinations from standalone lots. The source folder is outside the pinned city catalog so normal landmark releases keep using the original model records. The region owns its terrain and streets. It does not enable the flat survey overlay.

## Rebuild

Use the compiler environment and a new TILTSHIFT_OUT directory. Keep the full-detail survey b92bb2555d1293b4 and its matching records file separate. The importer verifies the records digest. Raw footprint re-extraction would lose reviewed duplicate decisions. Supply the pinned inputs from surveys/monterrey/source.json under TILTSHIFT_CACHE/raw. The park reader verifies the 44 tiles in surveys/monterrey/parks/tiles.json, downloading missing inputs from the pinned snapshot.

```sh
python compiler/monterrey_region.py --survey "$SURVEY" --records "$RECORDS" --jobs 4
python tests/data/audit_roofs.py "$TILTSHIFT_OUT/monterrey" "$NEW_AUDIT_DIR"
python scripts/monterrey-landscape.py "$TILTSHIFT_OUT/monterrey" "$ZIP"
node scripts/monterrey-release.mjs "$TILTSHIFT_OUT" "$ZIP" "$RECEIPT" --dry-run
```

The compiler keeps the 64 m base grid aligned with 512 m tiles and blends fine 2 m pads. Paired INEGI surface and ground rasters supply 8 m canopy candidates. These are inferred trees, not measured trunk coordinates. An unmeasured area within a mapped park or woodland receives illustrative trees. A surveyed gap with no canopy evidence remains clear. ESA WorldCover supplies only an independent background tint. The archive omits these background surfaces, independent buildings, meshes and elevations.

## Distribution

Keep the ZIP and delivery receipt outside the repository. The archive contains exact BK01 commands for the public-space database at all four detail levels, with coordinates, schema, licenses, credits, input versions and SHA-256 pairs for input and output. See NOTICE.md and the license file in the archive. The website and the regional attribution include a free-copy request link.

The one-time migration command accepts --publish instead of --dry-run. It requires the previous flat address, validates the archive, uploads an unlisted free copy, reads it back and verifies the survey before changing the registry. The receipt contains the URL, release prefix, byte count and digest. Keep each version available and give the corresponding link to anyone requesting the data without charge or redistribution restrictions. Roll back by restoring the previous Monterrey entry through the normal website deploy. Do not delete the archive or old tiles.
