"""Private review tests; see INTERIM-NOTICE.txt."""
import unittest,copy,hashlib,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'code'))
from dag_reuse import Graph,ContractError,tables,contract,enumerate_state_sum,ap_dag,ap_direct

class ReuseTests(unittest.TestCase):
    def test_exact_grids(self):
        for n in [2,3]:
            for seed in [0,1,7,19]:
                d=tables(n,seed);g,k=contract(n,d);v,r=g.evaluate(k,{})
                self.assertEqual(v,enumerate_state_sum(n,d));self.assertEqual(r['misses'],r['nodes'])
    def test_warm_overlap_and_schema(self):
        d=tables(3,3);g,k=contract(3,d);cache={};v,r=g.evaluate(k,cache)
        self.assertEqual(g.evaluate(k,cache)[1]['misses'],0)
        d2=copy.deepcopy(d);d2[0][(0,0)]+=1;h,l=contract(3,d2);w,s=h.evaluate(l,cache)
        self.assertEqual(w,enumerate_state_sum(3,d2));self.assertGreater(s['hits'],0);self.assertGreater(s['misses'],0)
        self.assertNotEqual(v,w)
        h,l=contract(3,d2,schema='different-axis-contract-v2');w,s=h.evaluate(l,cache)
        self.assertEqual(s['hits'],0);self.assertEqual(w,enumerate_state_sum(3,d2))
    def test_arithmetic_and_elimination_order(self):
        d=tables(3,9);g,k=contract(3,d);cache={};v,_=g.evaluate(k,cache)
        g,k=contract(3,d,arithmetic='mod-101-v1');w,r=g.evaluate(k,cache)
        self.assertEqual(v%101,w);self.assertEqual(r['hits'],0)
        g,k=contract(3,d,reverse=True);w,r=g.evaluate(k,{})
        self.assertEqual(w,v)
    def test_corrupt_cache(self):
        g=Graph();k=g.leaf('a',3);cache={};g.evaluate(k,cache);cache[k]['value']=4
        self.assertRaises(ContractError,g.evaluate,k,cache)
    def test_rehashed_poison_is_not_proof(self):
        g=Graph();k=g.leaf('a',3);cache={};g.evaluate(k,cache)
        cache[k]['value']=4;cache[k]['value_hash']=hashlib.sha256(b'4').hexdigest()
        self.assertEqual(g.evaluate(k,cache)[0],4)
        self.assertNotEqual(g.evaluate(k,cache)[0],g.evaluate(k,{})[0])
    def test_reject_evidence_promotion(self):
        self.assertRaises(ContractError,Graph,generation='kernel-verified')
    def test_same_value_is_not_same_contract(self):
        g=Graph();a=g.leaf('A',2);b=g.leaf('B',2);self.assertNotEqual(a,b)
    def test_descriptor_collision(self):
        g=Graph();k=g.leaf('a',3);cache={};g.evaluate(k,cache);cache[k]['descriptor']='wrong'
        self.assertRaises(ContractError,g.evaluate,k,cache)
    def test_ap_counts(self):
        for n in [12,24,48]:
            bits=[int((i*i+3*i+1)%7<4) for i in range(n)];g,k=ap_dag(bits);cache={};v,_=g.evaluate(k,cache)
            self.assertEqual(v,ap_direct(bits));bits[n//2]^=1;g,k=ap_dag(bits);w,r=g.evaluate(k,cache)
            self.assertEqual(w,ap_direct(bits));self.assertGreater(r['hits'],0);self.assertGreater(r['misses'],0)

if __name__=='__main__':unittest.main()
