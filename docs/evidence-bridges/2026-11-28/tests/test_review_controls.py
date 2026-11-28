from pathlib import Path
from fractions import Fraction
import sys,unittest,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'code'))
import rational_riesz as r
from dag_reuse import Graph,ContractError
import corpus_index as c
class ReviewControls(unittest.TestCase):
 def test_invalid_window(self):
  for n in [True,False,-1,0,1,2.5]:
   with self.assertRaises(ValueError):r.certify(n)
 def test_reversed_subgrid_interval(self):
  with self.assertRaises(ValueError):r.I(Fraction(1,3)+Fraction(1,2**150),Fraction(1,3))
 def test_nonintegral_leaf(self):
  for v in [1.5,'3',True]:
   with self.assertRaises(ContractError):Graph().leaf('test',v)
 def test_withdrawal_scope(self):
  d=c.make_index(c.SOURCE_DIR);rows=[r for r in d['manuscripts'] if r['editorial_status']['status']=='withdrawn'];self.assertEqual(len(rows),3)
  self.assertTrue(all(r['editorial_status']['withdrawal_date_as_stated']=='2026-10-06' for r in rows))
 def test_no_vendor_text_in_index(self):
  d=c.make_index(c.SOURCE_DIR);self.assertNotIn('catalogs',d);self.assertNotIn('families',d)
 def test_table_matches_recorded_runs(self):
  import re
  root=Path(__file__).resolve().parents[1];d=json.loads((root/'receipts/dag-experiments.json').read_text())
  rows=[r for r in d['rows'] if (r['kind']=='grid' and r['seed']==0) or (r['kind']=='AP' and r['n']==48)]
  source=(root/'manuscript/evidence_bridges.tex').read_text();table=source.split('begin{tabular}',1)[1].split('end{tabular}',1)[0]
  actual=[tuple(map(int,x)) for x in re.findall(r'&(\d+)&(\d+)&(\d+)',table)]
  self.assertEqual(actual,[(r['nodes'],r['hits'],r['misses']) for r in rows])
 def test_figures_preserve_exact_margins(self):
  import csv
  root=Path(__file__).resolve().parents[1];gaps=json.loads((root/'receipts/rational-riesz.json').read_text())['gaps']
  rows=list(csv.DictReader((root/'figures/riesz-margins.csv').read_text().splitlines()))
  self.assertEqual(len(rows),len(gaps))
  for a,b in zip(rows,gaps):
   self.assertEqual(Fraction(a['minus_H_upper_exact']),-Fraction(b['H_upper']));self.assertEqual(Fraction(a['K_lower_exact']),Fraction(b['K_lower']))
 def test_claim_evidence_exists(self):
  root=Path(__file__).resolve().parents[1]
  for claim in json.loads((root/'audit/claims.json').read_text()):
   for path in claim['evidence']:self.assertTrue((root/path).is_file(),path)
if __name__=='__main__':unittest.main()
