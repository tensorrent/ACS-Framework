"""Explicit opt-in download of four pinned official metadata files; no paper bodies."""
from pathlib import Path
import json,hashlib,urllib.request,shutil
ROOT=Path(__file__).resolve().parents[1]
def fetch():
 dst=ROOT/'build/upstream-metadata';dst.mkdir(parents=True,exist_ok=True)
 for row in json.loads((ROOT/'corpus/input-sources.json').read_text()):
  target=dst/row['file']
  data=target.read_bytes() if target.exists() else urllib.request.urlopen(row['url'],timeout=60).read()
  if hashlib.sha256(data).hexdigest()!=row['sha256']:raise ValueError('pinned input hash mismatch: '+row['file'])
  target.write_bytes(data)
 for p in (ROOT/'corpus/trees').glob('*.json'):shutil.copy2(p,dst/p.name)
if __name__=='__main__':fetch()
