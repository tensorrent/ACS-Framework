# AISO Graph State tooling record

Questions about what gets lost between an input, a representation, and a transformation are exactly what drove us to build the Graph State Machine. This record gives the input rules, reported data, exact checks, and the limits of the tool.

- **Exhaustion:** All 492,128 eligible cases across 35 settings. Comparing the first revealing weight against the reindexed degree bound found 29,236 nonzero cases hidden at the first possible checkpoint.
- **Composition:** 28,352 cases per map. All correctly marked two-step paths matched the direct operation. Restarting step two at stale q caused 17,180 B and 16,878 D mismatches; 382 and 80 respectively matched at weight one despite being wrong.
- **Witt product:** 52,392 cases per map. Modifying either one input before the product matched modifying the output once in every case. Applying the modification to both inputs instead produced 38,408 B and 30,390 D mismatches; 8,113 and 95 respectively were hidden at weight one.

The coefficient checks use normalized denominator polynomials of the generated series over prime fields. Equality of those polynomials is equality of the represented series in these cases. For the exhaustion test, the denominator after reindexing has degree at most four, because inputs have at most four entries. An independent subset-product coefficient check is included. The code records the first polynomial coefficient that differs and exact witnesses. The input primes, parameter ranges, alphabet rules and counts per setting or field are in the machine-readable results.

## Replay entry point

`node graph-state-witt-replay.mjs --verify graph-state-witt-results.json`

The [replay tool](graph-state-witt-replay.mjs) uses only Node core. Running it without arguments emits the complete report with ranges, counts, and witnesses. A deliberate count change was rejected. The [AISO receipt](graph-state-witt-receipt.json) binds script, data, and [Canon request](graph-state-canon-request.json)/[reply](graph-state-canon-response.json). Installed Canon verified dependency order; it did not verify the arithmetic. The arithmetic checks above replay separately.

This records a finite test of published CP103-W formulas. No claim is made about a global absolute-shtuka translation or about what an unrestricted arithmetic-tensor realization preserves.

## Head-to-head: same cases, three checks

![First-order misses 12,756 wrong routes; full output misses 12,294; typed endpoints miss none in this finite corpus.](witt-endpoint-comparison.svg)

Here is the [complete endpoint ablation](Endpoint-Comparison.md), with a standalone replay, per-field data, exact witnesses, and an AISO receipt.
