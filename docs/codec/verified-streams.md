# Faster workers with the existing packed files

These measurements isolate the worker changes with BL01 landmarks and BK03 or BP03 tiles. All three keep their original CRC-32 over the reconstructed bytes. For the current mixed landmark selection and versioned folders, see the [catalog results](architecture-reuse.md) and [rollout guide](../integration/landmark-rollout.md).

## What changes

* The reader expands the CRC tables once when it loads a prior. Eight independent table lookups account for each full group of eight bytes. The original byte step handles the tail and decimal seeds.
* The landmark walker reserves its arrays from validated counts, searches recent values eight at a time, and writes corner deltas when the face is available. It retains the first matching rank and the canonical order.
* The publisher screens tree grids with a rounded phase table. Its error allowance lets each possible winner through to the original floating-point score. Other coordinate ranges take the full search. Price estimates reuse the same log values across candidates.
* The worker can ask the mesh module to share completely identical corners during index remapping. It still sends the same arrays, index widths, clusters, wires, lights and labels. The original model entry point remains available. With a cached older module, the worker calls the TypeScript sharing pass.
* The mesh builder writes common model triangles in one operation and keeps original heights where the terrain can move a corner. Normal directions near a rounding boundary or outside the safe range retain the scaled length calculation.

The optional model reader remains separate. It validates the complete unzipped file before the mesh module reads it. A broken copy still triggers a request for the plain asset.

## Reproducing the checks

Use the pinned tiles and compiler. Start from the repository root.

```sh
npm run wasm -- --check
npm test
npm run test:tiles
ALL=1 FUZZ=2000 node --test --test-concurrency=1 tests/codec/packed.test.mjs tests/codec/packed-models.test.mjs tests/codec/wasm.test.mjs
CHANNEL=chrome node tests/codec/browser.mjs
CHANNEL=chrome node tests/loading/packed-models.mjs
CHANNEL=chrome node tests/loading/packed.mjs
CHANNEL=chrome npm run test:browser
(cd wasm/encoder && cargo test --offline --locked --release --target "$(rustc -vV | sed -n 's/host: //p')")
```

Use `BROWSER=webkit` in place of `CHANNEL=chrome` for the second browser. The Rust checks cover the checksum, short tails and the tree grid bound. The worker suite includes a cached module without the new entry point, disabled WebAssembly and failed downloads. The catalog test checks both shared and unshared meshes, including models that stay as gzip.

On release `d26b77f0c2556bc3` we also compared every output against the original modules at `625d3f1a4`. All 32,293 tile choices and 3,904 landmark choices matched exactly, including the 41 gzip fallbacks. The complete set of model payloads occupies 16,573,102 bytes. No new codec version, catalog change or bulk repack is needed for this change.
