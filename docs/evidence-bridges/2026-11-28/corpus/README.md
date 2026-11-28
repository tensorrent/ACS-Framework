# Versioned metadata index

This is metadata navigation, not corpus ingestion or proof verification. `index.json` and `index.csv` preserve 788 distinct PDF paths across two pinned official trees, their map membership, exact-path aliases, family IDs, catalog-source membership, editorial notices and immutable URLs. No vendor manuscript body or Lean proof is included.

| Measure | Historical 4eaee875 | Later 3344da59 |
|---|---:|---:|
| Mapped paths | 721 | 730 |
| Family IDs | 373 | 375 |
| PDF tree files | 778 | 788 |
| Catalog source entries | 176 | 186 |
| Main-result declarations | 208 | 225 |
| Local proof passes | 0 | 0 |

The later pin was still upstream main when checked on 28 November 2026. A tree file is not necessarily a live research paper: three explicit withdrawal notices are recorded. Their notice date is 6 October; the history entry is dated 7 October. Archived pre-withdrawal URLs remain distinct from the notice PDFs. A withdrawal does not establish falsity of the mathematical statement. Other entries are `not_flagged_in_review`, not certified valid. The number 751 is not reproduced by these map or tree definitions.

Four family-scope crosswalks cover 20 mapped entries; this does not mean every associated manuscript was read. Other entries are unreviewed. Different paths are not automatically semantic revisions. No automatic evidence ingestion is enabled.

To regenerate, run `python -B code/fetch_corpus_inputs.py` for explicit downloads of four hash-pinned official metadata files, then `python -B code/corpus_index.py`. The downloader fetches no paper bodies. Source metadata stays in ignored `build/upstream-metadata`; tree-path inventories are included here. The offline index generator reads those inputs. Attribution and third-party terms are in `../THIRD-PARTY-NOTICES.md`.
