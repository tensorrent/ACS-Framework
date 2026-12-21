"""Exact implementation checks for Jose Brox's CP103-W marked endpoint formulas.
No dependencies beyond the Python standard library. Not a global comparison theorem.
"""
import itertools,json,sys
from pathlib import Path

def factor_h(alphabet,k,p):
    a=[1]+[0]*k
    for x in alphabet:
        for j in range(1,k+1):
            a[j]=(a[j]+x*a[j-1])%p
    return a
def mul(a,b,k,p):
    c=[0]*(k+1)
    for i,v in enumerate(a):
        if v:
            for j in range(min(len(b),k-i+1)):
                if b[j]: c[i+j]=(c[i+j]+v*b[j])%p
    return c
def slow_h(alphabet,k,p):
    # Independent coefficient oracle: elementary-symmetric denominator and
    # serial division, not multiplication by geometric series.
    den=[1]
    for x in alphabet:
        den=[(a-x*b)%p for a,b in zip(den+[0],[0]+den)]
    h=[1]
    for j in range(1,k+1):
        h.append(-sum(den[i]*h[j-i] for i in range(1,min(len(den),j+1)))%p)
    return h
def primitive(p):
    for x in range(2,p):
        if len({pow(x,k,p) for k in range(p-1)})==p-1: return x
    raise AssertionError('no generator')
def corpus(p):
    # Every two-letter multiset from up to eight field elements, plus all
    # three-letter multisets from the same set. Include zero as a negative control.
    return list(itertools.combinations_with_replacement(range(min(8,p)),2))+list(itertools.combinations_with_replacement(range(min(8,p)),3))
def main():
    primes=(3,5,7,11,13,17,19,23,29,31,37,41,43,61)
    rows=[]; first=None
    for p in primes:
        samples=corpus(p)
        for m in range(2,13):
            ramified=m==p
            if not ramified and (p-1)%m: continue
            q=1 if ramified else pow(primitive(p),(p-1)//m,p)
            assert ramified or (pow(q,m,p)==1 and all(pow(q,i,p)!=1 for i in range(1,m)))
            cases=agree=coefficients=agree_first=distinguished=decoy_equal=0
            for alphabet in samples:
                # Source formula B_m H = prod_{a=0}^{m-1} H(q^a t).
                degree=4*m
                b=[1]+[0]*degree
                for a in range(m):
                    b=mul(b,factor_h([(x*pow(q,a,p))%p for x in alphabet],degree,p),degree,p)
                # Independently compute H(x^m;t^m) by inverting its elementary denominator.
                expected=[0]*(degree+1)
                expected[::m]=slow_h([pow(x,m,p) for x in alphabet],4,p)
                cases+=1; agree+=b==expected; coefficients+=len(b)
                # Substitute [m]_q=0 directly in the other published comparison D_m.
                d=[1]+[0]*degree
                assert sum(pow(q,a,p) for a in range(m))%p==0
                agree_first+=b[:m]==d[:m]
                distinguished+=b!=d
                if b!=d and first is None:
                    j=next(i for i,(u,v) in enumerate(zip(b,d)) if u!=v)
                    first=dict(prime=p,m=m,q=q,alphabet=alphabet,first_different_weight=j,B=b[j],D=d[j])
                # Negative-control ordinary base q=1 in a non-ramified field.
                if not ramified:
                    naive=factor_h(alphabet*m,degree,p)
                    decoy_equal+=int(naive==expected)
            assert cases==agree==agree_first
            assert cases-distinguished==sum(not any(alphabet) for alphabet in samples)
            rows.append(dict(prime=p,m=m,q=q,branch="characteristic divides m" if ramified else "primitive root",
                 cases=cases,coefficient_checks=coefficients,reindexed_matches=agree,low_weight_same=agree_first,
                 higher_weights_distinguish=distinguished,nonprimitive_q1_matches=None if ramified else decoy_equal))
    return dict(scope="CP103-W marked endpoint polynomial identities under finite-field specialization; not an ATG equivalence",
             source="https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/manuscript/65-witt-frobenius.md#cp103-w-continued-frobenius-at-the-cyclotomic-divisor",
             total=sum(r["cases"] for r in rows),coefficient_checks=sum(r["coefficient_checks"] for r in rows),
             distinguishes=sum(r["higher_weights_distinguish"] for r in rows),prime_count=len(primes),
             first_witness=first,rows=rows)
if __name__=="__main__":
    a=main()
    if len(sys.argv)==1:print(json.dumps(a,indent=2))
    else:
        assert json.loads(json.dumps(a))==json.loads(Path(sys.argv[1]).read_text())
        print(f"Exact replay matched {a['total']} cases and {a['coefficient_checks']} coefficients.")
