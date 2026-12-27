# Packing a release

The public `packer()` and `pack(names,read,write)` entry points are unchanged. Both verify a candidate with the shipping reader before exposing it. If the candidate is larger, malformed or cannot be decoded, the caller receives the original file. Encoding exceptions are also recorded in `odd`. Disk errors still fail the batch.

* One incremental batch can run in the calling thread. A landmark-only batch skips compiling the tile reader and bundling its TypeScript unpacker.
* Larger batches compile modules once. Every worker owns its WebAssembly instances and uses at most two files at a time, so one file can be read or written while the other is compressed.
* Only owned output buffers cross the worker boundary by transfer. Inputs can reference a shared pool or remain in use by the publisher.
* The publisher stops scheduling on a disk or worker error and drains outstanding operations before rejecting. A failed file cannot silently leave an incomplete publish.

Run `node --test tests/integration/pack-workers.test.mjs` to exercise both execution paths and `npm run test:integration` for a local release rehearsal. These commands need the existing tiles and modules. They do not publish a release.
