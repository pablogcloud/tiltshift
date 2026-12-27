# FiDi streaming experiment

Run from the repository root with the local New York tile tree. The server binds to loopback and builds the blocks in memory. No release artifacts change.

```sh
mkdir -p .cache
openssl req -x509 -newkey rsa:2048 -nodes -days 1 -subj /CN=localhost -keyout .cache/key -out .cache/cert
BASE=e635a30d1 RTT=800,80,20 ORDER=lab,base COLD=1 node tests/loading/fidi.mjs
BASE=e635a30d1 RTT=80 SHOTS=1 node tests/loading/fidi.mjs
BASE=e635a30d1 RTT=80 WK=1 SMALL=1 ORDER=lab,base,base,lab node tests/loading/fidi.mjs
RTT=80 ORDER=bad node tests/loading/fidi.mjs
```

The timer starts before constructing the scene SDK or jumping the camera and ends on SDK idle. The server delays individual responses over local TLS. It does not cap bandwidth, simulate packet loss, run the full website or use production CDN compression. Request totals can include speculative transfers before label fades finish. The p95 column samples animation frame intervals while waiting for idle. It is not a continuous gesture benchmark.

| Cold Chrome, 1670 × 1208 | Baseline | Experiment | Model requests |
|---|---:|---:|---:|
| 800 ms | 15566 ms | 9246 ms | 239 → 63 |
| 80 ms | 1598 ms | 1185 ms | 239 → 64 |
| 20 ms | 971 ms | 902 ms | 239 → 64 |

These are single paired observations. At 80 ms, model traffic including speculative work went from 1101 to 1113 decimal KB. An instrumented run attributed 11761 bytes to idle model prefetch. There was no consistent pan benefit. In a separate corruption run all 261 active items returned with zero map errors, at higher transfer cost. Mobile-sized WebKit at 80 ms completed in 1095–1113 ms versus 1261–1267 ms in the two reversed-order pairs.

Compare the PNG pairs with and without the label overlay. Chrome scene pixels matched after first load, a northward jump, close zoom, and return. Label placement varied with arrival order, including between unmodified runs. Before shipping, check actual CDN packaging, constrained throughput, physical mobile devices, host WebGPU, gesture performance and label stability. Keep the feature opt-in via the experimental manifest.

## MapLibre and site checks

The site changes live on `ts/integration/fidi-delivery` (6cc07ae67). Build the SDK with `npm test`. Use the TLS files above and point SITE at the site generator relative to tests/loading/fidi-host.mjs. For a combined checkout use `../../scripts/model-blocks.mjs`. Without SITE, the harness uses a test-only manifest. Set BASE to the unmodified commit. The host test serves the local world page with the NYC survey, optional instant preview and real packed model decoder. It delays and caps the tile responses. HTML, JS and the decoder itself come from loopback. It does not reproduce edge cache misses or radio conditions.

```sh
export SITE=../../../fidi-delivery/scripts/model-blocks.mjs
export BASE=e635a30d1
NET=80:10 GPU=webgl2,webgpu PIXELS=1 node tests/loading/fidi-host.mjs
WK=1 SMALL=1 NET=80:10 PIXELS=1 node tests/loading/fidi-host.mjs
INSTANT=1 COLD=1 NET=800:4,80:10 node tests/loading/fidi-host.mjs
VIEW=-73.989628,40.74106763,17,53,0 TRIP=1 INSTANT=1 NET=800:4,80:10 node tests/loading/fidi-host.mjs
BAD=corrupt ORDER=lab COLD=1 node tests/loading/fidi-host.mjs
BAD=missing ORDER=lab COLD=1 node tests/loading/fidi-host.mjs
```

NET sets delay in ms and shared transfer rate in Mbps. The trip timer starts immediately before a 900 ms camera animation. The open timer starts at navigation. The instant path waits for handover, so its opening frame interval is unavailable. PIXELS compares the full rendered map canvas within each backend at rest. Label overlays are separate and their collision choices can vary with arrival order.

| Chrome test | Baseline | Candidate | Model requests |
|---|---:|---:|---:|
| Instant FiDi, 800 ms / 4 Mbps | 14.42 s | 9.29 s | 234 → 66 |
| Instant FiDi, 80 ms / 10 Mbps | 3.01 s | 3.05 s | 234 → 66 |
| Flatiron opening, 800 ms / 4 Mbps | 8.17 s | 8.17 s | 64 → 64 |
| Flatiron to FiDi, 800 ms / 4 Mbps | 14.16 s | 8.73 s | 237 → 65 |
| WebGL 2 direct host, 80 ms / 10 Mbps | 2.24 s | 1.90 s | 234 → 62 |
| WebGPU direct host, 80 ms / 10 Mbps | 2.25 s | 1.92 s | 234 → 62 |

These are individual paired trials. A prior high-latency baseline trip took 35.51 s. The table uses the faster baseline. The 12 scene comparisons covered opening, pan with rotation, close zoom and return in both Chrome backends and portrait WebKit WebGL 2. With all bundles missing or corrupted, both fault tests finished with 251 active items and zero map errors.

Only the website's NYC manifest gets the index, about 11 KB more gzip in this fixture. Model prefetch is off. The preview uses gzip bundles and the host waits for decoder support before using packed bundles. The SDK remains compatible with the previous site. Release the loader before the website builder. Set TILTSHIFT_MODEL_BLOCKS=0 when rebuilding the website to omit both indexes and all block files. No tile republish is required.

Across four 80 ms / 10 Mbps trips, baseline times were 2164, 2083, 2346 and 2247 ms. Candidate times were 2248, 2009, 1847 and 1795 ms. The median improved from 2206 to 1928 ms, with one slower candidate. Browser order was reversed between pairs.

Published bundles opt into a city allowlist on the tile host. The lookup is
shared by preview and full streams on a page and never delays individual
requests. Changes apply on reload. The host test intercepts this one request
at the simulated latency. Set OFF=1 for an empty list, BAD=corrupt to damage
the payload, or CITY and VIEW together to check a different dense downtown.
