"""Reviewed PDF structural and reference checks; visual review is separately recorded."""
from pathlib import Path
import json,hashlib,re
from pypdf import PdfReader
w=Path(__file__).resolve().parents[1];pdf=w/'build/evidence_bridges.pdf';reader=PdfReader(pdf);log=(w/'build/evidence_bridges.log').read_text();src=(w/'manuscript/evidence_bridges.tex').read_text()
cited=set(x for g in re.findall(r'\\cite\{([^}]+)\}',src) for x in g.split(','));bib=set(re.findall(r'\\bibitem\{([^}]+)\}',src));refs=set(re.findall(r'\\ref\{([^}]+)\}',src));labels=set(re.findall(r'\\label\{([^}]+)\}',src))
if cited-bib or refs-labels:raise ValueError('unresolved source reference')
text='\n'.join(p.extract_text() for p in reader.pages)
if '??' in text or not all('REVIEWDRAFT' in re.sub(r'\s+','',p.extract_text()) for p in reader.pages):raise ValueError('PDF text or header check')
bad=[s for s in ['Font Warning','Missing character','Overfull \\hbox','undefined references','Undefined control sequence'] if s in log]
if bad:raise ValueError(bad)
checks={'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'source_sha256':hashlib.sha256((w/'manuscript/evidence_bridges.tex').read_bytes()).hexdigest(),'pages':len(reader.pages),'extracted_characters':len(text),'citation_keys':len(cited),'bibliography_items':len(bib),'unresolved_citations':sorted(cited-bib),'unresolved_cross_references':sorted(refs-labels),'font_missing_overfull_errors':bad,'underfull_warnings':log.count('Underfull \\hbox'),'render_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((w/'build/final-render').glob('page-*.png'))}}
(w/'receipts/pdf-quality.json').write_text(json.dumps(checks,indent=2)+'\n');print({k:v for k,v in checks.items() if k!='render_sha256'})
cache=w/'build/tectonic-cache';(w/'receipts/tectonic-cache-sha256.json').write_text(json.dumps({str(p.relative_to(cache)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(cache.rglob('*')) if p.is_file()},indent=2)+'\n')
