"""Generate vector figures and CSVs only from reviewed receipts; no fitted curves."""
from pathlib import Path
import os,json,csv,hashlib
ROOT=Path(__file__).resolve().parents[1];os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'build/mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from fractions import Fraction
plt.rcParams.update({'font.size':9,'svg.hashsalt':'acs-reviewed-evidence-v1','pdf.fonttype':42})
def save(fig,name,caption,alt,inputs):
 out=ROOT/'figures';fig.tight_layout()
 fig.savefig(out/(name+'.pdf'),metadata={'CreationDate':None,'ModDate':None})
 fig.savefig(out/(name+'.svg'),metadata={'Date':None,'Description':alt});plt.close(fig)
 svg=out/(name+'.svg');svg.write_text('\n'.join(line.rstrip() for line in svg.read_text().splitlines())+'\n')
 return {'id':name,'caption':caption,'alt':alt,'pdf':name+'.pdf','svg':name+'.svg','csv':name+'.csv','inputs_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in inputs}}
def generate():
 out=ROOT/'figures';out.mkdir(exist_ok=True);entries=[]
 d=json.loads((ROOT/'receipts/rational-riesz.json').read_text());rows=[{'a':r['a'],'b':r['b'],'minus_H_upper':float(-Fraction(r['H_upper'])),'K_lower':float(Fraction(r['K_lower'])),'minus_H_upper_exact':str(-Fraction(r['H_upper'])),'K_lower_exact':r['K_lower']} for r in d['gaps']]
 with (out/'riesz-margins.csv').open('w',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n");wr.writeheader();wr.writerows(rows)
 fig,ax=plt.subplots(figsize=(6.4,3.2));xs=[(r['a']+r['b'])/2 for r in rows]
 ax.scatter(xs,[r['minus_H_upper'] for r in rows],label='Lower margin: −upper bound for H',marker='o',s=14,color='#1464a0')
 ax.scatter(xs,[r['K_lower'] for r in rows],label='Lower bound for K',marker='x',s=18,color='#a04b16')
 ax.axhline(0,color='black',linewidth=.6);ax.set(xlabel='Prime-power gap midpoint x (domain: 2 to 100)',ylabel='Unnormalized certified margin');ax.legend(fontsize=8);ax.grid(alpha=.2)
 entries.append(save(fig,'riesz-margins','Positive interval margins for all 35 prime-power gaps on [2,100]. Each marker summarizes an entire gap through concavity, not a sampled bound. The endpoint identity and separate near-one cover extend the rational certificate to [1,100].','Two positive margin series for 35 gaps: negative H upper bound and K lower bound; every value lies above zero. No values outside [2,100] are plotted.',['receipts/rational-riesz.json']))
 d=json.loads((ROOT/'receipts/dag-experiments.json').read_text());rows=[r for r in d['rows'] if (r['kind']=='grid' and r['n']==3 and r['seed']==0) or (r['kind']=='AP' and r['n']==48)]
 with (out/'reuse-counts.csv').open('w',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=['kind','n','scenario','nodes','hits','misses','value'],lineterminator="\n");wr.writeheader();wr.writerows({k:r[k] for k in wr.fieldnames} for r in rows)
 fig,axes=plt.subplots(1,2,figsize=(6.4,3.25))
 for ax,kind in zip(axes,['grid','AP']):
  rr=[r for r in rows if r['kind']==kind];xx=range(4)
  ax.bar(xx,[r['hits'] for r in rr],label='Reused nodes',color='#1464a0');ax.bar(xx,[r['misses'] for r in rr],bottom=[r['hits'] for r in rr],label='New evaluations',color='#e39c42')
  ax.set_xticks(list(xx),['Fresh','Warm','Entry\nchange','Schema\nchange']);ax.set_title('3 × 3 grid, q = 2' if kind=='grid' else 'Three-term AP count, N = 48');ax.set_ylabel('Reachable nodes (including leaves)');ax.grid(axis='y',alpha=.2)
 axes[0].legend(fontsize=7,loc='upper left',bbox_to_anchor=(0,1.27));fig.subplots_adjust(top=.77)
 entries.append(save(fig,'reuse-counts','Exact finite node counts from representative seed-zero grid and progression runs. Warm runs avoid arithmetic recomputation; metadata traversal remains. These counts are not wall-clock speedups or asymptotic lower bounds.','Two stacked bar charts: 487 grid nodes and 1703 progression nodes each. Fresh and schema-change runs recompute all nodes; warm runs reuse all; entry changes reuse 95 and 1441 nodes respectively.',['receipts/dag-experiments.json']))
 for row in entries:
  row['sha256']={ext:hashlib.sha256((out/(row['id']+'.'+ext)).read_bytes()).hexdigest() for ext in ['svg','pdf','csv']}
 (out/'manifest.json').write_text(json.dumps({'generator':'code/make_figures.py','figures':entries},indent=2)+'\n');return entries
if __name__=='__main__':generate()
