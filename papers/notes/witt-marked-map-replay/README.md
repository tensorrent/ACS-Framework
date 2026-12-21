# Same low weights, different maps
**ACS Framework field note · December 21, 2026**

![8,118 exact tests in 14 prime fields: all 8,004 nonzero inputs distinguish the maps at revealing weights.](witt-results.svg)

We tested the actual two marked maps in [José Brox's CP103-W Witt-model proposal](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/manuscript/65-witt-frobenius.md#cp103-w-continued-frobenius-at-the-cyclotomic-divisor). **All 8,118 tested specializations agreed below weight m; all 8,004 nonzero inputs distinguished the two maps at a higher weight.** The other 114 were intentional all-zero controls. The result illustrates exactly what a low-weight record can leave out.

## What we ran
- **Corpus:** 14 prime fields; 57 valid (prime, m, q) settings with 2 ≤ m ≤ 12. We enumerated all two- and three-letter multisets from 0 through min(7, p−1), including the all-zero inputs. Each check retains weights 0 through 4m. We included 334 characteristic-p cases with m=p and q=1.
- **Actual formulas:** For H(t)=∏(1−xᵢt)⁻¹, compute BₘH by multiplying H(qᵃt) for a=0,…,m−1, and compare with DₘH=H([m]q·t), where [m]q=1+q+⋯+q^(m−1). These settings have [m]q=0, so DₘH=1. In the nonramified settings q has exact order m; in the characteristic-p settings q=1.
- **Independent arithmetic check:** Use elementary-symmetric denominator coefficients to compute ∏(1−xᵢᵐtᵐ)⁻¹ by series division, rather than the product of shifted H series. All 184,686 coefficient comparisons matched B. As a negative control, setting q=1 in the nonramified branch failed to reproduce B's expected values in 7,657 of 7,784 cases.
- **Small witness:** In F₃ with m=2, q=−1 and alphabet (0,1), B₂H=1/(1−t²), while D₂H=1. They agree through weight 1 and differ at weight 2. Nothing about that absence at weight 1 can identify the higher-weight behavior.

## Data and replay
- [Per-setting counts and first exact witness](witt-results.json), [deterministic enumeration and coefficient checks](witt_replay.py).
- Run `python3 witt_replay.py witt-results.json` with Python 3. No third-party dependencies.
- [Original 30-case rank-one calibration](Rank-One-Control.md), with its [case data](receipt.json), [replay](replay.py), and separate Canon graph receipt. That calibration is a distinct experiment, not the evidence for the Witt run.

The installed AISO Canon CLI verified the eight-node dependency graph for this run. It did not validate the coefficient arithmetic; the separate exact replay did. See [the bound receipt](witt-aiso-receipt.json), [Canon input](witt-canon-request.json), and [Canon output](witt-canon-response.json).

## What this does not say
This reproduces a finite polynomial identity from a **specific proposed model**. Its value is showing that which weights a representation retains matters for distinguishing these marked maps. It neither constructs absolute shtukas over Spec(ℤ) nor establishes a correspondence with [arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026). The two tested maps are from the proposal; neither is asserted here to be the global ATG realization.

## Tooling follow-up

See [AISO Graph State tooling record](Graph-State-Tooling.md) for the finite exhaustion, composition and product data; exact replay; negative controls; and the separate Canon receipt.
