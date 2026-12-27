# Incremental model bundles

Ship the loading support before enabling publication. Older clients ignore the extra manifest fields. The website build adds bundles only for pinned city packs with at least 96 landmarks and a compatible model codec. Standalone lots stay independent. A survey gets its own bundles the next time it is prepared. An ordinary site release leaves previously published surveys alone.

Each city reports four counters during staging.

- `encoded` counts overview files sent to the model encoder. Survey publication already has its own packed files.
- `partitions` counts spatial cells that had to be divided into groups, once for each encoding.
- `built` and `reused` count new and restored groups across both encodings. Two encodings can produce the same URL.

The site uses the existing delivery artifact. Both code builds and model stages save the current per-city entries in `.cache/http/model-blocks-*.mb` alongside the Brotli files. A fresh build checks the local cache and then `DELIVERY_SEED`. The workflow retains artifacts for seven days. Independent survey preparation uses `.cache/survey-blocks`. No cache entry authorizes a release.

Even a warm build checks source hashes, decodes cached model bytes, checks bundle slices, maps filenames to the current catalog order and writes the complete staging directory. Moving a building across a 640 m boundary affects both cells. A split can change several groups in one cell. A missing or incompatible seed triggers a cold build. Changing the grouping logic or encoder invalidates the cache automatically.

To disable new bundle publication, set `TILTSHIFT_MODEL_BLOCKS=0` for the site build or survey preparation. Previously published immutable survey URLs stay intact. To exercise fresh-runner reuse and recovery locally, run `node --test tests/integration/model-blocks.test.mjs` with New York tiles available.
