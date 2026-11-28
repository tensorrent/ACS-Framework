import sys,unittest,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'code'))
import corpus_index as c
class CorpusTests(unittest.TestCase):
 def test_balanced_inline_and_alias(self):
  s='x **007. CAT geometry.**\n[A](preprints/CAT(0)/a.pdf) [Alias](preprints/CAT(0)/a.pdf)\n**008. B.** [B](preprints/B/b.pdf)'
  d=c.parse_map(s);self.assertEqual(len(d['manuscripts']),2);self.assertEqual(d['manuscripts']['preprints/CAT(0)/a.pdf']['aliases'],['A','Alias']);self.assertEqual(d['manuscripts']['preprints/B/b.pdf']['family_ids'],['008'])
 def test_reject_unbalanced_and_traversal(self):
  with self.assertRaises(ValueError):c.parse_map('**001. A.** [A](preprints/CAT(0/a.pdf)')
  with self.assertRaises(ValueError):c.canonical('preprints/../a.pdf')
 def test_complete_counts_and_scope(self):
  d=c.make_index(c.SOURCE_DIR)
  for k,m,f,p in [('historical',721,373,778),('current',730,375,788)]:
   s=d['summary'][k];self.assertEqual((s['mapped_manuscripts'],s['family_headings'],s['pdf_tree_files']),(m,f,p));self.assertEqual(s['locally_verified_proofs'],0)
  self.assertTrue(all(v['proof_verdict']=='not_run' for r in d['manuscripts'] for v in r['versions'].values()));self.assertTrue(all(not r['aiso_gate']['eligible_for_automatic_import'] for r in d['manuscripts']))
  self.assertEqual(len(d['manuscripts']),len({r['id'] for r in d['manuscripts']}));self.assertTrue(any(r['acs_review']['status']=='unreviewed' for r in d['manuscripts']))
 def test_determinism(self):
  a=c.make_index(c.SOURCE_DIR);b=c.make_index(c.SOURCE_DIR);self.assertEqual(c.sha(json.dumps(a).encode()),c.sha(json.dumps(b).encode()))
if __name__=='__main__':unittest.main()
