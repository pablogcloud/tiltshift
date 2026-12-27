# Predicting repeated geometry

BL03 extends the [compact landmark writer](compact-landmarks.md). The encoder and decoder both remember the last six instructions in seven independent groups. A pattern of window corners can continue across a change of paint. Repeated colors, reference distances and model details also benefit. The initial statistics, geometry, coordinate precision and mesh generation stay the same.

## Reader and writer

The first four bytes are `BL03`, followed by the original length as a varint, the entropy stream and a little-endian CRC register. This is the same CRC-32 over all original bytes as in BL02, stored before its final bitwise complement. The trailers distinguish formats even when a small model happens to make no predictions. The reader also checks the declared length, memory bound and final entropy state.

A single 32 KiB table lives for one model. Each entry holds part of the key and a predicted instruction. A match moves the probabilities toward that instruction. The weight grows when a correct prediction was surprising, and falls on a miss. The file still records the actual instruction. Nothing is supplied by another model or a recipe, and the browser executes no author code.

The optional writer export is `pack_model_v3`. The two older writers remain byte-compatible and the reader accepts all three versions. A release that opts into BL03 must use a new `l/3/` address and the matching loader. Retain the existing folders and plain gzip files. See [verification](verified-streams.md) for the build and full-catalog checks.

## Catalog results

For release `d26b77f0c2556bc3` we tested each writer on every input, including gzip fallbacks. The [release selection](architecture-reuse.md) keeps BL01 below 16 KiB, which brings the served total to 16,001,092 bytes.

| Format | Served bytes | Gzip fallbacks | Files smaller than BL01 | Files larger than BL01 |
| --- | ---: | ---: | ---: | ---: |
| BL01 | 16,573,102 | 39 | 0 | 0 |
| BL02 | 16,259,004 | 33 | 3,241 | 0 |
| BL03 | 15,961,974 | 22 | 3,699 | 0 |

All 3,904 outputs restored the same original bytes. The tests pin both short and long inputs, exercise wrong headers and payload damage, and compare a scalar decoder with an encoder on long, repetitive inputs. Browser tests cover the SIMD path. These numbers describe this release. Future models may differ, and a result that is larger than gzip always keeps the original.
