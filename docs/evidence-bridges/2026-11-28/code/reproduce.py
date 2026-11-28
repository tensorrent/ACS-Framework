"""Scoped reproduction entry point; no remote mutations or paper-body ingestion."""
from pathlib import Path
import argparse,subprocess,sys,os,json,hashlib,datetime,shutil
ROOT=Path(__file__).resolve().parents[1]
ENGINE_SHA='b95afa1ec8015359b735765e8801508c3e965f540cef5ed097a8609e095b77dc'
BUNDLE='https://data1.fullyjustified.net/tlextras-2022.0r0.tar'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--pdf',action='store_true');p.add_argument('--fetch-inputs',action='store_true');p.add_argument('--allow-official-bundle-download',action='store_true');a=p.parse_args();records=[]
 (ROOT/'receipts').mkdir(exist_ok=True);(ROOT/'build').mkdir(exist_ok=True)
 started=datetime.datetime.now(datetime.timezone.utc).isoformat()
 def run(name,cmd,env=None):
  r=subprocess.run(cmd,cwd=ROOT,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=ROOT/'receipts'/f'{name}.log';log.write_text(r.stdout);records.append({'target':name,'argv':[Path(cmd[0]).name]+cmd[1:],'exit':r.returncode,'log_sha256':sha(log)})
  if r.returncode:raise RuntimeError(name+' failed')
 if a.fetch_inputs:run('fetch-corpus',[sys.executable,'-B','code/fetch_corpus_inputs.py'])
 run('tests',[sys.executable,'-B','-m','unittest','discover','-s','tests','-v'])
 for name,script,args in [('corpus-index','corpus_index.py',[]),('rational-riesz','rational_riesz.py',['--output','receipts/rational-riesz.json']),('dag-experiments','run_experiments.py',[]),('independent-audit','independent_audit.py',[]),('figures','make_figures.py',[])]:run(name,[sys.executable,'-B','code/'+script]+args)
 if a.pdf:
  engine=Path(shutil.which('tectonic') or '')
  if not engine.is_file() or sha(engine)!=ENGINE_SHA:raise RuntimeError('pinned Tectonic executable unavailable')
  env=os.environ.copy();env['XDG_CACHE_HOME']=str(ROOT/'build/tectonic-cache');env['XDG_CONFIG_HOME']=str(ROOT/'build/tectonic-config');env.pop('SOURCE_DATE_EPOCH',None)
  cmd=[str(engine),'--bundle',BUNDLE,'--untrusted','--keep-logs','--outdir','build']
  if not a.allow_official_bundle_download:cmd+=['--only-cached']
  run('manuscript-build',cmd+['manuscript/evidence_bridges.tex'],env)
  run('pdfinfo',['pdfinfo','build/evidence_bridges.pdf']);run('pdftotext',['pdftotext','-layout','build/evidence_bridges.pdf','build/evidence_bridges.txt'])
  run('pdf-audit',[sys.executable,'-B','code/audit_pdf.py'])
  shutil.copy2(ROOT/'build/evidence_bridges.pdf',ROOT/'manuscript/evidence_bridges.pdf')
 inputs={str(f.relative_to(ROOT)):sha(f) for folder in ['code','tests','manuscript','acs-addenda'] for f in sorted((ROOT/folder).rglob('*')) if f.is_file() and f.suffix not in ['.pdf','.pyc'] and '__pycache__' not in str(f)}
 outputs={str(f.relative_to(ROOT)):sha(f) for folder in ['figures','corpus'] for f in sorted((ROOT/folder).rglob('*')) if f.is_file()}
 for p in ['receipts/rational-riesz.json','receipts/dag-experiments.json','receipts/independent-audit.json','manuscript/evidence_bridges.pdf']:
  if (ROOT/p).exists():outputs[p]=sha(ROOT/p)
 receipt={'started_utc':started,'finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_revision_at_run':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'source_tree_dirty':bool(subprocess.check_output(['git','status','--porcelain'],cwd=ROOT,text=True).strip()),'identity_note':'Input hashes bind the tested working files; HEAD alone is not the identity of uncommitted changes.','input_sha256':inputs,'output_sha256':outputs,'runs':records,'engine_sha256':ENGINE_SHA if a.pdf else None,'bundle_url':BUNDLE if a.pdf else None,'python':sys.version,'proof_checker_verdict':'not_run','remote_mutations':0}
 (ROOT/'receipts/reproduction.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps({'targets':len(records),'exit_zero':True,'pdf':outputs.get('manuscript/evidence_bridges.pdf')},indent=2))
if __name__=='__main__':main()
