#!/usr/bin/env python3
"""Exact controls for the historical projection claim. No actual zeta zeros."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json

half, delta, h = F(1, 2), F(1, 8), F(14)

def reflection(z):
    return 1 - z[0], z[1]

def conjugate(z):
    return z[0], -z[1]

def project(points):
    return Counter({height: sum(n for (_, y), n in points.items() if y == height)
                    for _, height in points})

on = Counter({(half, h): 2, (half, -h): 2})
off = Counter((half + d, t) for d in (-delta, delta) for t in (-h, h))
assert all(reflection(z) == z for z in on)
assert all(reflection(z) != z for z in off)
assert all(z in off and off[z] == n for w,n in off.items()
           for z in (reflection(w), conjugate(w)))
assert project(on) == project(off) == Counter({h: 2, -h: 2})
assert reflection((F(3, 8), h)) == (F(5, 8), h)

# Any fixed finite statistic that reads heights alone has the same inputs.
p = json.dumps(sorted((str(k),v) for k,v in project(on).items()))
q = json.dumps(sorted((str(k),v) for k,v in project(off).items()))
assert p == q
print(json.dumps({
    "scope": "synthetic complex multisets, exact rational coordinates; no zeta claim",
    "reflection_invariant_offline": True,
    "off_axis_displacement": str(delta),
    "ordinate_multisets_equal": True,
    "height_multiset_sha256": sha256(p.encode()).hexdigest()
},indent=2))
