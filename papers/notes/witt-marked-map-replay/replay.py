"""Exact rank-one function-field control; Python 3 standard library only."""
import hashlib, itertools, json, sys
from collections import defaultdict
from pathlib import Path
P = 7
POINTS = range(1, P)
def wire(obj): return json.dumps(obj, sort_keys=True, separators=(",",":"), ensure_ascii=True).encode()
def digest(obj): return hashlib.sha256(wire(obj)).hexdigest()
def read_at(pair, t):
    a,b = pair
    return "pole" if t == b else (t-a)*pow(t-b,-1,P)%P
def modification(pair):
    a,b = pair
    return [int(v == a)-int(v == b) for v in range(P)]
def statistic(rows, view):
    groups = defaultdict(list)
    for row in rows: groups[tuple(row[view])].append(row)
    return {"distinct_views":len(groups), "ambiguous_views":sum(len(g)>1 for g in groups.values()),
            "indistinguishable_pairs":sum(len(g)*(len(g)-1)//2 for g in groups.values()),
            "same_view_different_modification_pairs":sum(
                x["local_orders"]!=y["local_orders"] for g in groups.values() for x,y in itertools.combinations(g,2))}
def main():
    pairs = list(itertools.permutations(POINTS,2))
    rows = [{"marks":[a,b], "point_snapshot":[read_at((a,b),0)], "snapshot_plus_second_point":[read_at((a,b),0),read_at((a,b),1)],
             "snapshot_plus_orders":[read_at((a,b),0),*modification((a,b))], "local_orders":modification((a,b))}
             for a,b in pairs]
    # Independent coefficient check: g*(t-b) = t-a, exact mod 7;
    # sign orders checked via numerator/denominator divisibility.
    for row in rows:
        a,b = row["marks"]
        for t in range(P):
            n,d = (t-a)%P,(t-b)%P
            value = read_at((a,b),t)
            if d: assert value*d%P==n
            else: assert value=="pole" and n
            assert row["local_orders"][t]==(1 if n==0 else -1 if d==0 else 0)
    # A second, independent comparison compares linear cross-products without inversion.
    assert all((read_at(x,0)==read_at(y,0)) == ((x[0]*y[1]-y[0]*x[1])%P==0)
               for x,y in itertools.combinations(pairs,2))
    # Recover a,b from two value readouts, handling zero and pole as marked values.
    for row in rows:
        r,s = row["snapshot_plus_second_point"]
        if s=="pole": b=1
        else:
            assert (r-s)%P
            b=(1-s)*pow((r-s)%P,-1,P)%P
        assert [r*b%P,b]==row["marks"]
    views={k:statistic(rows,k) for k in ("point_snapshot","snapshot_plus_second_point","snapshot_plus_orders")}
    assert views["point_snapshot"]==dict(distinct_views=5,ambiguous_views=5,indistinguishable_pairs=75,same_view_different_modification_pairs=75)
    assert views["snapshot_plus_second_point"]["distinct_views"]==views["snapshot_plus_orders"]["distinct_views"]==30
    fixture=next(r for r in rows if r["marks"]==[1,2]),next(r for r in rows if r["marks"]==[2,4])
    graph={"enumerate_pairs":[],"evaluate_at_0":["enumerate_pairs"],"evaluate_at_1":["enumerate_pairs"],
           "local_orders":["enumerate_pairs"],"independent_check":["enumerate_pairs","evaluate_at_0","evaluate_at_1","local_orders"],
           "compare_views":["evaluate_at_0","evaluate_at_1","local_orders","independent_check"],"receipt":["compare_views"]}
    return {"scope":"normalized rank-one function-field control, not absolute shtukas over Spec(Z) or a comparison to ATG",
            "field":7,"marks_domain":[1,2,3,4,5,6],"function":"(t-a)/(t-b)","case_count":len(rows),
            "results":views,"example":fixture,"rows":rows,"canon_request":{"graph":graph},
            "canon_request_sha256":digest({"graph":graph})}
if __name__=="__main__":
    result=main()
    if len(sys.argv)==1: print(json.dumps(result,indent=2))
    elif sys.argv[1]=="verify":
        envelope=json.loads(Path(sys.argv[2]).read_text())
        assert envelope["scalar_replay"]==json.loads(wire(result)), "scalar/replay mismatch"
        obs=envelope["canon_observation"]
        assert obs["request_sha256"]==result["canon_request_sha256"] and obs["certificate"]=="verified"
        order=obs["ordered_nodes"]; graph=result["canon_request"]["graph"]; ix={n:i for i,n in enumerate(order)}
        assert len(order)==len(graph) and set(order)==set(graph) and all(ix[d]<ix[n] for n,ds in graph.items() for d in ds)
        if len(sys.argv)>3: assert hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest()==sys.argv[3], "receipt bytes changed"
        print("Scalar replay, Canon request binding and returned dependency order match.")
