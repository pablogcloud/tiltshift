# How much of a landmark repeats?

For catalog `d26b77f0c2556bc3` we kept the [BL03 predictor](recurring-geometry.md) with BL01 for short streams and gzip when packing loses. All three choices decode independently. The measurements below include the 39 gzip files and every preview. They exclude manifests and reader downloads.

| Selection | Full models | Previews | Total bytes |
| --- | ---: | ---: | ---: |
| Original gzip | 15,835,589 | 7,787,485 | 23,623,074 |
| Previous packed catalog | 11,349,737 | 5,223,365 | 16,573,102 |
| Mixed selection | 10,909,353 | 5,091,739 | 16,001,092 |

Of 3,904 files, 3,235 shrink and 669 keep their existing representation. The [catalog audit](catalog-audit.md) compares canonical bytes, worker results and day and night renders. Follow the [rollout guide](../integration/landmark-rollout.md) for older clients and the local dry run.

## Where repetition survives

We divided each full model into disjoint groups of 12 consecutive triangles, dropping the last incomplete group. The columns below count repeats after the first copy. The second column counts the first occurrence per file when the same group has already appeared in another file. The denominator is 1,221,794 groups in 1,956 files.

| Matching rule | Within a file | Additional across files |
| --- | ---: | ---: |
| Move the group, keep its paint | 27.49% | 0.09% |
| Move the group, ignore paint | 31.87% | 0.26% |
| Preserve coordinate ordering and ties on each axis, ignore paint | 52.36% | 12.11% |

These percentages measure matching geometry. For example, two windows can have the same corner order while differing in height, width, frame depth and color. The last rule recognizes both as the same pattern. A lossless encoder still has to send the dimensions, paint, indices and any differences in the original bytes. Changing the grouping or starting triangle also changes the match rate.

## Experiments left out of the reader

An offline Rust and WebAssembly prototype copied earlier triangle runs and encoded corrections, including paint changes, individual edits and repeated coordinate parameters. Each of ten choices round-tripped every file. Keeping the smallest payload per file lowered the total to 15,813,584 bytes. Finding those choices cost 54.38 seconds of encoder calls on one development machine. Reusing an already computed choice omits that search.

The expanded reader cost 2,075 more bytes with Brotli. Only five of 168 regions saved more than that even when counting every model and preview in the region. A cold visitor usually requests a subset. Cached readers and visits to multiple regions change the tradeoff. These research frames are excluded from the release and the shipping reader.

A separate C++ experiment learned 255 parameterized templates from full models in 132 regions. We held out all 937 full models from the other 36 regions. On these, templates reduced uncompressed bytes from 105,253,411 to 74,973,983. Interleaving the template parameters made subsequent Zstandard compression less effective. At level 6, the original data took 7,283,597 bytes and the interleaved version took 9,433,531 bytes before the 2,509-byte library. The mixed selection already serves those models in 5,053,926 bytes. The Zstandard comparison isolates the representation experiment and requires no new dependency in the SDK.


Two controls helped explain the result. Using the same interleaved layout with every template disabled took 9,756,929 bytes. The templates helped within that layout. Keeping parameter columns separate reduced the template version to 7,630,553 bytes. Even that exceeded the unmodified Zstandard baseline by 4.8%, before library cost. All three experimental readers reproduced every input byte.

The most promising reuse here comes from a nearby part of the same building. A different building often supplies only the order of the corners, which the existing predictor already encodes cheaply.

## Reproduce the local copy experiment

The [optional catalog audit](catalog-audit.md#compare-architectural-repetition-on-one-checkout) includes the experimental encoder and decoder. On the pinned input, 1,941 files shrank and 1,963 kept the release choice. The trial saved 187,508 payload bytes across the catalog. Five paired worker rounds per browser and six in-memory codec passes gave the following results on a development machine.

| Measurement | Mixed release | Experimental | Change |
| --- | ---: | ---: | ---: |
| Encode using previously chosen modes | 5.421 s | 5.497 s | +1.4% |
| Restore canonical bytes | 4.033 s | 3.646 s | −9.6% |
| Chrome worker | 16.649 s | 15.445 s | −7.2% |
| WebKit worker | 17.300 s | 16.226 s | −6.2% |

The codec figures use median pass totals and omit mode discovery. Worker figures sum per-file medians under concurrent load. Compare values within each row. On the same inputs, day and night render hashes agreed for all 23,424 comparisons across Chrome WebGL, WebKit WebGL and Chrome WebGPU. The command in this PR reproduces the WebGL checks. WebGPU was checked in a separate local harness.

Three rotated Chrome runs per build measured median time to idle on a New York map, including downloads. The desktop profile used 6 Mbps, the emulated phone 4 Mbps, and both used 80 ms latency.

| Profile | Original | Mixed release | Experimental |
| --- | ---: | ---: | ---: |
| Desktop | 5,404 ms | 5,739 ms | 5,455 ms |
| Emulated phone | 4,485 ms | 4,511 ms | 4,440 ms |

Holding the mixed release request list fixed, the experiment saved a median 379 bytes on desktop and added 1,037 bytes on the phone after the reader and script cost. Actual request lists vary with reader startup. All visits within each profile agreed on visible batches. The original checkout also predated an unrelated world change. These timings cannot establish performance parity. Repeat against the same base on an idle host before deployment.

A future experiment could preserve the author's repeated floor or window instructions before triangulation. This trial works on finished triangles, so it cannot measure the savings from retaining those instructions.
