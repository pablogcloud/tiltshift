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
