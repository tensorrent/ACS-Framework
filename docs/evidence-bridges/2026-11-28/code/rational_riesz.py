"""Reviewed research code: rational enclosures for a finite ACS Riesz window.
No zero table, RH premise, floating point, or mpmath in the certificate path.
See RIGHTS.md. Exact arithmetic is Python Fraction/integer arithmetic.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
import json

class I:
    def __init__(self,a,b=None):
        if F(a)>F(a if b is None else b):raise ValueError("reversed input interval")
        scale=2**96
        lo=F(a)*scale;hi=F(a if b is None else b)*scale
        self.a=F(lo.numerator//lo.denominator,scale)
        self.b=F(-((-hi.numerator)//hi.denominator),scale)
        if self.a>self.b:raise ValueError('reversed interval')
    def __add__(self,o):
        o=box(o);return I(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return I(-self.b,-self.a)
    def __sub__(self,o):return self+-box(o)
    def __rsub__(self,o):return box(o)+-self
    def __mul__(self,o):
        o=box(o);v=[self.a*o.a,self.a*o.b,self.b*o.a,self.b*o.b];return I(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=box(o)
        if o.a<=0<=o.b:raise ValueError('division through zero')
        return self*I(1/o.b,1/o.a)
    def __rtruediv__(self,o):return box(o)/self

def box(x):return x if isinstance(x,I) else I(x)

@lru_cache(None)
def logpoint(x):
    x=F(x)
    if x<=0:raise ValueError('log domain')
    k=0;y=x
    while y>2:y/=2;k+=1
    while y<1:y*=2;k-=1
    def reduced(q):
        t=(q-1)/(q+1);t2=t*t;term=t;s=F(0);N=24
        for j in range(N):s+=2*term/(2*j+1);term*=t2
        err=2*abs(term)/((2*N+1)*(1-t2))
        return I(s-err,s+err)
    return reduced(y)+k*reduced(F(2))

def log(x):x=box(x);return I(logpoint(x.a).a,logpoint(x.b).b)

def sqrtpoint(x):
    x=F(x)
    if x<0:raise ValueError('sqrt domain')
    S=2**70;n=isqrt(x.numerator*S*S//x.denominator)
    return I(F(n,S),F(n+1,S))

def sqrt(x):x=box(x);return I(sqrtpoint(x.a).a,sqrtpoint(x.b).b)

def arctan_recip(n,N=24):
    z=F(1,n);s=sum(((-1)**j*z**(2*j+1)/F(2*j+1) for j in range(N)),F(0));nextterm=(-1)**N*z**(2*N+1)/F(2*N+1)
    return I(min(s,s+nextterm),max(s,s+nextterm))

PI=16*arctan_recip(5)-4*arctan_recip(239)
n=64
# Real positive digamma expansion with remainder bounded by the first omitted term.
G0=I(sum((F(1,j) for j in range(1,n+1)),F(0)))-log(n)-F(1,2*n)+F(1,12*n*n)-F(1,120*n**4)
GAMMA=I(G0.a,G0.b+F(1,252*n**6))
B=2+GAMMA-log(4*PI)
L2PI=log(2*PI)

def Q(x):
    x=box(x)
    return 1-(1+x)*log(1+1/x)/2+(x-1)*log(1-1/x)/2

def values(x,A=I(0),V=I(0),omit_Q=False):
    x=box(x);rt=sqrt(x)
    C=A*x-V-x*(log(x)-1-GAMMA)-L2PI+(0 if omit_Q else Q(x))
    H=C-B*rt;K=C+B*rt
    D=A-log(x)+GAMMA+1/x-log((x+1)/(x-1))/2-B/(2*rt)
    return H,K,D

def primes_and_powers(N,omit_four=False):
    # Independent trial division rather than the historical bytearray sieve.
    out={}
    for p in range(2,N+1):
        if all(p%d for d in range(2,isqrt(p)+1)):
            k=p
            while k<=N:
                if not (omit_four and k==4):out[k]=log(p)
                k*=p
    return out

def certify(N=100,omit_four=False):
    if type(N) is not int or N<2:raise ValueError("N must be an integer at least 2")
    if not (B.a>0 and B.b<1):raise ArithmeticError('B range')
    delta=F(1,64);x=I(1,1+delta)
    # H(1)=0; for 1<x<=1+delta, H' <= 1+gamma - .5 log((2+delta)/delta)<0.
    derivative_upper=(1+GAMMA-log((2+delta)/delta)/2).b
    if derivative_upper>=0:raise ArithmeticError('near-one derivative')
    # y log(y/(1+y)) decreases from 0 for y>0; use its endpoint lower bound.
    Knear=-x*log(x)+x*(1+GAMMA)-L2PI+1-(1+x)*log(1+1/x)/2+I(delta*log(delta/(1+delta)).a,0)/2+B*sqrt(x)
    if Knear.a<=0:raise ArithmeticError('near-one lower bound')
    cells=128;start=1+delta;step=(2-start)/cells;near=[]
    for j in range(cells):
        a=start+j*step;b=a+step;H,K,_=values(I(a,b))
        if H.b>=0 or K.a<=0:raise ArithmeticError(('near-one cell',j,float(H.b),float(K.a)))
        near.append((H.b,K.a))
    powers=primes_and_powers(N,omit_four);endpoints=sorted(set(powers)|{N});A=I(0);V=I(0);gaps=[]
    for a,b in zip(endpoints,endpoints[1:]):
        A+=powers[a]/a;V+=powers[a]
        m=F(a+b,2);H,_,D=values(m,A,V)
        up=max((H+D*(a-m)).b,(H+D*(b-m)).b)
        low=min(values(a,A,V)[1].a,values(b,A,V)[1].a)
        if up>=0 or low<=0:raise ArithmeticError(('gap',a,b,float(up),float(low)))
        gaps.append(dict(a=a,b=b,H_upper=str(up),K_lower=str(low)))
    return dict(domain=[1,N],endpoint_one='F(0)=B exactly',near_one_delta=str(delta),near_one_H_derivative_upper=str(derivative_upper),near_one_K_lower=str(Knear.a),near_one_interval_cells=cells,prime_power_gaps=len(gaps),B=[str(B.a),str(B.b)],gamma=[str(GAMMA.a),str(GAMMA.b)],log_terms=24,interval_outward_grid=2**96,sqrt_scale=2**70,gamma_EM_n=64,gaps=gaps,near_one_cells=[dict(H_upper=str(h),K_lower=str(k)) for h,k in near])

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--output',required=True);a=p.parse_args()
    result=certify();result['negative_controls']={}
    try:certify(100,omit_four=True)
    except ArithmeticError as e:result['negative_controls']['omit_Lambda4']=str(e)
    else:raise AssertionError('negative control should fail')
    from pathlib import Path
    Path(a.output).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ['gaps','near_one_cells','B','gamma','near_one_H_derivative_upper','near_one_K_lower']},indent=2))
