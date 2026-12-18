# December 17 publication reconciliation

This record reconciles the ten-byte-integrity findings in the
[Monolithic Zoo audit](https://github.com/enuminous/ACS-Framework-Audit/blob/main/docs/audits/2026-12-17-monolithic-zoo-audit.md)
against the audited ACS snapshot `76c744d94ceaad6e840b38ed6bcb2b069982bd58`.

The [September manifest](../2026-09-24/publication-manifest.json) remains
unchanged. To verify that historical record against its published bytes,
check out the [September release commit](https://github.com/tensorrent/ACS-Framework/commit/b75cf44fd1b18ceabce89758d2ae4b26f1606686).
The current checker is `python scripts/verify_active_publication.py`.
It verifies the selected record, then runs the historically scoped science
driver; archived numerical evidence is hash-checked, not rerun.

See the [file reconciliation](reconciled-files.json), [citation changes](citation-repairs.json),
and [active manifest](publication-manifest.json). No scientific claims are
amended by this reconciliation.
