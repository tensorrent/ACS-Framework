"""Deterministic metadata-only index. Attributable metadata only; see RIGHTS.md."""
from pathlib import Path,PurePosixPath
import argparse,bisect,csv,hashlib,json,re
import yaml
PINS={'historical':'4eaee87548250b2682affda7d05d947c05554bae','current':'3344da59991ed94f9ba711217b29c1d760badfa6'}
ROOT=Path(__file__).resolve().parents[1]
SOURCE_DIR=ROOT/'build/upstream-metadata'
def sha(data):return hashlib.sha256(data).hexdigest()
def canonical(path):
    if not path.startswith('preprints/') or not path.endswith('.pdf') or '..' in PurePosixPath(path).parts:raise ValueError('invalid manuscript path')
    return path

def parse_map(text):
    headings=[(m.start(),m.group(1),m.group(2)) for m in re.finditer(r'\*\*(\d{3})\.\s+(.*?)\*\*',text)]
    positions=[p for p,_,_ in headings];rows={}
    for m in re.finditer(r'\]\(preprints/',text):
        start=m.start()+2;i=start;depth=1
        while i<len(text) and depth:
            if text[i]=='(':depth+=1
            elif text[i]==')':depth-=1
            i+=1
        if depth:raise ValueError('unbalanced link')
        path=text[start:i-1]
        if not path.endswith('.pdf'):continue
        canonical(path);h=bisect.bisect_right(positions,m.start())-1
        if h<0:raise ValueError('manuscript before family')
        _,family,title=headings[h];labelstart=text.rfind('[',0,m.start());label=text[labelstart+1:m.start()]
        row=rows.setdefault(path,{'path':path,'aliases':[],'family_ids':[],'map_lines':[]})
        if label not in row['aliases']:row['aliases'].append(label)
        if family not in row['family_ids']:row['family_ids'].append(family)
        row['map_lines'].append(text.count('\n',0,m.start())+1)
    return {'families':[{'id':n,'description':t,'map_line':text.count('\n',0,p)+1} for p,n,t in headings],'manuscripts':rows}

def make_index(source_dir):
    maps={k:parse_map((source_dir/f'CONTENTS-{k}.md').read_text()) for k in PINS}
    trees={k:set(json.loads((source_dir/f'pdf-tree-{k}.json').read_text())) for k in PINS}
    catalogs={k:yaml.safe_load((source_dir/f'formalization-{k}.yaml').read_text()) for k in PINS}
    reviews=json.loads((ROOT/'acs-addenda/corpus-crosswalk.json').read_text())
    allpaths=set().union(*trees.values(),*(set(v['manuscripts']) for v in maps.values()))
    catalog_by={k:{} for k in PINS}
    for k,c in catalogs.items():
        for source in c['sources']:
            path=canonical(source['id'].removeprefix('../'));catalog_by[k].setdefault(path,[]).append(source)
            allpaths.add(path)
    rows=[]
    for path in sorted(allpaths):
        versions={}
        for k in PINS:
            mapped=maps[k]['manuscripts'].get(path)
            versions[k]={'in_pdf_tree':path in trees[k],'mapped':mapped is not None,'map_metadata':mapped,'catalog_sources':catalog_by[k].get(path,[]),'proof_verdict':'not_run','url':f'https://github.com/openai/math/blob/{PINS[k]}/{path}'}
        familyids=set((versions['current']['map_metadata'] or {}).get('family_ids',[]))
        matched=[r for r in reviews if r['family_id'] in familyids]
        rows.append({'id':sha(path.encode()),'path':path,'versions':versions,'acs_review':{'status':'reviewed_family_scope' if matched else 'unreviewed','crosswalk':matched},'aiso_gate':{'eligible_for_automatic_import':False,'required':['named access authorization','artifact hash and schema binding','explicit statement mapping','independent checker verdict before proof claims']}})
    summary={}
    for k in PINS:
        mapped=set(maps[k]['manuscripts']);tree=trees[k]
        if mapped-tree:raise ValueError(f'mapped PDFs absent from tree: {k}')
        summary[k]={'commit':PINS[k],'mapped_manuscripts':len(mapped),'family_headings':len(maps[k]['families']),'distinct_family_ids':len({x['id'] for x in maps[k]['families']}),'pdf_tree_files':len(tree),'unmapped_pdf_tree_files':len(tree-mapped),'catalog_sources':len(catalogs[k]['sources']),'catalog_main_result_declarations':len(catalogs[k]['status']['main_results']),'catalog_review_status':catalogs[k]['review']['status'],'locally_verified_proofs':0}
    h=set(maps['historical']['manuscripts']);c=set(maps['current']['manuscripts'])
    result={'schema':'acs-reviewed-corpus-index-v2','scope':'Metadata inventory, not proof verification; labels and abstracts are upstream assertions.','summary':summary,'source_hashes':{p.name:sha(p.read_bytes()) for p in sorted(source_dir.iterdir()) if p.name in ['CONTENTS-historical.md','CONTENTS-current.md','formalization-historical.yaml','formalization-current.yaml','pdf-tree-historical.json','pdf-tree-current.json']},'map_change':{'added_exact_paths':sorted(c-h),'removed_exact_paths':sorted(h-c),'retained_exact_paths':len(c&h),'interpretation':'Exact path identity only. Distinct paths are not automatically semantic revisions or aliases.'},'families':{k:v['families'] for k,v in maps.items()},'catalogs':catalogs,'manuscripts':rows}
    withdrawals=json.loads((ROOT/'corpus/withdrawals.json').read_text())
    for row in result['manuscripts']:
        row['editorial_status']=withdrawals.get(row['path'], {'status':'not_flagged_in_review','scope':'No inference of validity or completeness of editorial review'})
        for version in row['versions'].values():
            version['catalog_sources']=[{'id':x['id'],'title':x['title']} for x in version['catalog_sources']]
    result.pop('catalogs')
    result.pop('families')
    result['input_sources']=json.loads((ROOT/'corpus/input-sources.json').read_text())
    return result


def write_index(out):
    out.mkdir(parents=True,exist_ok=True);data=make_index(SOURCE_DIR)
    (out/'index.json').write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
    with (out/'index.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator="\n");w.writerow(['id','path','current_mapped','current_pdf_tree','current_families','current_catalog_source','acs_review','editorial_status','proof_verdict','pinned_url'])
        for r in data['manuscripts']:
            v=r['versions']['current'];w.writerow([r['id'],r['path'],v['mapped'],v['in_pdf_tree'],','.join((v['map_metadata'] or {}).get('family_ids',[])),bool(v['catalog_sources']),r['acs_review']['status'],r['editorial_status']['status'],v['proof_verdict'],v['url']])
    (out/'summary.json').write_text(json.dumps(data['summary'],indent=2)+'\n');return data
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'corpus');a=p.parse_args();d=write_index(a.output);print(json.dumps(d['summary'],indent=2))
