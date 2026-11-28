"""Reviewed exact finite fixture. See RIGHTS.md; no use license granted.
Exact finite state sums and conservative content-keyed reuse; not proof checking.
"""
from dataclasses import dataclass
from hashlib import sha256
import json
from itertools import product


def encode(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()


class ContractError(ValueError): pass


class Graph:
    def __init__(self, schema='ordered-binary-edge-tables-v1', arithmetic='integer-v1', generation='exact-fixture-v1'):
        if generation != 'exact-fixture-v1':
            raise ContractError('This evaluator cannot issue proof-verification receipts')
        self.context=(schema,arithmetic,generation)
        if arithmetic not in ('integer-v1','mod-101-v1'): raise ContractError('unsupported arithmetic')
        self.nodes={}
    def node(self,op,children=(),payload=None):
        descriptor=encode([self.context,op,list(children),payload])
        key=sha256(descriptor).hexdigest()
        if key in self.nodes and self.nodes[key][0]!=descriptor:raise ContractError('hash collision')
        self.nodes[key]=(descriptor,op,tuple(children),payload)
        return key
    def leaf(self,label,value):
        if type(value) is not int:raise ContractError('leaf value must be an exact integer')
        return self.node('leaf',payload=[label,value])
    def add(self,a,b):return self.node('add',(a,b))
    def mul(self,a,b):return self.node('mul',(a,b))
    def reduce(self,op,keys):
        keys=list(keys)
        if not keys:raise ContractError('empty reduction not permitted')
        while len(keys)>1:
            keys=[self.node(op,tuple(keys[i:i+2])) if i+1<len(keys) else keys[i] for i in range(0,len(keys),2)]
        return keys[0]
    def reachable(self,root):
        seen=set()
        def visit(k):
            if k not in seen:
                seen.add(k)
                for c in self.nodes[k][2]:visit(c)
        visit(root)
        return seen
    def evaluate(self,root,cache):
        needed=self.reachable(root);before=set(cache);values={};hits=misses=0
        for k,(desc,op,cs,payload) in self.nodes.items():
            if k not in needed:continue
            if k in cache:
                row=cache[k]
                if row['descriptor']!=desc.decode():raise ContractError('descriptor/key collision')
                if row['value_hash']!=sha256(str(row['value']).encode()).hexdigest():raise ContractError('corrupt cached bytes')
                value=row['value'];hits+=1
            else:
                if op=='leaf':value=payload[1]
                elif op=='add':value=values[cs[0]]+values[cs[1]]
                elif op=='mul':value=values[cs[0]]*values[cs[1]]
                else:raise ContractError('unsupported operation')
                if self.context[1]=='mod-101-v1':value%=101
                cache[k]={'descriptor':desc.decode(),'value':value,'value_hash':sha256(str(value).encode()).hexdigest()};misses+=1
            values[k]=value
        assert misses==len(needed-before) and hits==len(needed&before)
        return values[root],dict(nodes=len(needed),hits=hits,misses=misses,root=root,context=self.context)


def square_grid(n):
    vertices=list(range(n*n));edges=[]
    for y in range(n):
        for x in range(n):
            v=y*n+x
            if x+1<n:edges.append((v,v+1))
            if y+1<n:edges.append((v,v+n))
    incidence={v:tuple(i for i,e in enumerate(edges) if v in e) for v in vertices}
    return vertices,edges,incidence


def tables(n,seed):
    vertices,edges,inc=square_grid(n)
    # Fixed nonzero integer inputs; no stochastic source or floating-point arithmetic.
    out={v:{a:1+((seed+17*v+sum((j+3)*bit for j,bit in enumerate(a)))%7) for a in product(range(2),repeat=len(inc[v]))} for v in vertices}
    return out


def contract(n,data,schema='ordered-binary-edge-tables-v1',arithmetic='integer-v1',reverse=False):
    g=Graph(schema,arithmetic);vertices,edges,inc=square_grid(n)
    factors=[(inc[v],{a:g.leaf(['vertex',v,'axes',inc[v],'entry',a],data[v][a]) for a in product(range(2),repeat=len(inc[v]))}) for v in vertices]
    for e in (reversed(range(len(edges))) if reverse else range(len(edges))):
        selected=[f for f in factors if e in f[0]];factors=[f for f in factors if e not in f[0]]
        axes=tuple(sorted(set().union(*(set(a) for a,_ in selected))-{e}));new={}
        for assignment in product(range(2),repeat=len(axes)):
            terms=[]
            for bit in range(2):
                state=dict(zip(axes,assignment));state[e]=bit
                terms.append(g.reduce('mul',(f[tuple(state[i] for i in fa)] for fa,f in selected)))
            new[assignment]=g.add(*terms)
        factors.append((axes,new))
    root=g.reduce('mul',(f[()] for _,f in factors))
    return g,root


def enumerate_state_sum(n,data):
    # Independent execution path: direct labeling enumeration, no DAG or cache.
    vertices,edges,inc=square_grid(n);total=0
    for labels in product(range(2),repeat=len(edges)):
        term=1
        for v in vertices:term*=data[v][tuple(labels[e] for e in inc[v])]
        total+=term
    return total


def ap_dag(bits,k=3,schema='integer-AP-positive-step-v1'):
    g=Graph(schema);leaves=[g.leaf(['membership',i+1],b) for i,b in enumerate(bits)]
    terms=[]
    for d in range(1,(len(bits)-1)//(k-1)+1):
        for a in range(1,len(bits)-(k-1)*d+1):terms.append(g.reduce('mul',[leaves[a+j*d-1] for j in range(k)]))
    return g,g.reduce('add',terms)


def ap_direct(bits,k=3):
    from itertools import combinations
    chosen=[i+1 for i,b in enumerate(bits) if b]
    return sum(all(t[j]-t[j-1]==t[1]-t[0] for j in range(2,k)) for t in combinations(chosen,k))
