# Local observations and global traversal: elementary controls

**Date:** 2026-12-29. **Evidence grade:** exact finite controls on synthetic examples, with a separate combinatorial check for the graph count. These are illustrations, not tests of any zeta function, physical double-slit interference, or absolute-shtuka construction.

## Visibility through apertures

Place thirteen observers on the vertical line x = -1 and thirteen targets on x = 1, both with y coordinates ranging from -3 to 3 in half-unit steps. A screen at x = 0 is opaque except for apertures. A target is visible if the straight segment from observer to target meets an aperture in the screen. Three apertures are centered at -2, 0, and 2 with half-width 1/4; the one-aperture control retains the central aperture.

| Screen | Visible observer-target pairs | Targets visible to at least one observer |
|---|---:|---:|
| Central aperture | 37 of 169 | 13 of 13 |
| Three apertures | 67 of 169 | 13 of 13 |
| No screen | 169 of 169 | 13 of 13 |

In the three-aperture sample no target was visible to every observer. All 169 reflection checks agreed. Aggregate target coverage cannot distinguish these three geometries. This is straight-line geometry, not a wave or interference calculation.

## Same local degree, different global graph

Consider four labelled observers and four labelled targets, and binary incidence matrices with two ones per row and per column. For example:

```text
One component    Two components
1 1 0 0          1 1 0 0
1 0 1 0          1 1 0 0
0 1 0 1          0 0 1 1
0 0 1 1          0 0 1 1
```

Both graphs have identical row and column totals. The first is an eight-vertex cycle; the second is two four-vertex cycles. Exhaustive enumeration gives 90 labelled graphs: 72 connected and 18 disconnected. The disconnected count follows from the three pair partitions of the observer labels, the three pair partitions of the target labels and two pair matchings. A connected cycle has 4! × 3! / 2 = 72 labelings in the complete bipartite graph. Together they confirm the enumeration.

**Conclusion within the examples:** aggregate counts and identical local degrees do not determine the global incidence geometry. To transfer that observation to a different mathematical system requires a separate, explicit identification of its objects and maps.
