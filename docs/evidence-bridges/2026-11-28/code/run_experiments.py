"""Bounded reproducible experiments, never a theorem-checker verdict."""
import json,copy,hashlib
from pathlib import Path
from dag_reuse import contract,tables,enumerate_state_sum,ap_dag,ap_direct
ROOT=Path(__file__).resolve().parents[1]
def experiments():
 rows=[]
 for n in (2,3):
  for seed in (0,1,7,19):
   data=tables(n,seed);cache={}
   for scenario in ('fresh','warm','overlap','changed-schema'):
    if scenario=='overlap':data=copy.deepcopy(data);key=next(iter(data[0]));data[0][key]+=1
    schema='ordered-binary-edge-tables-v2' if scenario=='changed-schema' else 'ordered-binary-edge-tables-v1'
    g,r=contract(n,data,schema=schema);value,stats=g.evaluate(r,cache);oracle=enumerate_state_sum(n,data)
    if value!=oracle:raise ArithmeticError('independent grid oracle mismatch')
    rows.append(dict(kind='grid',n=n,seed=seed,scenario=scenario,value=value,value_sha256=hashlib.sha256(str(value).encode()).hexdigest(),oracle='direct exhaustive edge labels',oracle_equal=True,**stats))
 for n in (12,24,48):
  bits=[int((i*i+3*i+1)%7<4) for i in range(n)];cache={}
  for scenario in ('fresh','warm','overlap','changed-schema'):
   if scenario=='overlap':bits=bits.copy();bits[n//2]^=1
   g,r=ap_dag(bits,schema='integer-AP-positive-step-v2' if scenario=='changed-schema' else 'integer-AP-positive-step-v1');value,stats=g.evaluate(r,cache)
   if value!=ap_direct(bits):raise ArithmeticError('independent AP oracle mismatch')
   rows.append(dict(kind='AP',n=n,scenario=scenario,value=value,oracle='independent combinations',oracle_equal=True,**stats))
 return {'scope':'Finite exact numeric evaluation, not proof verification or asymptotic complexity','grid_edge_alphabet':2,'rows':rows}
if __name__=='__main__':
 d=experiments();(ROOT/'receipts/dag-experiments.json').write_text(json.dumps(d,indent=2)+'\n')
 for r in d['rows']:
  if r.get('seed',0)==0:print(r['kind'],r['n'],r['scenario'],r['nodes'],r['hits'],r['misses'],r['value'])
