#!/usr/bin/env python3
"""Use the active release record, leaving the September verifier and record frozen."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
import verify_publication as historic

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--integrity-only',action='store_true')
    parser.add_argument('--release',help='Override the active release (this checkout’s bytes are used)')
    args=parser.parse_args()
    root=historic.ROOT
    output=root/'docs/publication'
    pointer=output/'current.txt'
    release=args.release or (pointer.read_text().strip() if pointer.is_file() else '2026-09-24')
    if not re.fullmatch(r'20[0-9]{2}-[0-9]{2}-[0-9]{2}',release):
        raise SystemExit('Invalid publication selector')
    record=output/release
    if release!='2026-09-24':
        base=output/'2026-09-24'
        manifest=json.loads((record/'publication-manifest.json').read_text())
        frozen=base/'publication-manifest.json'
        if manifest.get('release')!=release or manifest.get('supersedes')!={'release':'2026-09-24','manifest':'docs/publication/2026-09-24/publication-manifest.json','manifest_sha256':historic.digest(frozen)}:
            raise SystemExit('Current record misidentifies its frozen predecessor')
        for name in ('amendments.json','receipt-relocations.json'):
            if (record/name).read_bytes()!=(base/name).read_bytes():
                raise SystemExit('Historical support record drift: '+name)
    historic.RECORD=record
    if not historic.verify():return 1
    if not args.integrity_only:
        subprocess.run([sys.executable,str(root/'code/publication_20260924/verify_science.py')],cwd=root,check=True)
    return 0

if __name__=='__main__':
    raise SystemExit(main())
