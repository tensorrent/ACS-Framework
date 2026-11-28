"""Sync/check the reviewed evidence assets against the existing site data pipeline."""
from pathlib import Path
import argparse,json,hashlib,shutil
ROOT=Path(__file__).resolve().parents[1];DOC=ROOT/'docs/evidence-bridges/2026-11-28';SITE=ROOT/'site'
def sync(check=False):
 figures=json.loads((DOC/'figures/manifest.json').read_text())['figures'];outputs={};cards=[]
 for f in figures:
  for ext in ['svg','csv']:
   source=DOC/'figures'/(f['id']+'.'+ext);target=SITE/'assets/evidence-bridges'/source.name;outputs[target]=source.read_bytes()
  cards.append({'id':f['id'],'caption':f['caption'],'alt':f['alt'],'figure':'assets/evidence-bridges/'+f['svg'],'data':'assets/evidence-bridges/'+f['csv']})
 rel='docs/evidence-bridges/2026-11-28/'
 data={'schema_version':1,'review_date':'2026-11-28','first_publication_date':None,'status':'Reviewed research draft; not submitted','title':'Centered Riesz bounds and finite computation reuse','summary':'A rational interval certificate, exact finite reuse controls, and a versioned metadata index. No proof-checker pass or asymptotic lower bound is claimed.','pdf':rel+'manuscript/evidence_bridges.pdf','tex':rel+'manuscript/evidence_bridges.tex','index':rel+'corpus/index.json','audit':rel+'audit/REVIEW-REPORT.md','rights':rel+'RIGHTS.md','provenance':rel+'audit/provenance.json','figures':cards,'files':[rel+p for p in ['.gitignore', 'CITATION.cff', 'OPENAI-APACHE-2.0.txt', 'README.md', 'RIGHTS.md', 'THIRD-PARTY-NOTICES.md', 'acs-addenda/README.md', 'acs-addenda/corpus-crosswalk.json', 'acs-addenda/reuse-addendum.md', 'acs-addenda/riesz-addendum.md', 'audit/ARCHIVE-DRAFT.md', 'audit/CHANGELOG.md', 'audit/IEEE-GUIDANCE.md', 'audit/RELATED-WORK.md', 'audit/REVIEW-REPORT.md', 'audit/claims.json', 'audit/provenance.json', 'audit/source-traceability.json', 'code/audit_pdf.py', 'code/corpus_index.py', 'code/dag_reuse.py', 'code/fetch_corpus_inputs.py', 'code/independent_audit.py', 'code/make_figures.py', 'code/rational_riesz.py', 'code/reproduce.py', 'code/run_experiments.py', 'corpus/README.md', 'corpus/index.csv', 'corpus/index.json', 'corpus/input-sources.json', 'corpus/summary.json', 'corpus/trees/pdf-tree-current.json', 'corpus/trees/pdf-tree-historical.json', 'corpus/withdrawals.json', 'figures/manifest.json', 'figures/reuse-counts.csv', 'figures/reuse-counts.pdf', 'figures/reuse-counts.svg', 'figures/riesz-margins.csv', 'figures/riesz-margins.pdf', 'figures/riesz-margins.svg', 'manuscript/evidence_bridges.pdf', 'manuscript/evidence_bridges.tex', 'receipts/browser-verification.json', 'receipts/corpus-index.log', 'receipts/dag-experiments.json', 'receipts/dag-experiments.log', 'receipts/figures.log', 'receipts/historical-riesz-rerun.json', 'receipts/historical-riesz-rerun.log', 'receipts/independent-audit.json', 'receipts/independent-audit.log', 'receipts/manuscript-build.log', 'receipts/pdf-audit.log', 'receipts/pdf-quality.json', 'receipts/pdfinfo.log', 'receipts/pdftotext.log', 'receipts/rational-riesz.json', 'receipts/rational-riesz.log', 'receipts/reproduction.json', 'receipts/site-and-baseline.json', 'receipts/tectonic-cache-sha256.json', 'receipts/tests.log', 'receipts/visual-review.json', 'release-metadata.json', 'requirements-review.txt', 'tests/test_corpus_index.py', 'tests/test_dag_reuse.py', 'tests/test_rational_riesz.py', 'tests/test_review_controls.py']]}
 outputs[SITE/'data/evidence-bridges.json']=(json.dumps(data,indent=2)+'\n').encode()
 manifest=json.loads((SITE/'assets/manifest.json').read_text());manifest['assets']=[x for x in manifest['assets'] if not x['id'].startswith('reviewed-evidence-')]
 for f in figures:
  manifest['assets'].append({'id':'reviewed-evidence-'+f['id'],'output':'evidence-bridges/'+f['svg'],'generator':'../docs/evidence-bridges/2026-11-28/code/make_figures.py','sha256':f['sha256']['svg']})
 outputs[SITE/'assets/manifest.json']=(json.dumps(manifest,indent=2)+'\n').encode()
 failures=[]
 for p,data in outputs.items():
  if check:
   if not p.exists() or p.read_bytes()!=data:failures.append(str(p.relative_to(ROOT)))
  else:p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
 if failures:raise ValueError('Stale reviewed site assets: '+', '.join(failures))
 return len(outputs)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args();print(json.dumps({'checked' if a.check else 'generated':sync(a.check)}))
