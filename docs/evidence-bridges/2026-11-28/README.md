# Scoped evidence and reusable computation — reviewed version 0.2.0

This local review version extends the evidenced 27 November 2026 draft. It is prepared for proposed public review, not submitted, published, or approved by IEEE. [Use policy](RIGHTS.md) applies only to new material; [third-party terms](THIRD-PARTY-NOTICES.md) remain intact.

- [Seven-page manuscript PDF](manuscript/evidence_bridges.pdf) and [LaTeX source](manuscript/evidence_bridges.tex).
- [Review report](audit/REVIEW-REPORT.md), [claim ledger](audit/claims.json), [dated provenance](audit/provenance.json), and [related-work inventory](audit/RELATED-WORK.md).
- [ACS addenda](acs-addenda/README.md), [metadata-only corpus index](corpus/README.md), and [figure captions, data and hashes](figures/manifest.json).
- [Reproduction receipt](receipts/reproduction.json), [independent audit](receipts/independent-audit.json), and [historical wider-window check](receipts/historical-riesz-rerun.json).

The exact-rational certificate covers [1,100]. The unchanged historical mpmath interval arm covers [2,100000] under a different numerical trust base. Conditional all-scale bounds, these finite certificates, and the separate infinite-filter model are distinct. Forty-four finite graph runs do not establish a circuit lower bound or a proof-checker verdict. No Lean Solution or official corpus comparator is executed by this package.

## Reproduce

From this directory, with Python 3.12 and the versions in `requirements-review.txt` available:

```sh
python -B code/reproduce.py --fetch-inputs
python -B code/reproduce.py --pdf --fetch-inputs --allow-official-bundle-download
```

The first command downloads four hash-pinned official metadata inputs only; it does not download papers. Tree path lists are included. The PDF command requires the Tectonic executable SHA-256 recorded in `code/reproduce.py`, Poppler, and the official tlextras-2022.0r0 bundle. Without the explicit bundle-download flag, it uses only the compatible local cache in `build/tectonic-cache`. The official URL and per-cache-object hashes are recorded; this is not a hash claim for an entire downloaded bundle tarball. No network or sandbox bypass is implemented. Build times are real UTC execution times; PDF bytes may change with build timestamps. Scientific JSON and vector figures are deterministic.

From the repository root, the existing site pipeline is:

```sh
python -B scripts/sync_evidence_bridges.py
python -B scripts/build_site.py
python -B scripts/check_navigation.py
```

Only explicit reviewed exports are copied to the existing site. The root repository's frozen publication verifier has eight preexisting checksum exceptions recorded in the audit; they are not silently suppressed. Neither the historical source nor any canonical paper PDF is overwritten. The archive manifest separates prospective evidence/code and manuscript deposits; no DOI, archive publication date, or venue agreement is invented.

Browser verification remains blocked by missing executables and the official download's HTTP 403 response. Static build/navigation and PDF visual checks pass; do not infer a desktop/phone browser pass. See `receipts/site-and-baseline.json`.
