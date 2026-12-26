# Checking a landmark against its new neighbors

A street view that worked for an isolated landmark can look straight into the wall of a new neighbor. A city survey can set a different bearing and pitch for that landmark. The compiler writes these two angles into both the SDK manifest and the search catalog. It leaves the center, height, zoom, framing, masks, credits, mesh files and source models alone.

## How a correction applies

The optional files in [sightlines](../../compiler/city_surveys/sightlines/) are named for the survey ID. Each entry is keyed by landmark ID. The two hashes refer to the original staged site manifest and the main model file. A newer source view or mesh invalidates the correction automatically. Revisit the camera visually before updating either hash. The existing input checks still reject files that differ from their staging receipts.

## How to review

1. [Compile the survey](city-surveys.md) with its original staged assets. Serve the pack as the SDK tile root. Check the city ID in its catalog, which can differ from the survey ID.
2. Run the geometry check below with that city ID and the local preview origin. Omit `PLACE` to test the full city.
3. Open the same landmark in the street map. Check a wide window and a narrow phone view with the surrounding buildings loaded. A positive hit can miss an intervening roof from another layer. For a proposed correction, compare both angles at the same center, zoom and viewport. Look for recognizable facades, a clear foreground and enough room to read the building's shape.

```sh
ORIGIN="$preview" CITIES=toronto PLACE=image-centre \
  VIEW=phone,desktop,narrow,tablet,wide CHANNEL=chrome npm run test:views
```

The SDK samples a 21 × 21 grid with labels disabled. A building needs a hit in the central 9 × 9 square. Details, parks and bridges can be away from the center. In either case the intended landmark must be visible.

The registers contain camera choices for the corresponding city surveys. A register for a survey that has not been built has no effect on other cities or on standalone lots.
