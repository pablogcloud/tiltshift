# Switching publication to BL03

Merge reader support and the loader for BL01, BL02 and [BL03](../codec/recurring-geometry.md) before changing publication. This step switches only the optional landmark copies. The original gzip files, terrain and packed tile format remain available at the same addresses.

A version change makes the next tile publication repack every landmark, including older entries. It happens once, even in a model-only release. Each new copy uses the original folder identifier under `l/3/`. The city manifests and the published index must refer to format 3. A reader that only knows format 1 or 2 will use the original gzip files. Keep all old folders available.

## Rehearsal

Start with the pinned files and existing dependencies. These commands exercise publication locally.

```sh
npm run wasm -- --check
npm test
npm run test:integration
ALL=1 node --test tests/codec/packed-models.test.mjs
CHANNEL=chrome node tests/loading/packed-models.mjs
BROWSER=webkit node tests/loading/packed-models.mjs
npm run tiles -- publish --models --dry-run
```

Review the number of packed files, gzip fallbacks and encoder errors. Inspect the staged `.cache/release/` index, landmark copies and manifests. The first real publication belongs in the normal protected release workflow. No pin change is part of this pull request. A code-only deploy may still point at a version 1 or 2 release. Upgrading directly from BL01 is supported. No intermediate publication is required.

## Rollback

Before publication, revert the version and writer selection together. After publication, the previous pin and all its copies remain usable. Roll the release back through the normal process. Keep all three readers in the SDK while these releases are in use. Never overwrite a published object or repurpose a version number.

## Retaining existing gzip responses

Release `d26b77f0c2556bc3` served 39 landmark files as their original gzip under `l/1/`. The new writer could pack 17 of them, saving another 35,364 bytes in total. Those transitions consistently cost extra worker time in both Chrome and WebKit. For example, the full High Line took about 25 ms with a packed reader and 10 ms with native gzip in Chrome.

The publisher preserves the complete set of 39 previous gzip decisions by content digest in `scripts/landmark-gzip.mjs`. This avoids rerunning an old encoder on every file. The list comes from the original release and is fixed for this migration. It is independent of model names and browser measurements. New or edited files follow the usual size and exact restore checks. Monitor their worker timings separately. Never change the representation under an already published address.

Verify the list before rollout with a full checkout of this pinned release.

```sh
CHECK_LANDMARK_MIGRATION=1 node --test tests/integration/landmark-gzip.test.mjs
```

The audit independently runs the BL01 writer and reader on all 3,904 originals. It requires that every former gzip selection stays gzip, every other selection is no larger, and the original bytes are recoverable. The resulting catalog occupies 16,001,092 bytes, down from 16,573,102.

## Small landmarks

Include this policy before the first version 3 publication. Do not repack an existing immutable URL. Version 3 selects a capable reader. The payload identifies the instructions for each file.

After preserving the 39 gzip choices, the writer uses the original BL01 instructions for models whose decoded length is below 16,384 bytes. Larger inputs use BL03. Both use the same lossless reconstruction checks. The decoder already understands both. This also applies to brand new inputs without consulting the name or the timing of a particular model.

The cutoff matches the existing minimum size for the encoder's alternative coordinate search. At the pinned release it retains 630 original frames, giving back 3,754 bytes across the entire catalog. This avoids the fixed prediction work on short streams, including the small 101 California Street preview. The other 3,235 models use BL03. New or changed inputs that do not benefit from either encoder keep gzip as usual.
