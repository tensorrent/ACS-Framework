# Same snapshot, different modification
**An exact AISO control · December 21, 2026**

Across 30 normalized rank-one function-field examples, one snapshot had only five distinct outputs. There were 75 unordered pairs with the same snapshot but different marked modifications. Keeping both the zero and pole orders distinguished all 30. So did two point readings in this restricted family, with a pole recorded explicitly.
 
![Two comparisons agree at t=0 but have opposite local orders at t=2.](shtuka-snapshot.svg)

## Look at one witness
Over F₇, compare a trivial line bundle on the projective line with rational Frobenius comparison (t−1)/(t−2) versus (t−2)/(t−4). The base is F₇ itself, so the base Frobenius pullback of the trivial bundle is trivial. The rational comparison is invertible away from the two indicated points and normalized to 1 at infinity.

- At t=0, both values are 4.
- The first has a zero at 1 and a pole at 2; the second a zero at 2 and a pole at 4. At position 2 these even have opposite local orders.
- At t=1, the first gives 0 and the second 5. Across all 30 examples the additional observation at t=1 distinguished every case; the inverse formula was checked case by case.

The test enumerates ordered distinct marks a,b from 1,…,6 with comparison (t−a)/(t−b). A pair count is unordered and only compares distinct specimens. Cross-multiplication independently checked equalities at t=0. Local orders were checked by divisibility over the same field. No floating point or statistical inference enters.

## Replay and receipts
Run `python3 replay.py verify receipt.json` (ordinary Python, no dependencies). The receipt binds the exact Canon graph input and records the order returned by the installed AISO Canon CLI. The CLI verified dependencies, not arithmetic. The separate Python replay verified the full arithmetic dataset; a changed reading was rejected. The request file ends in a newline for readability; the bytes fed to Canon were the one UTF-8 JSON line without that newline. There was no live API submission or deployment.

## Limit
This is a rank-one finite function-field **control**, not a construction of absolute shtukas over Spec(ℤ). The readout here is point evaluation, not a realization map from arithmetic tensor geometry. A test of the actual proposal needs a specified realization and a rule for the modifications it should preserve. Don't treat this engineered loss of information as evidence that arithmetic tensor geometry itself loses it.

Context: [OpenAI, Arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026) and [Fargues–Scholze, Geometrization of the local Langlands correspondence](https://arxiv.org/abs/2102.13459).
