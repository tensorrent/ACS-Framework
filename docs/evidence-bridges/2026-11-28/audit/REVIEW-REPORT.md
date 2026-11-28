# Technical review — 28 November 2026

Status: locally reviewed research draft; human author/referee review and root payload approval remain outstanding. This is not an IEEE approval or a formal proof-verification result.

## Findings and corrections

The centered explicit formula uses distinct nontrivial zero locations with multiplicity counted once. Under RH, paired positive weights sum to the exact endpoint constant, yielding both the sharp bound and exact uniform tail norm. The converse uses an all-scale Laplace-transform premise; finite arithmetic tests cannot supply it. Classical analytic continuation, contour/log-derivative estimates and digamma remainder bounds are stated inputs, not proved by the program.

The rational program now rejects invalid windows, reversed exact intervals before rounding, and noninteger leaf values. Its certificate covers [1,100] by an exact endpoint, near-one argument, 128 cells and 35 gaps. Independent symbolic differentiation and integer factorization check the derivative identity and cover; 792 high-precision samples and a correction-series comparison are diagnostics only. The unchanged historical mpmath interval checker is separately rerun on [2,100000]. Omitting the fourth-prime-power contribution is an intentional failing control.

The finite DAG contract requires complete context and a coherent cache. Forty-four exact experiments compare with independent enumeration. Fresh/warm/overlapping/changed-schema outcomes, collisions and poisoned-cache controls are explicit. Rehashed false data demonstrates that a digest is not a proof. These experiments do not establish asymptotic circuit lower bounds, external proof correctness or a production certificate cache.

The metadata importer reconciles map entries, family headings, PDF files, aliases and catalog declarations at two full pins. Three withdrawals carry notice and history dates separately. Other entries are not implied to be validated. No vendor manuscript bodies or formal proof files are republished.

## Provenance, format and rights

[Claim ledger](claims.json), [source traceability](source-traceability.json), [provenance](provenance.json), [related-work inventory](RELATED-WORK.md), and [IEEE guidance review](IEEE-GUIDANCE.md) separate assertions from evidence. Prior private patch author dates are retained as metadata; missing committer/first-work/first-publication dates stay unknown. New commits use genuine times. The original private ZIP remains untouched.

The IEEEtran PDF has two vector figures, numeric references, an explicit AI-use acknowledgment and a self-contained abstract. Build/reference checks and rendered-page inspection have separate receipts. No venue is selected, the complete linked editorial manual was not retrieved, and no claim of full venue compliance is made. Bradley Wallace must confirm contributions, authorship and final conclusions before submission. The requested use policy is an artifact-specific draft, not an executed grant; existing SIP and third-party terms remain unchanged.

## Repository and website boundary

The target is the existing `site/` application and `scripts/build_site.py` pipeline. A generated data record, receipt-derived figures and explicit linked exports extend that site. Its workflow builds topic branches but deploys only on a push to main; this review changes no workflow or deployment setting. No push, merge, deployment or journal/archive submission is performed.

The frozen publication verifier already fails on eight source checksums at the public baseline. Those exceptions are retained in `receipts/site-and-baseline.json`; they are not silently excluded or described as a passing publication audit. The review does not overwrite canonical manuscript/PDF bytes or repair unrelated baseline files. Site build, navigation and browser checks are recorded separately.

Remaining limits: external Lean/comparator checks were not rerun; full filter study was not replayed; unavailable notes/export were not inspected; no complete repository-wide re-refereeing or first-publication reconstruction is claimed. The proposed public payload requires root's exact-file review before push. Archive metadata is a draft for separate evidence/code and manuscript decisions, with no DOI or public date assigned.

## Observed verification result

The existing static build and navigation entry points pass (five generated assets; 226 navigation links). All 25 package tests and all 44 exact experiment runs pass. The PDF has seven pages and 17 resolved citations; all pages were rendered and visually inspected. Nine underfull line warnings remain, with no missing fonts, overfull boxes or unresolved references.

Browser smoke verification is **blocked before launch**, not passed: the runtime's browser is missing, its official download returns HTTP 403, and the installed Chromium launcher has no backing executable. The exact CI Node/Playwright versions were not recreated. The new smoke assertions are provided, but desktop/phone rendering and dynamic-link execution remain a pre-push check on a functioning browser executor. No alternate-host or sandbox bypass was attempted.
