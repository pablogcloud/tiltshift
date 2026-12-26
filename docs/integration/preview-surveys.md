# Preview several building surveys on one map

Run this from a checkout with the explorer, the [survey compiler](../data/city-surveys.md), and the built base tiles in `tiles/`. Build the site first so its lot directory matches the checkout. Use local packs that you compiled and verified from trusted input files.

```sh
npm run build
node scripts/preview-surveys.mjs \
  /path/to/berlin/pack /path/to/berlin/assets \
  /path/to/paris/pack /path/to/paris/assets
```

Open the printed loopback URL. The default port is chosen automatically. To use a specific port, set `PORT`. Stop the server with Control-C. The command makes a temporary directory, links to the existing tile files, writes a map catalog and, when needed, a filtered copy of a donor manifest. Keep the original folders in place while browsing.

## Pair a pack with its inputs

Give the command one pair of paths per survey. The first folder contains `catalog.json` and one or more compiled regions. The second contains the exact `assets.json` from staging that survey. Its digest must match the compiler receipt. The preview checks that current lot and city registrations agree with the staged ones, the original source IDs and centers match, and model bytes still have the recorded hashes. A partial spatial extract, a duplicate destination, or a missing model stops the preview.

Each survey region in the temporary catalog gets a `surveyOrigins` object. Its keys are original lot or city IDs. Each value lists the model IDs from that source in their original menu order. For example, a survey can put a campus and a stadium under the same city without changing links to either.

```json
{
  "surveyOrigins": {
    "campus": ["library", "chapel"],
    "ballpark": ["stadium"]
  }
}
```

A full handoff retires the previous region locally. The explorer resolves a city-only link to its original first place. When an existing region lends just one landmark, its other destinations stay in their original menu. Model links and history requests keep the source region even if another city uses the same model ID. The original lot registry remains intact.

## Verification and release boundary

Run `node --test tests/integration/preview-surveys.test.mjs` for the directory tests. With the explorer changes, `node --test tests/web/survey-links.test.mjs tests/web/opening-files.test.mjs` also covers old links and missing terrain files.

The preview is for the map. The site’s publication catalog, author history, licensed portraits, search listings and share images still use the original IDs. Keep those inputs separate from this temporary catalog. A public rollout needs a versioned tile release and checks for each of those services. This command has no upload or deploy step.
