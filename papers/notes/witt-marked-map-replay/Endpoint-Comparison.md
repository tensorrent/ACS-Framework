# Same cases, three checks

Questions like this are why we built an auditable trail into the canonical-rewrite Graph State Machine. The concrete problem here: a composed rewrite can produce the expected output even if its two steps do not connect at the required endpoint.

![Head-to-head: first-order check detected 33,596 mismatches, exact output detected 34,058, typed endpoint checking detected 46,352.](witt-endpoint-comparison.svg)

Across both CP103-W formulas, replay all 56,704 starting-point reuse attempts and all 56,704 correctly connected paths. Among the reuse attempts, 10,352 are valid because the original and required parameters coincide in the field. These are explicit negative controls, not faults.

- **First-order output check:** caught 33,596 of 46,352 true endpoint mismatches; missed 12,756.
- **Exact full-output check:** caught 34,058; missed 12,294.
- **Typed endpoint check:** caught all 46,352. It rejected none of the 10,352 valid reuse attempts or the correctly connected controls.

Of the 12,756 routes that the first-order checker missed, 462 diverged at higher weights. The remaining 12,294 had identical full output. Their endpoint mismatches are distinguishable in the rewrite record, not in the output. The endpoint check answers that specific, declared route-validity question; it isn't a generic proof of semantic correctness.

## Replay

Run `node witt-endpoint-ablation.mjs --verify witt-endpoint-results.json`. No packages or network access are needed. The [data](witt-endpoint-results.json) records inputs, all counts per field and map, and three falsifiable witnesses. The [tool](witt-endpoint-ablation.mjs) enumerates the family, compares exact polynomials, checks the endpoint independently, and verifies the reported totals. [AISO Canon input](witt-endpoint-canon-request.json), [output](witt-endpoint-canon-response.json), and [bound receipt](witt-endpoint-receipt.json) certify dependency order; Node replay computes the arithmetic and tests the endpoint guard.

**Boundary:** These are explicit baseline checkers, not performance or functionality claims about all available tooling. This is the exhaustive comparison for the declared finite family, not a construction of an absolute-shtuka to arithmetic-tensor-geometry map.
