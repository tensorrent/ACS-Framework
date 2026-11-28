"""Independent symbolic identities and numerical diagnostics; no formal-kernel claim."""
from pathlib import Path
from fractions import Fraction
import json,hashlib
import sympy as sp
import mpmath as mp
ROOT=Path(__file__).resolve().parents[1]
def audit():
 x=sp.symbols('x',positive=True);A,V,B,g=sp.symbols('A V B g',real=True)
 q=1-(1+x)*sp.log(1+1/x)/2+(x-1)*sp.log(1-1/x)/2
 h=A*x-V-x*(sp.log(x)-1-g)-sp.log(2*sp.pi)+q-B*sp.sqrt(x)
 expected=-1/x+1/(x*x*(x*x-1))+B/(4*x**sp.Rational(3,2))
 symbolic=sp.simplify(sp.diff(h,x,2)-expected)==0
 if not symbolic:raise ArithmeticError('independent second derivative')
 # Factor each integer independently, rather than generating prime powers by repeated multiplication.
 mp.mp.dps=90
 def Lambda(n):
  factors=sp.factorint(n)
  return mp.log(int(next(iter(factors)))) if len(factors)==1 else mp.mpf(0)
 weights={n:Lambda(n) for n in range(2,101)}
 points=sorted(set([mp.mpf(1)]+[mp.mpf(k)/8 for k in range(9,801)]))
 worst=mp.mpf(0);remainder_max=mp.mpf(0)
 for t in points:
  if t==1:continue
  ramp=sum(w*(t/n-1) for n,w in weights.items() if n<=t)
  # A separate series for Q when t>=2 avoids the cancellation in the closed expression.
  if t>=2:
   N=90;series=sum(t**(-2*k)/(2*k*(2*k+1)) for k in range(1,N+1))
   tail=t**(-2*N-2)/((2*N+2)*(2*N+3)*(1-t**-2))
   closed=1-(1+t)*mp.log(1+1/t)/2+(t-1)*mp.log(1-1/t)/2
   if not (series-mp.mpf('1e-80')<=closed<=series+tail+mp.mpf('1e-80')):raise ArithmeticError('Q series disagreement')
   remainder_max=max(remainder_max,tail)
  else:series=1-(1+t)*mp.log(1+1/t)/2+(t-1)*mp.log(1-1/t)/2
  value=(ramp-t*(mp.log(t)-1-mp.euler)-mp.log(2*mp.pi)+series)/mp.sqrt(t)
  bound=2+mp.euler-mp.log(4*mp.pi)
  if abs(value)>bound+mp.mpf('1e-70'):raise ArithmeticError('diagnostic sample outside proposed bound')
  worst=max(worst,abs(value)/bound)
 d=json.loads((ROOT/'receipts/rational-riesz.json').read_text());gaps=d['gaps']
 expected_powers=[n for n,w in weights.items() if w!=0];expected_edges=sorted(set(expected_powers+[100]))
 if [(z['a'],z['b']) for z in gaps]!=list(zip(expected_edges,expected_edges[1:])):raise ArithmeticError('certificate cover mismatch')
 if any(Fraction(z['H_upper'])>=0 or Fraction(z['K_lower'])<=0 for z in gaps+d['near_one_cells']):raise ArithmeticError('certificate sign')
 return {'symbolic_H_second_derivative_equal':True,'prime_power_cover_independently_factored':True,'sample_points':len(points)-1,'precision_decimal_digits':90,'Q_series_terms':90,'max_Q_series_tail':str(remainder_max),'max_sample_absF_over_B':str(worst),'scope':'Independent symbolic identity, exact cover/sign check and numerical samples. Samples alone do not prove a continuum bound.','input_receipt_sha256':hashlib.sha256((ROOT/'receipts/rational-riesz.json').read_bytes()).hexdigest()}
if __name__=='__main__':
 d=audit();(ROOT/'receipts/independent-audit.json').write_text(json.dumps(d,indent=2)+'\n');print(json.dumps(d,indent=2))
