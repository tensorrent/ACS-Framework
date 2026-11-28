import sys,unittest
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'code'))
import rational_riesz as r
class RieszTests(unittest.TestCase):
 def test_full_cover(self):
  d=r.certify();self.assertEqual(d['domain'],[1,100]);self.assertEqual(d['near_one_interval_cells'],128);self.assertEqual(d['prime_power_gaps'],35)
  self.assertEqual(d['gaps'][0]['a'],2);self.assertEqual(d['gaps'][-1]['b'],100)
  self.assertTrue(all(a['b']==b['a'] for a,b in zip(d['gaps'],d['gaps'][1:])))
  self.assertTrue(all(F(x['H_upper'])<0<F(x['K_lower']) for x in d['gaps']+d['near_one_cells']))
 def test_missing_prime_power_fails(self):
  with self.assertRaises(ArithmeticError):r.certify(100,omit_four=True)
 def test_outward_rounding(self):
  x=F(1,3);y=r.I(x);self.assertLessEqual(y.a,x);self.assertGreaterEqual(y.b,x)
  with self.assertRaises(ValueError):r.I(1)/r.I(-1,1)
  with self.assertRaises(ValueError):r.logpoint(0)
 def test_independent_numeric_diagnostics(self):
  import mpmath as mp
  mp.mp.dps=90
  def inside(i,x):
   self.assertLessEqual(mp.mpf(i.a.numerator)/i.a.denominator,x);self.assertGreaterEqual(mp.mpf(i.b.numerator)/i.b.denominator,x)
  for x in [F(1,1000),F(1),F(65,64),F(2),F(99),F(10000)]:
   q=mp.mpf(x.numerator)/x.denominator;inside(r.logpoint(x),mp.log(q));inside(r.sqrtpoint(x),mp.sqrt(q))
  inside(r.PI,mp.pi);inside(r.GAMMA,mp.euler);inside(r.B,2+mp.euler-mp.log(4*mp.pi))
  for x in [F(65,64),F(2),F(10),F(100)]:
   q=mp.mpf(x.numerator)/x.denominator;v=1-(1+q)*mp.log(1+1/q)/2+(q-1)*mp.log(1-1/q)/2;inside(r.Q(x),v)
if __name__=='__main__':unittest.main()
