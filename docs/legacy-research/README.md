# Legacy RH research: dated review and elimination ledger

**Audit date:** 2026-12-10  
**Scope:** Early public Riemann Hypothesis and prime-phase claims by Bradley Wallace. Neither this review nor the current ACS Framework claims a proof of RH or GRH.

Bradley Wallace is an independent researcher without formal mathematics training. His recollection is that he began this line of inquiry around February 25, 2024. The early public work was AI-assisted and used language that sometimes overstated what the evidence supported. The original work remains available at the pinned revisions below. This review preserves the route, marks where it failed, and explains which questions carried forward.

## Source timeline

| Material | Pinned source | Recorded date and meaning |
|---|---|---|
| Nonlinear phase-coherence manuscript and runnable examples | [Historical Git revision](https://github.com/Koba42COO/Nonlinear-Approach-to-the-Riemann-Hypothesis/tree/6356eef9c69c9760fd320b92e423ff714d71f72a) | 2025-09-04 UTC, date on the reviewed Git revision |
| Independent Research overview | [Historical research overview](https://github.com/Koba42COO/bradley-wallace-independent-research/blob/081f9bd3857b0ce4ff0fdf8726b65f9c1bf69873/RESEARCH_README.md#L18-L36) | 2025-12-08 UTC, date on the reviewed Git revision; the current default README is about SquashPlot |
| ACS prime–zero coupling edit | [July 13, 2026 Git revision](https://github.com/tensorrent/ACS-Framework/commit/898ee9057006c66753fc85422e330eae25deae8e) | Dated source revision, not priority evidence for the narrower later bound |
| Current ACS Paper B | [September-amended preprint on Zenodo](https://doi.org/10.5281/zenodo.25057739), deposited 2026-12-10 | Current conditional result and explicit withdrawal of the earlier converse |
| Scoped formal checks | [Pinned Lean verification scope](https://github.com/tensorrent/ACS-Framework/blob/857e53acef78a1de7a604366a4c5a373b82b6906/code/frontier_verification/README.md#scope) | Checks only declared theorems; neither real-part identification nor a proof of RH |

Git dates are metadata on the pinned objects. They do not, by themselves, establish when a file first became publicly accessible or when a claim was first conceived. [Claim ledger](claim-ledger.json) records source object IDs and evidence status.

## What failed

- **LEGACY-PHASE-001 (T4):** [The old displayed lower bound](https://github.com/Koba42COO/Nonlinear-Approach-to-the-Riemann-Hypothesis/blob/6356eef9c69c9760fd320b92e423ff714d71f72a/A%20Nonlinear%20Approach%20to%20the%20Riemann%20Hypothesis#L330-L347) fails under its own two-pole formula. Substituting β = 51/100 and t = γ = 20 gives an exact magnitude of 400000/16000001, which is less than the stated floor 5/16. This is a counterexample to the displayed inequality, not a claim that ζ has a zero at the test coordinates.
- **LEGACY-MATRIX-002 (T4):** [The displayed positivity lemma](https://github.com/Koba42COO/Nonlinear-Approach-to-the-Riemann-Hypothesis/blob/6356eef9c69c9760fd320b92e423ff714d71f72a/A%20Nonlinear%20Approach%20to%20the%20Riemann%20Hypothesis#L374-L380) claims positive definiteness for a matrix with entries vᵢvⱼ. It is positive semidefinite and has rank at most one. In dimension greater than one it cannot be positive definite. For v = (1, 2), the nonzero vector (2, −1) has quadratic form zero.
- **LEGACY-REALITY-003 (T4, stated test premise only):** The claimed contradiction from failure of the reality of Hardy's Z is not a valid discriminator. The standard `Z(t)` is real for real `t` by its phase choice and the functional equation, independently of RH. See [NIST DLMF §25.10(i)](https://dlmf.nist.gov/25.10.i). That does not establish bounds for an independently defined model phase.
- **LEGACY-HEADLINE-004 (withdrawn; verification claim unverified):** The [historical overview](https://github.com/Koba42COO/bradley-wallace-independent-research/blob/081f9bd3857b0ce4ff0fdf8726b65f9c1bf69873/RESEARCH_README.md#L18-L36) describes a “solution” and reports a finite count and fitted statistics. The solution claim is withdrawn. This audit does not independently verify the reported count or statistics. A finite set of checks cannot establish RH for all nontrivial zeros. The old `T=10^15` and speed claims are not certified here. Unrelated FHE, quantum-performance, and physical claims were not audited and are not validated by these results.

## What carried forward

The reusable idea was to turn a phase or spectral suggestion into a testable observable and record what the observable can and cannot identify. It was not the old lower bound or a proof by phase coherence. The amended Paper B keeps a boundedness result for certain **fixed finite normalized oscillatory sums under RH** and withdraws the earlier converse. Neither that result nor an ordinate-only diagnostic supplies an unconditional result at growing height or determines the real parts of all zeros. The small synthetic pair in the checker illustrates why a projection that retains only ordinates can lose real-part information; neither synthetic spectrum is claimed to be the zeta zero set.

## Replay

Run `python3 docs/legacy-research/check_legacy_claims.py` from the repository root. The checker uses Python's exact rational arithmetic and replays the phase and matrix counterexamples and the synthetic ordinate control without network access or executing the legacy code. Compare its output to [the expected receipt](receipt.json). These are deterministic checks, not a claim that the native AISO historical-audit pipeline was run. The Tier 4 classification follows the [pinned ACS evidence definition](https://github.com/tensorrent/ACS-Framework/blob/857e53acef78a1de7a604366a4c5a373b82b6906/site/data/claims.json#L20-L23). Append new reviewed rows or dated superseding notes rather than editing the pinned historical sources.
