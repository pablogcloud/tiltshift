# A second encoding for landmark copies

A coordinate can often be described several ways. Repeated window panels, for example, may reuse a previous coordinate or the width of a nearby panel. A first match can take more bits than a later match that the two current probability tables consider likely. The BL02 writer tries these exact alternatives.

For axes with multiple matches it takes the largest probability, breaking ties in the original order. For new values it compares the entire cost of eligible recent positions, exact or adjacent lengths with their sign, and short deltas. A quarter-bit preference for the original choice limits disruption of subsequent predictions. Only the winning symbols update the probability tables. Files below 16 KiB keep the inexpensive search.

## Framing and integrity

| In order | BL01 | BL02 |
| --- | --- | --- |
| Magic | BL01 | BL02 |
| Original byte count | Varint | Varint |
| Next | CRC-32 | rANS data |
| Last | rANS data | CRC-32 |

Each checksum is little endian and covers the complete original unzipped model. Both versions check the expected length, memory limits and final entropy state. The two layouts also let the decoder reject a changed magic word on an otherwise valid stream. The prior, triangle order, coordinate grid, materials and mesh builder are unchanged. No recipe, code or extra table is downloaded.

## Rollout

The new `pack_model_v2` export is opt-in. The original `pack_model` and every previously published file keep working. This change only prepares the reader and writer. Keep publication on version 1 until the loader understands both version numbers. When the publisher switches, use `l/2/` for the new copies. Keep `l/1/` and all originals. An older SDK ignores an unsupported folder and uses the gzip copy.

Run the checks in [verified streams](verified-streams.md). The model tests pin the old and new writer output separately, check both layouts with the same reader, and corrupt lengths, checksums and payloads before exercising a successful recovery. Set `ALL=1` for the full catalog.

On the 3,904 original model files of release `d26b77f0c2556bc3`, selecting gzip on ties in both versions gives 16,573,102 bytes with BL01 and 16,259,004 bytes with BL02. There were 3,241 smaller files, 663 ties and no increases. The result describes this catalog. A newly authored building may have a different distribution.
