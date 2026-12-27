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
