# Compare every custom model in two built checkouts

Run this opt-in check in a worktree with the full local `tiles` directory and the project's dependencies. It compares two **trusted local builds** against the same model files. It executes each checkout's release packer and loads its built worker on loopback. It does not fetch a catalog, run model recipes, publish assets or update a pin.

Build each checkout with `npm run build:fast` first. Rebuild the WebAssembly modules first if changing Rust. The check refuses stale modules in `dist`. Use Node 22 or newer with the project's installed Playwright browsers.

```sh
CHANNEL=chrome ROUNDS=5 node tests/codec/catalog-audit.mjs ../before ../after --pixels --no-growth
BROWSER=webkit ROUNDS=5 node tests/codec/catalog-audit.mjs ../before ../after --pixels --no-growth
```

Without `CHANNEL=chrome` the default is Playwright Chromium. Omit `--pixels` for a faster mesh-only comparison. The audit opens a server on a free loopback port and closes it when the browser exits. It writes each result under a new `.cache/codec-audit/<browser>-…/results.json`. The report contains paths, module digests, gzip and selected lengths, SHA-256 values, timings and optional frame evidence. No generated data belongs in Git.

## What must match

1. Each full model and preview in the local catalog appears once. Extra files and missing references fail the run.
2. Both release packers choose between a compressed payload and the original gzip. A fresh reader restores each packed selection and compares it byte for byte to the original. A returned gzip counts as a fallback. Review that count even when the byte checks pass.
3. Both workers receive the same terrain, replacement ways, position and roof height. Compare each result to the original worker reading the gzip, including typed arrays, every scalar and the shape of the response. A failed worker, fallback request or mismatched value stops the run.
4. With `--pixels`, the audit's WebGL renderer uploads both meshes to separate contexts. Two fixed 384 × 384 shots per model cover daylight and night. The camera comes from the original mesh. Compare every RGBA value and triangle count, and require visible detail against an empty frame. A GPU with two working contexts is required. Hashes belong to the run and device that produced them.
5. With `--no-growth`, even one file larger than its earlier selected copy fails the check after the report is saved.

## Interpreting times

`packMs` times the release packer once per file, including gunzip, candidate selection and the packer's own byte check. Module setup is outside the timer apart from lazy initialization. `workerMs` adds the median of each file's repeated worker round trips. `p95` is the nearest-rank 95th percentile across those medians. The worker measurement includes message transfer and mesh construction. It excludes network, initial module fetch, input slicing, comparisons and rendering. Both variants are warmed on each file and execution order alternates. The default is three measured rounds.

Compare several runs on an idle machine. A change in browser scheduling can affect the last few percent. The script reports speed and fails on deterministic mismatches. Use separate page and renderer checks for changes outside the codec.

## Compare architectural repetition on one checkout

Run from the built project root with Git, the repository's Rust toolchain, and the installed `wasm32-unknown-unknown` target. Use trusted local catalog files only.

```sh
CHANNEL=chrome ROUNDS=1 node tests/codec/catalog-audit.mjs . . --architecture --pixels --no-growth
BROWSER=webkit ROUNDS=1 node tests/codec/catalog-audit.mjs . . --architecture --pixels --no-growth
```

The first side uses normal publication. The second side copies the Rust sources to a fresh temporary folder, applies `tests/codec/architecture.patch`, and builds a separate encoder and reader with Cargo offline and locked. It checks the worker's format dispatch before changing the copy served over loopback. The original worker, modules, and release files on disk stay untouched. No new format is registered for publication.

The second side tries ten modes for each file. Each must restore the original bytes and pass the CRC check. The release choice wins ties and all existing gzip fallbacks stay gzip. The report records the winning `mode` on the second variant. Zero keeps the ordinary selection. Modes 12 and 32 find exact runs. The thousands digit identifies small corrections (1), paint remapping (3), sparse edits (4), or parameter reuse (5). The remaining digits specify the shortest run in triangles.

Experimental `packMs` includes the release selection, search, and verification of all ten candidates. Browser timing covers only the selected payload. See [measurements and limitations](architecture-reuse.md). The temporary reader accepts research frames only in this audit. Keep the ordinary audit in the release checklist.
