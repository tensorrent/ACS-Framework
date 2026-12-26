# Shtuka With It
## Marked graph-state replay and arithmetic tensor observations: exact subtheories, obstructions, and the global comparison problem

**Working research manuscript — December 25–26, 2026**  
Prepared for Bradley Wallace (KOBA42 / ACS–GraphState research). Attribution, author list, and publication scope to be reviewed before submission.

**Status:** Public working research draft for independent review. No assertion of a proof of an unrestricted absolute-shtuka comparison, the Riemann hypothesis, the Birch–Swinnerton-Dyer conjecture, or the Beal conjecture. Finite census and arithmetic tensor theorems are different results. The manuscript does not claim the entire registered census is closed.


**December 26, 05:30 ET update:** The original working manuscript below is preserved. Part II and the 06:00 Part III add a compact, source-grounded synthesis of the overnight independently reviewed results, including the actual finite-subgroup coefficient transfer and a restricted metric-compatible comparison. Its evidence index and chronological supplement remain separate from any claim of unrestricted closure. The global bridge is still open; the verified attempted census is unchanged. Unreviewed extension candidates are excluded from the main mathematical statements.

### Abstract

A state-replay system can preserve information that is invisible in an endpoint: intermediate labels, coefficient rings, integral lattices, local valuations, and the order of marked operations. We examine this phenomenon in a scoped marked graph-state model and in exact placed-tensor observations. The registered wider census contains 34,998 entries; 34,997 attempted exclusions have individually passed independent replay, while one entry was not attempted. A separate restricted family of 28 support patterns is covered by an implication under the shared original marked-frame hypotheses; that implication is not a modification of its historical acceptance ledger. Neither result, alone or together, proves a global arithmetic equivalence.

On the source-level arithmetic side, we prove an exact fixed-scale pressure formula for collocated monomial observations sharing row variables, showing that independent-product treatment can introduce an unbounded error. For a two-copy signed shared-polynomial sector, we compute its integral Smith normal form for every positive degree, including all exceptional primes. These results are accompanied by a typed monomial composition theorem, an exact separated-request pressure formula along a segment, a weighted polynomial-jet substitution theorem, a two-placement rank-normalized arithmetic bound, and a sharp failure of unrestricted record erasure. Independent exact replays and adversarial checks distinguish these scoped statements from the open global comparison. The positive results delineate concrete subtheories; the negative results constrain any proposed global bridge. We identify the remaining mathematical requirements for a typed functor preserving modification, composition, integral base change, placements, and arithmetic local-to-global compatibility. We do not assert that such a functor has been constructed.

### 1. Introduction and source boundary

In classical function-field arithmetic, a shtuka records a bundle on a curve and modifications together with a Frobenius-twisted comparison; the precise version depends on the group, legs, and base. This is not the same as a finite graph-rewriting system, nor does a finite simulation construct an object over a number field. The exploratory absolute-shtuka comparison literature explicitly studies restricted common subtheories and differentiates numerical comparisons from global constructions. In particular, José Brox's chapter 66, *Arithmetic comparison on filtered Witt labels*, traces comparison results through CP-109, CP-110 and CP-122; its later marked tests and equation-first reconstruction are distinct from unrestricted identification [1,2]. The term “absolute shtuka” here designates that comparison problem, not a newly defined object.

The second source is the OpenAI mathematical manuscript of December 19, 2026, pinned to revision `25d68c071b4859f800ddbe07a3d51f37830104d2` [3]. In particular, we use its two-point placed-tensor functional and its definitions of polynomial observations and scored sectors. Our derivations are deductions within those stated rules, not independent verification of the source manuscript's entire arithmetic tensor product theorem. A proof of consistency of these rules on all tensors is separate from deriving consequences assuming them.

GraphState is the proposed computational carrier in this investigation. We use the term *marked replay* for a process retaining the ordered intermediate data needed to independently reconstruct a transition. It is not synonymous with proof verification: an independent replay can verify that a certificate applies to its stated original input, but correctness also requires a mathematical certificate, branch coverage, and a valid inference from the original hypotheses.

### 2. What is certified and what is not

The wider registry contains 34,998 entries. At the December 25 evening checkpoint, 34,997 attempted exclusions were verified. One registered entry was left unattempted. The restricted 28-case family and the wider registry are distinct bookkeeping scopes; their counts must not be added.

For the restricted family, the independent support-level implication uses a common labelled rank-one frame model. Twenty-six patterns exactly coincide with independently verified wider patterns, and two contain smaller certified supports. Forgetting selected required extreme lines maps a realization of a larger support to a realization of the smaller one; a contradiction in the smaller support therefore excludes the larger, provided every common frame, label and field assumption is unchanged. This is a monotonicity implication, not an arbitrary identification of matrices by rank. The historical restricted acceptance contract was not silently changed.

Appendix A presents necessary conditions, two conditional worked certificates and the evidence still required to bind the historical counts to the original registry. The original proof directory was not available in this drafting session; retained historical hashes are identified rather than presented as a fresh aggregate replay. The numbers above are a verified project checkpoint, not a complete independently publishable exhaustive theorem statement. The source-to-census implication that would establish that every admissible arithmetic construction is represented by these finite graph configurations remains open.

### 3. A common exact placed-tensor model

Fix a number field K and a finite place v over p, with the local absolute value normalized by |p|_v=p^{-1}. We use the natural-log convention of [3, B:gp, 1c:matrix]. For two placements at distance s>0, H(T)=s log r for a nonzero matrix of rank r. The stated integral-restriction invariance gives equality when both a row/column operation and its inverse are integral. A local scalar contributes log|c|_v/t, where t≥1 is the integer indexing reciprocal scale 1/t. Local Smith decomposition therefore yields

\[
P_{v,t}(T)=s\log\left(\sum_{i=1}^r |d_i|_v^{1/(st)}\right).
\]

Here the d_i are nonzero local Smith elementary divisors. This equality uses the two-place direct-sum rule, the scalar rule and reversible integral operations; it does not depend on choosing a particular local functional from the fixed family.

For a scored sector, constant total score is added to the unscored tensor value. The raw pressure is the supremum of normalized sector values over the positive copy count and compatible totals. We always keep the placement, the coefficient ring, the ordered word indices, and records needed to identify the coefficient. A graph-based representation that erases these items may preserve endpoints but need not preserve either H or P.

#### 3.1 A two-placement arithmetic estimate

**Proposition 3.1.** Let K have degree d, and let T be a nonzero K-matrix of rank r. Let I_r(T) be the fractional ideal generated by all r×r minors. For a finite set S of nonarchimedean places containing all places of nonintegrality, with weights n_v=[K_v:Q_p]/d, and archimedean weights 1/d for real places and 2/d for complex places counted once per conjugate pair,

\[
\sum_{v\in S} n_v\left(H(T)-\mathbb E P_{v,t}(T)\right)
\leq \frac{\log N(I_r(T))}{drt}
\leq \frac{1}{t}\sum_{\sigma\mid\infty} n_\sigma\log\frac{\|\sigma T\|_F}{\sqrt r}.
\]

The placement distance s is positive and fixed. This estimate also holds when the interior segment record is a deterministic basis record that is reconstructible by integral maps at both endpoints and has at most one surviving record letter per erased coefficient. More generally the extension requires both the endpoint reconstruction identities and separate exact equality of coefficient norms.

**Proof.** Write local Smith exponents a_i at a uniformizer, and ramification/residue degrees e_v,f_v. Applying the arithmetic-geometric mean inequality to the positive quantities p^{-a_i/(e_vst)} gives

\[
H-P_{v,t}\leq \frac{1}{r e_v t}\sum_i a_i\log p.
\]

Since n_v=e_vf_v/d, summation is bounded above by the logarithmic norm of the maximal-minor ideal divided by drt: at omitted places all entries are integral, hence their ideal valuations are nonnegative. This step does not assume that the ideal is principal. Choose any nonzero maximal minor α in I_r(T); then (α)I_r(T)^{-1} is integral, so N(I_r(T))≤|N_{K/Q}(α)|. For each archimedean embedding, |σ(α)| is bounded by the product of the r nonzero singular values, via the r-th exterior power. Their geometric mean is at most the quadratic mean \|σT\|_F/√r. Taking logarithms with the archimedean weights proves the second inequality. At both endpoints the record can be restored by integral maps. Convexity as the record placement moves along the segment bounds the interior value by the common endpoint value, while record deletion bounds it below. In the deterministic basis-record case erasure only removes an index with one surviving letter per coefficient, so the Euclidean coefficient norm is unchanged. This last property is essential: integral record reconstruction by itself does not preserve the norm (a record vector (2,−1) rationally and integrally sums to 1 but has norm √5). □

This is a direct scoped proof using local Smith rules, not an appeal to the general arithmetic product inequality. It was independently replayed on rational network controls and a quadratic field including a nonprincipal ideal. The rank correction is sharp for a rank-r identity matrix.

### 4. Exact pressure when monomial requests share a variable

Let A∈N^{d×m} describe m monomial requests in d variables. All request legs sit at x, all variable rows at y, with distance s>0. There is one label, no auxiliary background or records, and each request coefficient is a fixed unit at every finite place claimed. Throughout, ℕ includes zero. Let a be the vector of row costs, b the vector of request scores, and c=Aᵀa−b with every c_j>0. Write S=A N^m and

\[
C(h)=\min_{u\in\mathbb N^m:Au=h}c\cdot u,\qquad
Z=\sum_{h\in S}e^{-C(h)/(st)}.
\]

**Theorem 4.1.** The raw pressure for this system (geometric and for every individual local functional) equals s log Z. It need not equal the sum of the raw pressures for separate independent requests.

**Proof.** In N tensor copies, fix each request total in U. Input columns are ordered words of vectors u_k with Σu_k=U. Each column has one unit entry, at the row word (Au_1,…,Au_N); the coefficient of a fixed row word is not an independently chosen contribution from each request. Let R(N,U) count the actual distinct image words. Select one column per reachable row, eliminate duplicate columns by integral reversible operations, and discard zero padding. The row totals are AU. Thus the unscored value is s log R, and the sector's normalized scored value is

\[
\frac{s}{N}\log\left(R(N,U)e^{-c\cdot U/(st)}\right).
\]

Each image word has ΣC(Au_k)≤c·U, so the quantity inside the logarithm is bounded by Z^N. The sum Z converges, because it is bounded above by the product of the m geometric series for all u, with positive penalties c.

For the lower bound fix a finite E⊂S. For each h∈E choose a minimal-cost representative u(h). In long words choose frequencies tending to q(h)/Z_E, where q(h)=exp(−C(h)/(st)), Z_E=Σ_E q(h). Every permutation of the chosen h-word multiset has the same request totals, hence belongs to the same sector. The multinomial asymptotic gives a normalized log counting contribution equal to the Shannon entropy, minus the mean cost divided by st. At the chosen probabilities the entropy-minus-cost expression equals log Z_E, so the normalized tensor value tends to s log Z_E. Taking the copy count to infinity, then exhausting E, gives the lower bound. The proof works equally with a finite-alphabet grouping by total vectors, whose number grows polynomially. Thus no exchange of a local averaging law with the supremum is necessary; all individual local values agree. □

**Corollary 4.2.** For Y and Y² with positive effective costs c_1,c_2, put q_j=e^{-c_j/(st)}. Then

\[
Z=\begin{cases}
(1-q_1)^{-1},&c_2\ge 2c_1,\\
(1+q_1)/(1-q_2),&c_2<2c_1.
\end{cases}
\]

For independent variables the partition product is [(1−q_1)(1−q_2)]^{-1}. In either case the independent value strictly exceeds the shared one. At fixed s and c_j, the difference between the corresponding pressures grows as s log t+O(1). This follows by minimizing over u_1+2u_2=h. The lost multiplicity is not a second independent observed row letter.

For unequal exponents 2,3 and costs st log2, 2st log2, the shared partition sum is 5/2, not the independent product 8/3. Independent review obtained this value by direct residue-class counting, and checked 1,008 fixed-total ranks and 1,764 modular ranks. A separate implementation checked 420 exact rational sector upper bounds and 600 direct minimizations.

#### 4.3 Typed monomial composition and the intermediate-image condition

Let B and A be nonnegative integer exponent matrices for consecutive monomial substitutions, with fixed unit coefficients. A request exponent u is sent through v=Bu to h=Av. If c_A,c_B are the stage costs, the composite cost is c_AB=Bᵀc_A+c_B. Assume its coordinates are all strictly positive. The coefficient substitution is literal and commutes with unital coefficient-ring base change. The minimal final cost is

    C(h)=min_{v∈Bℕᵏ, Av=h} (c_A·v + min_{Bu=v} c_B·u).

An unreachable intermediate v has infinite cost. This is an exact partition of the composite fiber, so the min-plus pushforward composes; inverse image along a compatible typed restriction commutes with the fiberwise minimum by the defining Cartesian pullback. At fixed request totals, however, the intermediate word must have a *simultaneous lift* to the original ordered request words. A pointwise membership test plus summed degrees does not suffice.

**Example.** Take A=(1,1), B=diag(2,1), c_A=(1,3), c_B=(2,1), hence AB=(2,1) and c_AB=(4,4). The true cost is 4⌈h/2⌉. Replacing the middle image by the full orthant and extending its cost r+s to unreachable r odd instead gives 2h. Both models reach every final h≥0, yet at q=exp(−1/(st))=1/2 their partition sums are 17/15 and 4/3 respectively. In two copies, totals (1,0) give the two genuine row words (2,0),(0,2); the relaxed middle state incorrectly adds (1,1). With totals (1,2), retaining the intermediate mark gives six words instead of five after erasure.

The exact proof and independent replay (1,741 word checks, 81 fiber/pullback checks, and 101 parent direct cost computations) establish a typed coefficient subtheory, not a general mapping from all graph states to placed arithmetic tensors. Neither arbitrary mixed-polynomial cancellation nor real-valued multiscale observation profiles are covered.

### 5. Source records matter even for local units

The preceding theorem does not hold for arbitrary coefficients depending on a remote label. For an explicit control, group the two requests at 0, the variable row at 1, and a two-label record at 12. Work over Q(i). The two labels produce coefficients 1 and i in the request for Y²; the other request is Y³. Set t=1 and effective costs log2 and 2log2, respectively. Use scalar background 1 and zero record scores. In two copies fix the record histogram (1,1), request totals (3,2), and row total 12, then restrict the sector to the individual row word (6,6). The two input words that exchange the two pure decompositions give the matrix

\[
\begin{pmatrix}1&-i\\-i&1\end{pmatrix}.
\]

Its determinant is 2. The restriction recovers a binary wire over the field and by reversible integral maps away from the primes over 2. Its normalized scored value is at least (12−7)log2/2, strictly greater than log(5/2). Thus remote label-dependent units cannot in general be discarded. Holding the relevant record at the request site is a sufficient controlled reconstruction condition, not a proved necessary criterion. This is not a counterexample to the actual source construction: it is a counterexample to extending Theorem 4.1 beyond its hypotheses. The argument is geometric and at the indicated local places; no value at primes over 2 is asserted.

#### 5.1 Separated requests along a segment

A common-site reduction is not justified merely because two requests share a variable. Take distinct sites X,Z for two polynomial requests f,g, with their sole coefficient row at Y. Set U=d(X,Y), V=d(Z,Y), L=d(X,Z)>0. There is one label, no auxiliary background, and t fixed. For an individual local functional let ℓ(c)=log|c|_v, or ℓ(c)=0 geometrically. Define A(f)=min_{f_i≠0}(ai−ℓ(f_i)) and choose the least minimizing degree r; likewise A(g), degree s. Let C=A(f)−b and E=A(g)−e for request scores b,e. Assume r,s>0 and C,E>0. These choices are made separately at the individual local place.

**Theorem 5.1.** If L=U+V, the exact raw pressure equals

[
F(U,C)+F(V,E),qquad F(d,c)=-dlog(1-e^{-c/(td)}).
]

**Proof.** For any finite sets of distinct nonnegative exponent words A,B of sizes m≤n, consider the three-point coefficient tensor with rows labelled by the sum of the two request words. Its value is bounded above by U log m+V log n: supply the two independent wires to Y, apply the coefficient map there. For the lower bound supply an extra q-wire from X to Y, q=⌈n/m⌉. Pick n evaluation points, split into groups of size ≤m, at which the B monomials have invertible evaluation matrix and the A monomials have independent evaluations within each group. The nonzero determinants defining these conditions are nonzero polynomials because distinct input monomials give distinct terms in the determinant. Over the infinite algebraic closure, or the infinite residue field supplied by the prescribed dense local domain, such a choice exists; local points lift integrally. Contract the extra group letter with the Y exponent-word basis by summing monomial evaluations within that group. The resulting grouped matrix factors as a full-column-rank block A evaluation matrix times the invertible B evaluation matrix. Recovering a unit maximal minor gives an n-wire between X and Z, even for an integral lift of the reduced tensor. Hence the original value is at least L log n−U log q. Apply this to the k-fold power and let k grow to remove the rounding error. The resulting lower bound is

[
Llog n-Ulog(n/m).
]

Exchange the roles when m>n. The loss from the upper bound is at most (U+V−L)log max(m,n), which vanishes on the segment.

In N copies with totals I,J, let W_N(I)=binom(N+I−1,N−1). The coefficient bound obtained by expanding f and g and using the local ultrametric inequality gives scored value at most U log W_N(I)+V log W_N(J)−(CI+EJ)/t. At row total rI+sJ, divide the unscored tensor by f_r^I g_s^J, restoring its scalar contribution afterwards. The normalized local reduction is exactly the shared-sum tensor on the words r u and s v, since any alternative minimizing monomial has larger degree and cannot contribute at the same minimum total. This also holds identically in the geometric case. The integral lifting argument and segment equality give the matching sector bound. Finally, Stirling and the generating function for W_N(I) yield the independent entropy maxima F(U,C), F(V,E) as I/N and J/N tend to their optimal means. The same copy count approximates both. □

For a genuine noncollinear triangle the upper and lower bounds need not coincide. Take U=V=1, L=49/25, t=1, f=Y², g=Y³, C=log2, E=2log2. The separated pressure is at least log(8/3)−2log2/25, strictly greater than the collocated value log(5/2); equivalently 16²⁵>4·15²⁵. This comparison concerns an admissible distinct placement with the same row distances, not an exact value for general triangles. The first, less separated chord 39/20 failed to certify strictness, and is retained as a negative test. G3's proof was independently reviewed, 98 monomial sectors and 3,420 polynomial coefficient checks passed, and G2 separately rederived the interpolation, leading reduction and strict bound. No claim about arbitrary multi-label backgrounds follows.

### 6. Exact integral Smith form for signed shared observations

Consider the two requests 1+Y and 1−Y at x, the same variable row at y, two copies, singleton records, and totals I=1, J≥1, H=J. The first-copy request indices are i∈{0,1}, j∈{0,…,J}; the other copy carries 1−i, J−j. Row basis e_h corresponds to (h,J−h). Set k=i+j.

**Theorem 6.1.** The integral Smith list of the sector is

- J=1: 1,0;
- J even, J≥2: J/2+1 entries 1, J/2−1 entries 2, final entry 2(J−1);
- J odd, J≥3: (J+1)/2 entries 1, (J−1)/2 entries 2, final entry J−1.

There are additional zero columns. For J≥2 the rational rank is J+1. At characteristic 2 the rank is J/2+1 for even J and (J+1)/2 for odd J; at odd primes dividing J−1 the rank is J, otherwise J+1.

**Proof.** The total polynomial degree in two copies equals J+1. Retaining total J therefore drops exactly one degree. Direct multiplication gives the column

\[
(-1)^J\big((i-j)e_{k-1}+(1-i-J+j)e_k\big)
\]

with terms outside the row range absent. Ignore the common sign. All column sums are n=1−J. Let L be the column lattice and K_0 the zero-sum lattice in Z^{J+1}. The two interior columns having the same k differ by 2(e_{k−1}−e_k). These differences span 2K_0, hence 2K_0⊂L∩K_0. For J>1 all columns have the same nonzero sum, so differences of columns generate L∩K_0.

For J even, reduction modulo 2 sends each column to one even-row basis vector, and every such vector occurs. The zero-sum differences on even rows have dimension J/2; thus K_0/(L∩K_0) is elementary of order 2^{J/2}. The quotient Z^{J+1}/L maps by coordinate sum onto Z/(J−1), with that kernel. Since J−1 is odd, the two primary parts yield the indicated Smith list.

For J odd, the even-k columns reduce to zero, and the odd-k columns reduce to disjoint pairs e_{k−1}+e_k. Those (J+1)/2 independent pairs lie in the reduction of L∩K_0 by subtracting a column reducing to zero. Consequently K_0/(L∩K_0) has order 2^{(J−1)/2}, and the full lattice index is 2^{(J−1)/2}(J−1). The mod-2 rank is (J+1)/2, which forces exactly (J+1)/2 even Smith factors. The largest factor must be divisible by J−1 because the quotient surjects onto Z/(J−1). The index is precisely the smallest product compatible with that divisor and the remaining even factors, so those factors are all 2 and the largest is J−1. For J=1, the direct columns generate the zero-sum lattice itself, giving the stated list. □

At distinct placements distance s, the local value follows by substituting the nonzero Smith entries into Section 3. In particular, for J=2 the list is 1,1,2: H=s log3 and at p=2, P=s log(2+2^{-1/(st)}), strictly smaller for every finite t. The original matrix has common entry content 1. Thus common coefficient content, support, and characteristic-zero rank do not determine the local arithmetic value. A nontrivial deficit occurs at p=2 for every J≥2, and at odd primes dividing J−1. In the smallest sector the coefficient matrix has two entries −2; replacing them by −1 leaves its support, rational rank and common content unchanged but gives Smith list 1,1,1, illustrating that those coarser data do not determine the local value. This is a theorem on fixed sectors, not the supremum over all signed-request sectors.

The direct exact replay constructed 47,640 coefficient entries for J=1,…,40 and matched 40 integral Smith forms. The smallest case independently used gcds of minors. A separate HNF-assisted implementation checked even J=2,…,28 and agreed. Interrupted larger exploratory runs are not counted.

### 7. Why endpoint equivalence cannot establish the global bridge

Three distinct problems must be kept separate:

1. **Typed composition:** a representation must preserve actual source arrows, identity, composition, and tensor product, including semilinear modification and transport. The public ACS endpoint comparison verifies specific finite formulas, not arbitrary modifications [4].
2. **Integral arithmetic:** rationally identical ambient maps can have different integral lattices. The inclusion nZ⊂Z becomes the same identity on Q after forgetting lattices, but its local indices vary with n. Equal ambient rank or endpoint data cannot reconstruct that information. Flat local base change preserves the marked saturated lattice-flag construction with normalized valuation; nonflat residue reduction need not.
3. **Global algebraization:** compatible finite local data are not automatically a single integral scalar. For example the compatible conditions x≡0 mod 2^k and x≡1 mod 3^k for every k have finite CRT lifts but no integer lift for the entire tower. This does not defeat a theory allowing adèlic data or imposing additional archimedean structure. The actual comparison must state and prove its global carrier and gluing conditions.

A finite census does not supply these constructions by itself. A numerical equality need not furnish a functor, and a functor on a restricted domain need not be essentially surjective onto arbitrary arithmetic objects. The typed collocated monomial composition class in §4.3 and the separated segment theorem in §5.1 are covered under their explicit hypotheses. The local weighted-jet transport below covers a further restricted class, but the source's general placements, records and global gluing remain open. The global theorem's status is **open**.

#### 7.1 Weighted local polynomial jets: a precise typed transport

Let R be a DVR with uniformizer π, ord π=1, and positive integer variable weights b and a. Define

\[
F_L R[X]=\left\{\sum_u c_u X^u:\operatorname{ord}(c_u)+b\cdot u\ge L\ \forall u\right\},\qquad J_L=R[X]/F_L.
\]

L is a nonnegative integer. For a polynomial substitution φ:X_i↦f_i(Y), the condition ord([Y^h]f_i)+a·h≥b_i for every nonzero coefficient is equivalent to preserving every filtration level. Necessity tests X_i at level b_i; sufficiency multiplies minimum-weight inequalities and uses the ultrametric inequality for sums. This includes mixed polynomials and cancellation.

**Proposition 7.2.** Such filtered R-algebra substitutions induce exact composition-compatible maps of finite-length jet modules J_L, commute with projections in L, and commute with injective local DVR extensions R→R′ of ramification index e after scaling all weights and L by e.

**Proof.** The filtered condition makes the quotient maps well-defined. Ring homomorphism composition proves the identity on filtered quotients. The surviving monomial summands are R/(π^(L−b·u)) for b·u<L; after extension those become R′/(π′^(eL−e b·u)), with the same surviving monomials. This gives a natural coefficientwise base-change isomorphism. The ideals extend exactly; no roots of uniformizer units are needed. □

In the fraction-field polynomial spaces the scaled lattice bases π^(−b·u)X^u and π^(−a·h)Y^h give coefficient matrix entries π^(a·h−b·u)[Y^h]φ(X^u), integral by the condition. Intermediate scaling cancels exactly under matrix composition. In mixed characteristic with |p|_v=p^-1 and E=ord_π(p), the corresponding source weights are scaled by log(p)/E. Further ramification scales both E and the weights. This normalization matters: log p alone is correct only for E=1. Equal-characteristic DVRs have no such p-adic absolute-value identification.

For weight one, the unrestricted map X↦1+Y separates X^L from zero in every target J_L, though both agree in the source quotient. Thus even a larger fixed input cutoff cannot implement that substitution without retaining an adaptive amount of information. The positive result specifies exactly a filtered local class, not a pressure equivalence or an arbitrary global source functor. Retain the same label and all contributing intermediate indices: an independent summation over new labels is a different operation.

The parent replay checked 4,536 exact polynomial-jet compositions, 224 ramification lengths and 56 cutoff counterexamples. The independent reviewer added 63 explicit coefficient-transport squares with noncanonical lifts over equal-characteristic DVRs and corrected the mixed-characteristic score normalization. Those corrections are included here.

### 8. Reproducibility and release gates

All numerical statements in this draft must be tied to a source revision, exact input scope, mathematical certificate and independent replay receipt. The following private receipt digests identify retained packages. They are not public repository citations and should not be mistaken for independent peer review.

| Artifact | SHA-256 |
|---|---|
| Last sealed wider scope archive | 803caa34c0055b5c43f6d52260d4ad177f68354a57eaa338026227be929af905 |
| Restricted support implication | 72d5520e4cd562bbf78f158d829b032caba75de83c01fe4aca21c4c15ff88f6a |
| Three-placement erasure | 4776016a5b44b031a7191de97c1f247c761f9fc677c0b3ea868b9285c5fe74e2 |
| Rational product bound | 3d70dc0bf702a38301c20b814ac72230990a224d9f05e36f2ef9048546aec68d |
| Number-field product bound | e1304ea6e25ee7765d49d8402402f96c1d004d734bc0ccb2ed56f1eed902e07d |
| Scored translation sensor | 916fb67c00798a5c97da5b3cebaf9fe12c8bb754461f5d4a9af873d94a2edbc9 |
| Shared monomial pressure | a16bb794658622799eb8d195a3d5c459286e374f3b4b26dbfff5a8df4d958963 |
| Signed shared-variable Smith family | e00f30ccb96b82df703bd9c264653c7c3ed521390114c40bc61f69caf294f776 |
| Independent shared-polynomial review | dbf8d3b5dd41181d47680cd8565a889dfb053454d2958c3955d93cf92b48ba57 |
| Typed monomial composition | 97d834d68ca7e74eb29c74c4888696d2b32e0c4ccebadb95b6faae39316623f5 |
| Separated request interpolation | ef3b701840133973c4824f6173a08500b27a69a8827d09593c57df4877152665 |
| Weighted polynomial local jets | 4b966535975d645a881ea5272cc00ce706e62ef31b2e5cdd020299514f1532c7 |

Before submission: bind the exact wider registry and source model to the retained verified receipt chain; independently review every proposition and its edge conditions; reconcile the separate restricted historical ledger without altering it; specify the authors and contribution statement; select a public reproducibility package containing only authorized materials; explicitly distinguish derived source-type results from claims requiring the global bridge. No public release is authorized by this draft.

### References

[1] José Brox, *Absolute shtukas reverse engineering*, chapter 66, “Arithmetic comparison on filtered Witt labels,” current repository snapshot reviewed December 25, 2026. [Chapter 66](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/manuscript/66-adelic-bodies.md). Mutable main branch; a commit-pinned version is required in the final bibliography.

[2] José Brox, CP-110 planar selection, [source note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/research/intrinsic-comparison/planar-selection.md). Reviewed December 25, 2026; pin before release. The comparison's ordered, marked layers should not be conflated with unmarked numerical observations.

[3] OpenAI, *The Riemann hypothesis for elliptic curves over Q and their symmetric powers*, December 19, 2026 manuscript, pinned revision [25d68c071b4859f800ddbe07a3d51f37830104d2](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex), references B:gp, 1c:matrix, 1g:hold, 1g:observations, 1g:pressure, st:4.15.

[4] TensorRent, ACS Framework, [PR #19](https://github.com/tensorrent/ACS-Framework/pull/19), commit [2b37bc81757993a325f582e7ed432d52c1498762](https://github.com/tensorrent/ACS-Framework/commit/2b37bc81757993a325f582e7ed432d52c1498762). Restricted endpoint/calibration comparison, not an unconditional global arithmetic theorem.

[5] Stacks Project, [Tag 0EXQ](https://stacks.math.columbia.edu/tag/0EXQ), for the normalized valuation/base-change discussion. Final bibliography to identify exact statement and version.

---

## Appendix A. Finite marked frames and the verification of local exclusions

*Private working paper · Editable section for review · Evidence status in Appendix A*

A finite support records which marked lines a realization must carry. Two different tests can rule it out. A shared subspace may have too little room for its prescribed dimension. Alternatively, the prescribed transitions may admit a product that stays nonzero under arbitrary repetition. The second test requires a termination hypothesis. This distinction matters even within a single support, as the characteristic split in §A.4 illustrates.

### A.1. What the counts mean

The wide registry has **34,998 entries**. The project verification report records **34,997 verified exclusions among 34,997 attempted entries**. One entry remains unattempted. We make no assertion about it. These are counts of registry entries, without multiplication by orbit weights. The reported total is a status statement supplied for this draft. The signed record linking each attempted entry to its proof is still needed for publication.

The restricted list has **28 entries**. A separate support implication is reported to cover all 28, with 26 exact matches and two proper-subset witnesses. Overlap prevents adding this count to the wide count. The historical acceptance contract for the restricted list is unchanged. The underlying comparison in arithmetic geometry remains open.

**Restriction principle.** Suppose every realization of a target support induces one of a certified excluded support by forgetting some required lines, retaining every required incidence, nonzero condition and transition hypothesis of the smaller problem. Then the target is excluded.

*Proof.* A realization of the target would restrict to a realization forbidden by the certificate. □

This principle requires an implication between models. For a proper subset, one must check the direction of containment on both sides and verify that forgetting lines preserves every premise. If a mask also asserts the absence of an unselected line, deleting a requirement can change the meaning of the mask. Set inclusion alone would then be insufficient. [Insert the authenticated restricted matching table, the two restriction maps, and the historical acceptance text.]

### A.2. Local model used in the certificates

We specify the necessary conditions used in the worked certificates. Additional conditions in a source problem may be forgotten for an exclusion proof. Conversely, a solution of these conditions alone would give no sufficiency statement.

Let \(k\) be a field and \(V=k^6\). Side 0 lies in \(V^*\) and side 1 in \(V\). Marks have labels \(0,\ldots,20\). A frame \(f\) is supplied with six labels, six slots indexed from 0 to 5, a three-slot mask \(M_f(m)\) for each incident mark, and a permutation \(e_{sf}\) from labels to slots on each side \(s\). A realization gives paired dual bases in every frame. Write their lines as \(U_{sfc}\). Their opposite pairing is zero precisely for unequal slots in that frame.

For an incident mark \(m\), put \(S_{0f}(m)=M_f(m)\) and \(S_{1f}(m)=M_f(m)^c\), with complement inside the six slots. Require
\[
H_s(m)=\bigoplus_{c\in S_{sf}(m)}U_{sfc}
\]
to be independent of the observing frame. These three-dimensional spaces are mutual annihilators for a given mark. The two support masks \(C,D\) select nonzero extreme lines \(L_i\subset V^*\) and \(R_j\subset V\). Each selected line agrees with the corresponding assigned slot \(e_{sf}(i)\) in every frame observing its label. We also use \(L_i,R_j\) for chosen representatives.

In the recorded data, observing \(i,j\) together determines the pairing bit
\[
P_{ij}=[e_{0f}(i)=e_{1f}(j)].
\]
The source check tested agreement across common frames for all 441 ordered pairs. The matrix on selected labels satisfies \(L_iR_j\ne0\) exactly when \(P_{ij}=1\). The magnitude of a nonzero pairing is free unless fixed by a justified normalization.

For a selected line \(i\), record every mark \(m\) whose side-\(s\) half contains its assigned slot in some common frame. Call this set \(A_s(i)\). In frame \(f\) the line can have coordinates only in
\[
K_{sf}(i)=\bigcap_{m\in A_s(i)\cap f}S_{sf}(m),
\]
where the empty intersection contains all slots. This transports a membership across frames. It does not force all allowed coordinates to be nonzero.

For the return argument we use the following specific strict-step premise from the recorded convention. On side 1 a slot \(c\) shared by marks \(m,n\) in their complementary masks, extreme for \(n\) and not for \(m\), supplies the strict step \(m\to n\) with its rank-one coordinate projector. We use only the requirement that a repeatable strict closed word eventually have zero product. Reversing the convention exchanges the two product orders in §A.4. [Insert the original definition of admissible words and the source implication establishing this termination premise. No extension to a weaker path condition is asserted.]

### A.3. From incidence to a checkable bound

**Pair bounds.** Let \(r=|M_f(m)\cap M_f(n)|\) in a common frame. The union of lines anchored in either of the two same-side halves has span dimension at most \(6-r\). The matrix pairing lines in \(H_0(m)\) against lines in \(H_1(n)\) has rank at most \(3-r\).

*Proof.* The two same-side masks intersect in \(r\) slots, also for the complements. The sum has dimension \(6-r\). Restriction of \(H_0(m)\) to \(H_1(n)\) kills \(H_0(m)\cap H_0(n)\), of dimension \(r\). Submatrices inherit the bound. □

The source equations include the corresponding vanishing minors. When a set contains basis lines, quotient first by their independent span and reduce the requested rank by their number. A negative remaining bound contradicts the known independent lines.

**Admissible coordinates.** A simultaneous change of basis with its contragredient on the opposite side preserves pairings. Each marked representative may be rescaled by a nonzero scalar. A triangular six-by-six pairing block \(T\) with marked diagonal forces both selected systems to be bases. In its bipartite graph choose a spanning forest containing the six diagonal edges. In each component choose one scalar and propagate along tree edges so that each tree pairing becomes one. No cycle equation is imposed. Every remaining supported edge carries a separate nonzero variable. Normalize an extra representative by its first marked basis pairing. This step requires such a pairing for each extra line.

With rows chosen as coordinate covectors, the pivot columns are those of \(T\). An extra row with prescribed basis pairings \(z\) has coordinates \(zT^{-1}\). The normalized matrix is unit upper triangular, so
\[
T^{-1}=\sum_{j=0}^{5}(I-T)^j.
\]
The replay checks both multiplication orders and the full marked pairing table. A basis chosen merely because a minor is generically invertible would require a separate singular branch.

**Guarded specialization.** Maintain integer equations and a list of expressions required to be nonzero, called guards. A guard may be factored only with its scalar content retained. For \(Ax+B=0\), elimination by \(x=-B/A\) covers the current locus if \(A\) is guarded or if \(B\) is guarded, since \(A=0\) would then be impossible. Retain \(A\) and clear denominators in every equation and guard. Otherwise the locus \(A=B=0\) must also be treated with \(x\) free. An unguarded pivot or integer divisor likewise creates a separate obligation. A nonzero polynomial over a function field can vanish on specialization.

**Upper-space lemma.** Let \(W_{sfc}\) contain the possible line \(U_{sfc}\). Then
\[
H_s(m)\subseteq\bigcap_{f\ni m}\sum_{c\in S_{sf}(m)} W_{sfc}.
\]
Consequently an upper dimension below three excludes the support.

*Proof.* In each incident frame sum the three line inclusions and use independence of the half from the frame. □

For the initial bound annihilate all opposite marked lines whose masks omit the slot. If lines confined to a common mask of size \(h\) have certified rank \(h\), they span that coordinate subspace, which also bounds each slot in the mask. The cited implementations use this test for \(h\le2\). Dropping unsolved rows in a kernel computation enlarges the kernel. When taking annihilators of a proposed upper space, retain only vectors checked against every spanning row. This reversal of inclusion is essential.

### A.4. A worked certificate with two different obstructions

**Conditional certificate for entry 725.** Assume the recorded frame incidences, the strict-step premise of §A.2, and the guarded reduction in [B]. On its final line the free coordinates in order \((t_0,t_4,t_9,t_{11},t_{12})\) are
\[
\left(\frac{2v+1}{v},\frac1{v(v+1)},\frac{v^2}{(v+1)^2},v+1,v\right),
\qquad v(v+1)(2v+1)\ne0.
\]
No point of this line satisfies all the stated conditions over a field.

*Reduction recorded in [B].* Write \(x=t_0,y=t_9,u=t_{11},v=t_{12},d=u-v\). The marks require \(u,v,d\ne0\). The four successive half bounds, for marks 18, 18, 19 and 2, respectively, exclude the nonzero alternatives to
\[
uvt_4=d,\quad (x-1)(xd-1)y=d,\quad xvd-uv-u+v^2=0,\quad d=1.
\]
The second multiplier cannot vanish because \(d\ne0\). The third equation gives \(x=1+u/(vd)\), yielding the displayed line. The rank computations forcing these equalities are dependencies of the certificate.

*Proof on the line.* Use the polynomial representatives of [725], obtained by clearing only guarded denominators. Four rows annihilate the side 1 half of mark 20. In frame 6 these include \(L_{13},L_8\). In frame 14 use \(L_9-L_2\), and in frame 18 use \(L_5-(2v+1)L_{10}\). In the last two frames the two summands annihilate slots 0 and 1 by their masks, and slot 2 is pinned to \(R_{13}\), on which the indicated difference vanishes. The rows in this order, restricted to columns \(0,1,2,5\), give
\[
\begin{pmatrix}
0&0&0&1\\
1&v+1&-v-1&v+1\\
0&0&-1&0\\
v&-(2v+1)(v^2+v)&-(2v+1)(1-v^2)&-(2v+1)(v^2-1)
\end{pmatrix}.
\]
Its determinant is \(2v(v+1)^2\). Outside characteristic two the annihilator has dimension at least four, impossible for a three-space in dimension six.

In characteristic two the matrix argument loses rank. The binary checker in [725] instead forces the following representatives, with the first member of each pair on side 0 and the second on side 1. They correspond to (frame, slot) pairs \((2,3)\) and \((10,2)\).
\[
\begin{aligned}
A&=(0,0,0,0,v,v+1)^t,& B&=(0,0,v,0,v+1,0)^t,\\
C'&=(0,v^2+v,v^2+1,v^2,v^2+v+1,v^2+1)^t,&
D'&=(0,0,v,v,1,0)^t.
\end{aligned}
\]
Here a covector is displayed as a column of coefficients. The forced-line check uses the upper-space lemma and intersections with incident half bounds. Its binary polynomial pivot encodings are \(1,2,3,4,5,6,15\), where bit \(i\) is the coefficient of \(v^i\). All are products of powers of \(v\) and \(v+1\). In particular \(v^2+v+1\) is never inverted.

The two slots give strict steps \(8\to11\to8\). Put
\[
P=\frac{AB^t}{A^tB},\qquad Q=\frac{C'(D')^t}{(C')^tD'}.
\]
The four pairings \(A^tB,(C')^tD',A^tD',(C')^tB\) are \(v(v+1),(v+1)^2,v,v+1\). Hence for \(Z=PQ\) or \(QP\),
\[
\operatorname{tr} Z=q=(v+1)^{-2},\qquad Z^2=qZ.
\]
Thus \(Z^n=q^{n-1}Z\ne0\) for every positive integer \(n\). This contradicts strict termination. □

The binary argument rules out termination under the specified transitions. It leaves the question of matrix realization without that condition untouched.

### A.5. A branch audit at a repeated root

Entry 1058 illustrates how to read an algebraic branch certificate [1058]. Write \((a,b,u,v,c,d)=(x_2,x_3,x_7,x_8,x_{12},x_{13})\). The recorded zero-chord chart has twelve initial equations and 23 nonzero marks. Seven signed unit solves and three further guarded operations leave six free coordinates. All inherited guards still apply, including \(ab(a-b)\ne0\).

The receipt records these reductions by side 1 half bounds.

| Excluded locus, in the stated order | Mark | Upper dimension |
|---|---:|---:|
| \(a(a-b)v+b\ne0\) | 1 | 2 |
| \(u\ne1\), split at \(a=-1\) | 14 | 2 |
| \(F=a^2-ab+b^2\ne0\), split at \(b=a+1\) | 20 | 2 |
| \(b=a^2\) | 18 | 1 |

Consequently \(u=1,\ v=-b/[a(a-b)]\). Put \(w=b/a\). Since \(F=a^2G\) for \(G=w^2-w+1\), one has \(G=0\). In particular \(w(1-w)=1\) and \(w^3=-1\). At mark 19 the next dimension-two bound needs six further factors. Their reductions modulo \(G\) are
\[
\begin{array}{c|c}
aG+w^2-w&-1\\
w-a&w-a\\
aw-a+w&(w-1)(a-w+1)\\
a+1&a+1\\
a^2(w-1)^2+w&w(1-a^2)\\
-aw+a+w^2&(1-w)(a-1)
\end{array}
\]
The second cannot vanish because \(b=a^2\) was excluded. Failure of any remaining guard therefore leaves only the following alternatives.

| Alternative | Additional split | Mark and upper dimension |
|---|---|---|
| \(a=1,\ b=w\) | \(c\ne1\) or \(c=1\) | 2 gives 2 or 3 gives 2, respectively |
| \(a=w-1,\ b=-1\) | characteristic different from 3 | 19 gives 1 |
| \(a=-1,\ b=-w\) | characteristic different from 2 and 3 | 19 gives 2 |
| \(a=-1,\ b=1\) | characteristic 3 | 0 gives 2 |

Since \((w+1)(2-w)=3\) modulo \(G\), the extra divisor \(w+1\) used in the middle two rows is safe there. In characteristic two, \(-1=1\) and the first row covers the corresponding alternative. In characteristic three, \(G=(w+1)^2\) forces \(w=-1\) at every field point. Then \(a=w-1=1\) falls under the first row. The \(a=-1\) alternative has \(b=1=a^2\), already excluded and independently checked by the last row. This reasoning asserts nothing about nonreduced schemes.

A nonzero remainder modulo \(G\) alone cannot justify division at both roots. The recorded audit checked numerators and denominators of 246 logged pivot expressions, counting entries across the twelve branches. The five algebraic branches contributed 102. Guard comparisons used the units \(\pm1,\pm w,\pm(w-1)\) and tracked integer content separately. The characteristic-three specialization checked the repeated root directly. The audit checked branch coverage and pivot provenance, while the rank computation was a separate replay task.

### A.6. Reproducibility and negative results

A useful verification record separates four questions.

1. **Identity.** Bind each index to both support masks, registry version, weight and conventions. Compare support pairs before using any index from a different list.
2. **Source.** Recompute pair bits, anchors, masks, signed equation sets and nonzero conditions from the original frame data. Check forest normalization, both inverse identities, substitution signs and the surviving guards.
3. **Coverage.** List every new divisor with its reason for being a unit or its complementary locus. Record characteristic exceptions separately. To discard an equation for a bound, prove the bound on the enlarged domain and verify that every original solution maps into it.
4. **Replay.** Compare regenerated receipts with pinned digests. Record which checks have independent implementations. In [B] the source reconstruction used a different determinant implementation. Factorization and primitive polynomial gcd checks shared rank code. Agreement of those two checks alone does not constitute two independent rank derivations.

The failures locate the limits of the methods. In [B] the first solve order for 206 left a residual equation. A different guarded order produced a rational chart. For 252 and 528 a half bound held on a larger domain even after omitting a residual equation, avoiding any choice of a root. For 725 the generic scan introduced an extra quadratic factor and a prime exception. The binary cross-multiplication check removed the quadratic division. For 1058 the first treatment of \(a=-1\) needed \(w+1\), which fails at the repeated root. Treating that root separately closed the logical gap. Finite-field samples, incomplete searches and timeouts supply no exclusion.

### Appendix A.7. Sources, receipts and publication checks

**Evidence status.** The aggregate counts and restricted split come from the project verification summary supplied for this draft. The technical examples use the earlier recorded checks below. The original proof directory was unavailable during manuscript preparation. These are historical SHA-256 receipts, not a new verification of archive bytes. No missing source file has been reconstructed.

The primary input names recorded in the checks were `flag_hensel_104.json` for frames and pair data, `flag119_ext.json` and `flag125_negative.json` for the two extreme assignments, `flag288_free_frame_signatures.json` for anchors, and `flag343_frame_support_bounds.json` for cell masks. The registry binding used `unrestricted-universe.json`. The 107-entry residual file was an intermediate selection list.

| Reference | File | Recorded SHA-256 |
|---|---|---|
| Selection | broad-local-necessary-t4-residual-107.json | `91c6cccc79d5b02d5befc109325585e18d19a77cf54b5c231a56b3a8aa44d965` |
| [B] | codex-reset25-g1-b.sha256 | `40f3226e94f61a8ef18777dd29f9aa455727624c17244c480cb421c87f10473a` |
| [B] | codex-reset25-g1-b-source.json | `4247da61062226d10a79d507e3c035705bf9f61737f2f8595cb1925a7f8aef47` |
| [B] | codex-reset25-g1-b-loc.json | `d1886581894ef87c7ba9f23a1f721b5f3280d9cc7a5e4a17f66458679eda4431` |
| [B] | codex-reset25-g1-b-residual.json | `f22a781d0f38b5e2ddd2e87f770aab3e905219e41bf1a45933c4437fc9657625` |
| [725] | codex-reset25-g1-725.sha256 | `f50caa816e5947a5e59e0b83634a4a037bebb89b1734da1226d3ecb7c320d2e2` |
| [725] | codex-reset25-g1-725-check.json | `47700a6fd6279c60a297f9af5fc49891dcdca8757e06551efb8be207a43d51ea` |
| [1058] | codex-reset25-g3-1058-manifest.sha256 | `22f42e1d73c147d42ddffba0bbe2689c637dc1e389b987a501f6ee471fc9f7c0` |
| [1058] | codex-reset25-g3-1058-inputs.sha256 | `7e7b369bc63c76832d3f114ce112cf7d8e9c915b4a3eae62253426811e542f47` |
| [1058] | codex-reset25-g3-1058-results.log | `a105cfcdd0c5bd9f5a698197d07a4d9e484f8f64c0aa805485c4eee5a6e0f941` |

Historical replay entry points in `shtuka-symbolic-recovery/` were `codex-reset25-g1-b-replay.sh`, `codex-reset25-g1-725-replay.sh` and `codex-reset25-g3-1058-replay.sh`. The second depends on the first package. The third uses the original [B] source and localization for 1058. The project recorded independent acceptance of 725. [Insert the final independent rank receipt for 1058 alongside the branch audit.]

**Evidence still required before publication**

- [Original versioned definition of the frame problem, the exact strict transition convention, and proof of the necessary implications used here.]
- [Authenticated registry, orbit and numbering conventions, attempted-entry proof map, deduplication audit and independent count reconciliation. Preserve the unattempted status.]
- [Restricted acceptance contract, coverage table, restriction witnesses and hypothesis checks for both proper subsets.]
- [Original source archive, complete dependency manifests, software versions, fresh-directory replay logs, failed checks and independent reviewer attestations for each proof family.]
- [Separate argument connecting any intended global arithmetic statement to these finite necessary conditions. No such argument is supplied in this section.]

---

## Part II — Finite coefficient transfer and the limits of simultaneous comparison

*Private working draft. Letters in brackets refer to the proof and independent review pairs in the accompanying evidence index.*

The comparison is explicit for matrices over a finite group preserving a single cut. In that sector two placed tensor legs recover the image length at every fixed prime-power depth. The difficulty in extending this result is compatibility. Even the controlled exchange in the source has two paths whose separate arrow prices agree while their composite images differ.

### 1. Transfer on an invariant cut [A]

Let \(K\) be an actual finite subgroup of the sequence group in Brox AP-006.4b (8), of order \(b\), fixing an elementary cut \(X\) of rank \(a\) setwise in the limiting action. Use the same \(X\) on every row. For a fixed rectangular matrix \(A\) over \(\mathbb Z K\), replace \(g\) by the right regular operator \((W_g u)_h=u_{hg}\), obtaining \(R(A)\). Place the output and dual input at distinct points a distance \(w>0\) apart. Retain \(a/b\) separately. The coefficient space has no asserted identification with the completed cut.

**Transfer theorem.** Let \(d_1,\ldots,d_r\) be the nonzero Smith entries of \(R(A)\), taken positive, and put \(e_i=v_p(d_i)\). For each member of the cited placed-tensor family at integer scale \(t\ge1\), the geometric and local values for a nonzero array satisfy
\[
 H=w\log r,\qquad \exp(P/w)=\sum_i p^{-e_i/(tw)}.
\]
The corresponding native rank, image length and arithmetic defect are
\[
 \frac{ar}{b},\qquad
 \ell_{p,n}=\frac ab\sum_i(n-e_i)_+,\qquad
 \mathcal D=\frac ab\sum_p\log p\sum_i e_i.
\]
The zero array has values \(-\infty\) and zero image length.

**Proof.** On the common set where the finite group table holds, each coset supports regular coordinates. Replacing its translated cuts by identical copies costs vanishing normalized rank at each fixed depth by (8). The integer Smith changes are reversible integral restrictions at the two sites. Each diagonal slot contributes its scalar local value \(-e_i\log(p)/t\). Synchronized direct sum at the two endpoints gives the displayed exponential sum. Choose \(w=1/(qt)\) with integer \(q\) such that \(2^q\) exceeds the smaller array dimension. In base \(p^q\) the successive digits count the slots of valuation \(0,1,\ldots\), since the remaining tail at each extraction is at most \(r/p^q<1\). This proves recovery from exact values. At fixed distance instead, \(t(H-P)\) tends to \((\log p)\sum_i e_i/r\). Summing over the finitely many contributing primes and applying B:gp over \(\mathbb Q\) yields \(\mathcal D\le(ar/b)\log\|R(A)\|_F\). ∎

This argument gives neither finite-precision digit recovery nor a uniform estimate for increasing depths or matrices. The Frobenius bound does not compute the covariance-dependent AP-006.5 degree.

For a simultaneous row comparison use one integral unit \(U_i\) over \(\mathbb ZK\) per repeated row type, with \(A'_eU_i=U_jA_e\) on every arrow. The output change is \(R(U_j)\) and the dual input change is \(R(U_i)^{-\mathsf T}\). At a shared point the integral evaluation cancels the middle changes and gives \(R(B)R(A)=R(BA)\). A two-point price for the composite requires distinct outer endpoints at their actual distance. Conversely coefficient blocks descend to the group ring exactly when they commute with the left translations, since the identity column then determines the block.

For the source involution \(W\) exchanging \(j,k\) when \(i=1\), the reading reporting \(i\) and, on \(i=0\), also \(j\), is invariant. In the two-dimensional regular representation \(A=2-W\) and \(B=2+W\) both have Smith list \((1,3)\). But \(A^2\) gives \((1,9)\) and \(BA\) gives \((3,3)\). At the central cut their image lengths modulo three are \(1/4\) and zero, despite equal total defects. The source permutation on sixteen atoms and the regular block play different roles.

### 2. Three-site recovery [B]

Fix two primitive cuts on a tensor of three finite free sites, after specified unimodular site transports. Compose the links in the actual intermediate bases. Add nonnegative weighted scores before cutting, keep ties whole, and fix both endpoint thresholds and conventions across fields. For each site the mixed differences of prefix intersection dimensions count the joint cells of its two flags over the chosen field.

Let \(\Delta\) be the three-site intersection dimension over \(\mathbb F_p\) minus that over \(\mathbb Q\). For an order \(i,j,k\), test pair \(ij\) at the residual thresholds obtained by subtracting each rational spectator cell of \(k\) from the two endpoints separately. Also test \(jk\) using modular spectator cells of \(i\). **Exact recovery is equivalent to zero defect at every visited pair on both lists.** Indeed, switching the three cell tables one at a time gives nonnegative increments \(d_i,d_j,d_k\). Each is a sum of rank losses under reduction of maps to primitive quotients. The two multiplicity-weighted lists sum to \(d_i+2d_j+d_k\), between \(\Delta\) and \(2\Delta\). The intermediate counts require no tensor product over different fields.

For cuts \(U,V\subset E\), nonzero Smith slots \(s\) of \(U\to E/V\) give excess intersection length \(\sum_s\min(h,v_p(s))\) modulo \(p^h\), also the missing length relative to the saturated sum. Thus zero excess at the prime decides all depths there. A quantitative depth sum using rational spectator multiplicities alone additionally needs a clean spectator prefix grid.

Common-threshold singleton and pair tests can all pass while the triple has cyclic defect of any prescribed order \(n>1\). This assertion uses the same weak or the same strict convention at both ends. For one designated color with four letters and weights \((3,8,7)\), the weak zero cut requires the residual site-12 thresholds \((-7,0)\). The physical 512-dimensional fixture has rational intersection 176 and excess length \(8\min(h,v_p(n))\). At \(n=6\) the dimensions are 184 in characteristics two and three. The extra transported maps are finite comparison data. The test does not establish simultaneous transport of every color or a growing-stage limit.

### 3. Marked diagrams and integral gluing [C–F]

For a prescribed selector square with labelled corners, identify the vertices from a root along \(S,P,S\), acting rightmost first in products. One root isomorphism must carry all transported marks and intertwine the closing loop \(PSPS\) and the other transported arrows. This is sufficient because the tree forces all vertex maps. In characteristic two keep the corner projectors explicitly. When corner mixing is permitted, use the whole diagram. Over a field indecomposable multiplicities cancel under identical direct repetition. A fixed 48-axis example has minimum symmetric cut error \(1/6\) under exact intertwining, even after such repetitions. These results concern preassigned actions. A receiver defined by conjugation after an input match has a different obligation.

Over the integers encode marked sublattices by inclusion arrows. In the homogeneous arrow equations the free Smith coordinates give the exact Hom lattice. If \(e\) is the largest valuation of a nonzero constraint slot at \(p\), testing through depth \(a+e\) suffices for a prescribed local reduction at depth \(a\ge1\). Resetting constrained coordinates preserves the reduction. Compatible local solutions can still fail to glue in one copy.

**Stabilization theorem.** Suppose a rational identification and local isomorphisms at every prime exist, satisfying any finitely prescribed vertex reductions. Assume the rational endomorphism algebra modulo a nilpotent ideal is a product of full rational matrix algebras. Allow arbitrary mixing of identical direct copies. Then successful positive copy counts are exactly the multiples of a computable order.

In projected lattice bases let \(R,I\) be the images of the endomorphism and comparison lattices in the product \(S\) of integral matrix rings. For prescription modulus \(c\) choose \(m\ge2\) with \(mS\subset cR\cap cI\). Write bars for ambient images modulo \(m\). Use a simultaneous local basepoint \(g\) there, so \(\bar I=g\bar R\). The order is that of \(\det g\) in the product of residue unit groups modulo independent block signs and joint determinants of units in \(\bar R\) congruent to 1 modulo \(c\bar R\). Relative row elimination over the finite ring gives the same determinant subgroup at every multiplicity. Signed determinant lifts exist blockwise over the integers. Projected inverses lift through the nilpotent ideal by a finite geometric series.

In the square-zero example [F] the two marked-line matrices satisfy \(U\equiv2V\pmod{11}\). The period is five, rising to thirty on prescribing \(U=V=2I\pmod7\) with zero radical entry. Each finite depth is feasible, but no fixed multiplicity realizes the same map through all depths. Separately, in the actual controlled-exchange ring [A], the designed ordered columns \(e_1A,(b_0,11)^t A\) for \(b_0=1,2\) have simultaneous integral period five. Saturation forces \(4^k\equiv\pm1\pmod{11}\), and a five-copy equivariant lift exists. Both joins have Smith list \((1,1,33,33)\), while the second-arrow squared Frobenius norms are 1220 and 1250. Direct copies, tensor powers and metric isometries cannot be interchanged.

### 4. The conditional receiver [G–J]

Brox permits separate chain frames on the same strings and distinguishes induced physical transport from an additional internal graph. Grant independent unscored selector flips per normalized copy, unscored multiplicity and simultaneous rational auxiliary matching. Use the corrected idle line \(Px'=x', Tx'=-x'\). The reviewed model has finite identities \((ST)^6=(SP)^{60}=(TP)^{24}=1\), integral \(P\), eventual word returns 60 and 24, the numerical cycle tests and 66 generated pair readings. With \(X=A_3,Y=A_6,Z=A_9\), it identifies the first two names in limiting cut distance and matches the entire normalized profile \(F=[X\oplus tY,Z]\). Here the bracket is the mean score product in a pair splitting and \(\oplus\) adds scores in such a splitting.

The reviewed .0048 allocation [H] matches the slope jumps of \(H_r=[Z\oplus tY,X]\) on \([.00435,1.42)\) and the narrow tent of \(G=[X\oplus tZ,Y]\) at .747026 within \(10^{-8}\). Yet on that open interval the installed \(H_r\) exceeds the generated value by more than \(.00003169+.0014789t\). Indeed the low missing first moment and high missing slope remain after matching the interior jumps. The functional
\[
20G(1)-\tfrac{21}{2}G(19/21)-\tfrac{19}{2}G(21/19)
\]
has generated excess above .0110175. It integrates a nonnegative tent against downward slope jumps. A narrower tent forces displacement of more than .0133964 of ordinary triangular slope for an exact additive match [I].

The separate reviewed replacement [J] cuts the first excess by more than .0015384 while preserving the previous \(H_r\). Freezing all nontriangular components, the specified unequal two-sign exchanges and single arms cannot restore the missing affine terms. Their third charge increase dominates the required increase in total \(H_r\) slope, forcing consumption above .06249 against a ceiling below .06177. This excludes that menu only. The installed third name and a permitted physical realization remain open.

### 5. Three obligations for a global comparison

1. **Extend coefficient transfer.** Construct compatible transports for the required marked arrows and their composites beyond a single finite stabilizer. Control normalization, increasing depth and the uncapped arithmetic contribution in the intended limiting regime.
2. **Glue the actual diagrams.** Supply the native site and row maps, check all required residual thresholds and integral marks simultaneously, and justify any repetition and mixing in the permitted operation class. Match the real covariance, ordered feasibility and metric degree with the same maps.
3. **Realize the physical recodings.** Derive the auxiliary permissions or replace them. Identify the remaining names and required words by compatible physical transports, including the full ordered readings wherever an internal comparison is requested. Preserve the source distinction between separate chain frames and shared named objects.

These are necessary tasks for this route. Their sufficiency for a global theorem has not been established.

### Addendum II-A — Unit-covariance metric and reversal compatibility (verified §979)

Under the same actual finite subgroup sector at unit covariance, let M be the regular coefficient arrow and B_i,B_j integral equivariant comparison units, B_j M=M' B_i. Reversal is simultaneously transported if and only if (B_j^T B_j)M=M(B_i^T B_i). The positive square roots of those Gram matrices intertwine as well, giving orthogonal polar comparison maps for the ordinary coordinate norm; these need not be integral and are distinct from the integral point restrictions. Type-compatible sums, compositions, reversals, synchronized direct sums and tensor products preserve this condition. For diagrams of two-leg factors and shared-site delta contractions, the internal maps cancel along paths and cycles. This does not authorize arbitrary high-valence restrictions.

Alternating contractions of M and its transpose give squared Frobenius moments tr((M^T M)^j), recovering the singular-value multiset, including zeros, by Newton identities. The native metric allowance at unit covariance is the top ar singular logarithms, with a fractional next term when ar is nonintegral, divided by b, where a=rank(X), b=|K|, r=rank(R(A)). This is not the realized metric degree. A controlled-exchange example of forward-equivalent arrows has the same Smith data and squared norms 10, but reversed contractions have squared norms 30 and 26 and different native metric allowances. Preserving individual readings therefore does not suffice for a jointly metric-compatible path.

Proof: ATG-regular-metric, SHA-256 d9d1a9aae2d303e35f572c8e759868b9186701a894c898c47b3b1bfdd3e59390. Independent review: codex-g4-regular-metric, SHA-256 5093a55980f47d25861fb78d8aae695a2636316e6bdfa9391387d8b088abcb61. Both full original and independent replays passed. Source: Brox AP-006.4b / AP-006.5, revision 3d719ea722e551540e35279f577d20c6559a3585; pinned excerpts and exact scope in chronological section 979. General covariance, physical permission, uncapped limits and global comparison remain open.

---

## Part II evidence index

Private companion to draft.md. This is a synthesis of the independently reviewed results listed below. Review passes retain the inputs and limitations in their reports. No new candidate lemma is used. An independent review records a mathematical check and does not itself assert final acceptance by a project authority.

## Original sources

Brox et al., [Absolute shtukas reverse engineering](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/3d719ea722e551540e35279f577d20c6559a3585/research/intrinsic-comparison), revision 3d719ea722e551540e35279f577d20c6559a3585. The following filenames are relative to research/intrinsic-comparison.

|Use|File and location|Git blob|
|---|---|---|
|A|permutation-arrows-and-arithmetic-volume.md, AP-006.4b §§2,4–6, especially lines 25 and 101–110, (8)|a9c1ea79c46588fd3b17879098a8a1995c355633|
|A|metric-degree-and-the-ordered-comparison.md, AP-006.5 lines 7–77|f18f7aee4dc0246321026833ff6c57ccb5be1ac9|
|B|shift-flags.md, CP120-S §2 lines 11–23, lines 43 and 84–85|5b3e73727909f56a57f9ad680d510ff756085655|
|B|shift-universality.md, CP120-U lines 7–9 and 56|e7d256ebc3d510a50eb3c3a7d97c0b05fc6ec0d0|
|C–J|information-and-the-quarter-pairing.md, AP-006.1 lines 1–34, (1)–(4)|a2051e3f5a21cb68b2787c073d8e27ba01f98eb7|
|C–J|balanced-tests-and-all-physical-flags.md, lines 77–85|1edecd579030eed79f5c3fc8e49898f9f22afc5e|

For A use the two distinct openai/math revisions below. Natural logarithms apply to the price formulas. The receiver tables use bits.

- [Placed tensors and restrictions, lines 123–183](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L123-L183), revision d8a83e95f2784780115951f4e26343f0de305676, blob 440a38e44279db31aef0cc1d03dd94debf1e7a81.
- [Arithmetic tensor product formula B:gp, lines 9633–9677](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L9633-L9677), revision 25d68c071b4859f800ddbe07a3d51f37830104d2, blob 12fe1d7513ec9d97d2b1977f44b4a49fa674d521.

The source pins below refer to locally archived bytes, including excerpts. Whole-file Git identifiers are recorded provenance. This draft does not independently validate either entire manuscript or retrieve external files.

## Proof and review pairs

The first package of each pair is the proof, the second its independent review. The SHA-256 index in receipts.sha256 includes each text, manifest, selected numerical receipts and archived source inputs. Paths are relative to this directory. Run bash verify.sh to check every indexed file and all twenty underlying manifests, then regenerate the coefficient-transfer proof and review receipts. The other calculations retain their archived receipts without regeneration in this synthesis.

|Key|Package|Receipt|Receipt SHA-256|
|---|---|---|---|
|A|ATG-regular-transfer|receipt.txt|44bd3fd0886ebb2c8a4654f53cf4696b3cfcdc70cacddd70beeb804496b87844|
|A|codex-g4-regular-transfer|receipt.txt|7d0574c442cee047fff0643eea724850afe5887d8a4342764a74a987ef2eb884|
|B|codex-g4-three-site|receipt.txt|b3ddead604ad6ce8fc493cae697d7426d2b336c3d32c3d69063d07eb79fe19f1|
|B|codex-g1-site3-audit|receipt|0e2a90c19d7663c2ee6df0c45fe8554ff80538c176f371b137571422f333ea77|
|C|ATG-selector-orbits|receipt.txt|4706083c048170a785c1f620a451d87dd873f52af1f456bcbbaaf1df57bdcae7|
|C|codex-g1-selector-audit|receipt|45faf6d3f5fbf3c681adefc6a1e797d9b039fb4b7bd76313e8dbcaa780142a18|
|D|ATG-selector-linear|receipt.txt|75c22534482552f98e2050f281da05f1e04c35cb95bd95e87901ec9aab07af9e|
|D|codex-g4-selector-linear|receipt.txt|8c598a9f5cf9fe52636a9cce482132268bc8f99cd14178d00ae77c708e6579c3|
|E|ATG-selector-integral|receipt.txt|ecf91b6450fedce34d4065ed045595de4dfc1092588bc7c245d59449baf2512f|
|E|codex-g4-selector-integral|receipt.txt|93c6057fe6d6b02838b162befa8478412dc4e579deb08c388c20278e279f0093|
|F|ATG-selector-stable|receipt.txt|a7ef58ba7924efea85dc74af62641958886252caabae8d0a24616e8d278e2dd6|
|F|codex-g1-stable-audit|receipt|55906d425f15131bc142535025d012de85b203e15d99bc4f0a11c88f6ec108e7|
|G|codex-g1-joined-y|receipt.txt|75c6a21e6796440c204e0f187905c65737347518e410cef5d47ef318e95b5a5c|
|G|codex-g1-joined-y|measured.txt|8ad22c79d1847e7ee4d2ec2f732410aa287bd68af71d01ec95a587a6e73bc04c|
|G|ATG-audit-joined-y|core.txt|a6eb80d4cd5ed0abc849b764e565e10cb1d2837bb6e8a6124ab0e115f8bceb0e|
|G|ATG-audit-joined-y|hats.txt|4db576591c844c632b434f20e2ab917145a50b5405c7bb1834addb116bd9982d|
|G|ATG-audit-joined-y|test.txt|426753e01a61eda4ac2b92fb3f438447333dd6579b46299c665a02c22f4d4e4b|
|H|codex-g1-return142|budget.txt|cdd3cc62991e73d3ce3c7701729f9b3a2176a08b90c7acd79e0e203f399d8d90|
|H|ATG-audit-return142|receipt.txt|48b69fd5fc67a9c412c78bb59d383892b79dae63c27f01fc493225442fa74bca|
|I|codex-g1-full-orders|receipt|d30a5d1069b7dce027e5f10c28b60497fa35f71db35e84a2636631ff341a642a|
|I|codex-g4-full-orders|receipt.txt|ac8b34b7ce4caf15863c9db8594f2a9fa96cf5b7a810fc7fd11a9dcc0545d64e|
|J|codex-g1-cost-orders|receipt|05869fb99d6b1cabc24f033f3d44b8c0af07250baa851ffdf6b23cf3ec48562a|
|J|codex-g4-cost-orders|receipt.txt|85a4e4fc22b1530b0e0c161024e8788c89b296c12938111a8be0d7e6efb3c08b|

---

## Part III — 06:00 ET research advance: limits, marked realization and the cross-sector boundary

The following are independently reviewed results from chronological sections 982–994. They extend the earlier restricted coefficient comparison without changing the finite census or asserting a global equivalence. The named assumptions are substantive.

### III.1. Passing beyond finite regular groups

For a fixed coefficient diagram on a subgroup fixing the source elementary cut, the locally finite regular construction is compatible with enlargement by left cosets. For fixed amenable support D and a finite window F, the overlap with exterior-supported input images lies in the propagation boundary. At fixed prime-power depth n the normalized error is at most n times output arity times the boundary-size ratio, in addition to the fixed-window carried-mark replacement error. Taking fixed-window limits before increasing precision gives exact native length functions; it does not allow moving-depth or uncapped index passage without additional bounds.

For a fixed rectangular integral Laurent matrix of rational function rank r, let c_i be the positive gcd of all coefficients of all i-minors. Localizing the Laurent ring at (p) gives the valuation differences v_p(c_i)−v_p(c_(i−1)). The native defect is a log c_r on an invariant cut of mass a. In the expanded finite abelian factor T of size b, the normalization is a/b. Full-output sections admit one uniform integer annihilator of their torsion by finite generation of the graded (or multigraded) cokernel's integer-torsion submodule. Consequently the uncapped full-output coefficient index density tends to log c_r (divided by b when appropriate). These are not statements about truncated square sections or uncapped indices for varying carried marks.

Periodic sections exhibit a genuinely different boundary. For one variable the eventual prime-cycle torsion has an explicit resultant and rank-drop correction. In fixed d-variable rectangular prime grids, after expanding the finite factor, write the maximal minors as cΔ B_i with primitive gcd polynomial Δ and residual gcd one. If P_q is the nonzero-value product of Δ over the grid, the nonzero Smith product obeys
\[
\log J_q=q^d\log c+\log P_q+O_A(q^{d-1}\log q).
\]
The exact prime-tail criterion is log P_q=o(q^d), with the coefficient group normalization retained. The error scale is sharp. Its Mahler-measure formulation with possible torus zeros invokes a separate external scalar theorem (Dimitrov), not verified here. For square symbols nowhere zero on the unit torus, ordinary quadrature and one-variable Jensen instead show agreement exactly when the primitive determinant is a signed monomial. In particular 3−x−y has zero native content defect but periodic index density log 3. Thus a locally valid and rank-preserving comparison may still lose the uncapped arithmetic invariant at escaping primes or depths. Sections 982,984,987,989 record definitions, independent checks, exact source pins and corrections.

### III.2. From coefficient arrays to an ordered graph with moving predicates

Under coherent joint scalar readings for the translated source predicates, fixed amenable supports admit a functorial graph presentation of typed inclusion, relation, composition and witness operations. Each relation P ker Q can be read from the difference of image lengths for the stacked map [Q;P] and Q; shared wires and full pullbacks are retained. The quotient by zero-distance sequences respects these operations. This is not exact multiplication of finite square compressions. The primitive window comparison has error at most n CΓ(A)/(k+1) under the stated source prefix allowance, so k=n² suffices **after** taking each fixed-window Følner limit. Identical coefficient arrays and marginal predicate masses alone do not determine these operations: a source-based controlled swap produces image ranks 3/4 and 1/2. This is the exact missing joint-information condition, not a failure of an already-present full joint table (§988).

There is now a restricted positive realization of that condition. In the actual AP-006.3 one-frame signed three-bit sector, keep the same independent sample and integral basis for all translated marks, use the spare fourth bit string for the permitted growing cyclic actions, and include all shared higher-precision witnesses before reduction. The fixed-window realization preserves composition on one sequence, conditional on the original scalar feasibility. Separately matching two generator tables can still give composite ranks 1/2 and 1, distinguished also by a depth-two exposed witness of weight 1/2 versus zero (§991).

Common physical coordinate frames for a finite binary uniform report lattice are characterized by distributivity, equiprobable cells and modular entropy (for all required reports and their fixed translates). Separate allowed chain frames do not imply one common scalar splitting. The prescribed parity recoding's central cuts have a normalized projection discrepancy 1/4 that forbids that common splitting, even though its pairs separately split. Crucially a noncommuting free integral model can realize the same measured additive tests instead. A rank-four lattice for the uncarried triple, amplified to rank eight under the prescribed two-site regular involution, exactly realizes all finite additive formulas and higher precision witnesses at each prime and depth; the fixed intersection requires the free ambient rank to be divisible by eight. The discrete-score extension with one matched threshold per interval is limiting. Overlapping triples still require their relative graph positions; no automatic physical or metric realization follows (§§993–994).

### III.3. CP120 and ordinary Hankel estimates: genuine advances, not yet a common limit

The finite CP120-S/U native shift packet admits an exact faithful integral regular-coefficient construction. With coherent wire labels, simultaneously undoing the regular-coordinate permutations returns identical copies of each original matrix; intermediate changes must agree. Marked inclusions, whole tied tensor score cuts, composition, primitive saturation and fixed higher witnesses are preserved. Under the exact left-invariant flag, translated splitting and corner rank contract, the number of full regular rows is necessarily divisible by native packet size N, and N rows suffice. Dropping left invariance invalidates the conclusion. A separate native rank limit for two opposite colors has intersection zero whereas independent physical-bit central cuts have intersection 1/4; this rejects that proposed assignment only. Finite faithful encoding is not a growing multicolor common physical comparison (§992).

For the ordinary ungraded Hankel box, the independently verified cross-width projection argument and exact central-seam identity now prove f_j=O(j/log(2j)) uniformly in primes p≥4j. The key gain at half width k is at least 31 f_k²/(128k) for p≥8k. This produces the reciprocal-size improvement along dyadic doubling; subadditivity covers non-dyadic widths. The stronger power target j^(11/16), the signed central individual grade and uncapped valuation estimates remain open. Quantitative analysis of narrow constant-digit gains gives an upper ceiling 2k f_k²/p² for that strategy, too small for the needed relative improvement under the logarithmic bound, not a ceiling on the full gain. Broad coupled interactions and any stronger power-bound proof remain separate obligations (§§983,985,986,990).

### Updated remaining obligations

1. Establish compatible source-defined moving-mark realizations beyond the one-frame and specified parity contracts, including overlapping signed threshold chains and exact physical permissions. Mere equality of marginal or separate generator readings cannot perform the gluing.
2. Extend the native CP120 regular-coefficient representation to coherent growing packets, simultaneous colors and the actual common physical marked system; justify normalization and fixed-to-growing precision limits.
3. Preserve common covariance/metric degree and the required uncapped arithmetic comparison under the same composing maps. The proven wide and periodic criteria clarify the boundary but do not establish all these requirements. Independently, any use of the ordinary Hankel bound in a signed central or uncapped power claim requires new uniform estimates.

The results have been validated by exact input/replay checks and distinct mathematical reviews. This is neither a proof of the unrestricted arithmetic tensor comparison nor a claim that finite graph-state exclusions alone prove a global theorem.

## Part IV. Refined common-carrier and residual-rank comparison (06:30 ET, December 26)

### IV.1 Joint source measurements and constructive conditions

The overlapping parity grid has a precise remaining information requirement. In two complementary marked halves A⊕A, one can reconstruct a common trailing flag K_i and two prefix flags F_i,G_i. Their canonical lower unitriangular transition U is itself defined by projections along K_i. All fixed marked positive-primitive observations are equivalent to the image lengths of arbitrary finite integer block matrices on canonical graded pieces with entries identities and U_{ji}; intermediate equality constraints preserve composition. Generic recovery must still be checked separately on arbitrary approximating sequences. Equality of individual cross tables and Smith profiles cannot supply these joint path readings. Two exact three-grade integral controls have identical individual and crossed readings but mixed charge log(3)/12 versus zero, and different polynomial-image rank (zero versus 1/6). Their metric scaling slopes therefore differ under every allowed positive rescaling. These controls are not full admissible source tables. The independent shear-plane criterion is an iff only for that model class and specified cross tables (§§996,1000).

The actual source replication tests nevertheless impose strict positive mixed image length. For rational t≥3/2, the normalized generic mixed rank r(t) exceeds u(t)^3/8, where u(t) is the centered Gaussian tail of variance 2 log 2. At 3/2 it exceeds 1/7000. The determinant bound and independently sharpened allowance yield positivity of the corresponding finite-place image for n log p≥9800 log 2. This rules out a zero mixed graph despite agreement on the individual threshold tests. Neither the exact mixed profile nor uniqueness follows (§§996,1000).

In equal-mass three-grade sector a conditional rank-24 regular integral carrier realizes the full fixed joint path lengths if both adjacent transitions are invertible at each prime and the long transition C satisfies C²−C+I=0. The Eisenstein order argument retains ramification at 3, and provides the appropriate Smith lengths. Two sum-and-intersection observations and one generic block-matrix rank observation characterize these additional conditions. Their actual values are not supplied by the source; finite prime tests do not suffice. For the proposed finite carrier, arbitrary repeated elementary marks and the two single-threshold families satisfy the checked metric determinant bounds. Mixed X₁,Y₁,H₃ lists admit arbitrary positive covariance, while all nine names are established with normalized cross-family coupling at most 2/3. These are conditional finite-lattice results; the source global degree is not identified (§§1002–1003).

### IV.2 Coherent single-color shift comparison and exact failure of passive transport

The actual CP120-S/U one-color split adapted integral basis with fixed finite faithful letter translation group admits coherent amplified equivariant score matching precisely under the stated common Gaussian covariance limit. Integral transports on a retained least-common-multiple refinement satisfy exact cocycles, preserve fixed typed group-ring compositions and track whole orbits meeting altered cuts. The result is conditional on whole-packet recoding, common split bases and the infinitesimal score weights. A passive appended tail with half the variance incurs a sharp limiting normalized discrepancy 1/4 when the candidate is invariant under its cumulative flip. The finite weak threshold correction leaves the asymptotic obstruction unchanged. Growing multicolor physical permissions, individual box shifts, real isometries and Witt substitutions remain unproved (§998).

### IV.3 Local Hankel comparison: the remaining quantity isolated

Independent diagonal occupation and the two cubic conditions restrict higher-rank cross couplings to the standard two-way seam or a weaker one-way degeneration. Surjectivity of diagonal projections alone is not sufficient. The distinct linked path admits a triangular even reduction with controlled cumulative loss ≤m(f_a+f_b)/p. Exact jet controls rule out dropping the compensating term (§995).

In the first mixed even pairing on the seam kernel, the detached and one-return coupled spaces are orthogonal grade by grade despite intersecting. The width-two p=17 compensated detached rank is 8416 (8192 without the cubic) and the endpoint-injective coupled certificate 1568, so the two certified restrictions yield 9984 by proven orthogonality rather than naïve summation. Fixed-depth tests contribute at most O(f_k/log(2k)) relative to the normalization used in the ordinary logarithmic estimate. For a graded subspace B with radical S and orthogonal O, the full complementary-grade rank is rank(B_g,B_h)+c_g+c_h+rank(O_g,O_h), where c_g measures S_g against the full opposite grade. This includes characteristic two. The later orthogonal retraction bounds the entire discarded and radical contribution against unrestricted-depth vectors: if R is the remaining complementary rank and ρ the full rank, then 0≤(ρ−R)/D≤8(p−1)f_k²/p² for equal widths and p≥8k. Only R can provide fixed relative gain on the f_k scale. Auxiliary p=5 replay gives 264=136+8+44+76; neither residual term can be omitted (§§997,999,1001).

The current open mathematical problem is the complementary-rank growth, together with compatible joint source observations and a valid simultaneous physical/metric transport. The results above narrow the obligations; they are not a global theorem. Every promoted item has a pinned mathematical argument, independent exact controls and separate review, with corrections and failed controls retained in the chronological supplement through §1003. Further candidates are not included here as established claims.

## Part V. Integral transport, charge retention, and refined local obstruction (07:00 ET, December 26)

### V.1 A constructive integral theorem and the exact uncapped boundary

For two actual distinct CP120 colors on the full growing tuple list, under the fixed faithful free translation group and split mathematical recoding hypotheses, the common translated covariance entries must tend to one. Three colors cannot simultaneously occupy one common split frame; the maximum normalized error is asymptotically at least 1/6, and a half-turn creates the same two-color obstruction if the within-color covariance condition fails. The two-color condition is now sufficient for **one equivariant unimodular comparison simultaneously over every field and prime-power depth**, not merely separately chosen field maps. Smith reduction at orbit origins is essential: the number of nonunit or missing generators is the maximum prime defect, and the common primitive generators and their translated lifts reduce compatibly at every prime. Appropriate refinement of the probability grid gives vanishing normalized cut discrepancy. Fixed-depth formulas transfer; no physical permission for arbitrary packet recoding is asserted (§§1007,1009).

The source itself provides an arithmetic obstruction to promoting this to uncapped split comparison. On actual even-m CP120 packets with n=m sites, length L=m², all m² tuples and a half-turn on one site's letter, the translated covariance is 1−2/m. The integral comparison condition holds. Nevertheless the original two native central cuts have normalized unsaturated fold-index charge Θ(√m log m), with aggregate moving-prime loss Ω(log m), whereas every pure split coordinate comparison has fold charge zero. Amplification cannot eliminate a normalized discrepancy. At fixed modulus M the transfer bound is 2c(S)ε log M for a fixed primitive expression S, preserving fixed precision but not arbitrary moving depth or primes. The actual source uses an ordered limit; the obstruction rejects an improperly strengthened equality of full finite-stage costs, not the source's defined limit or every global construction (§1013).

There is a constructive repair at a fixed grid. Paired primal and dual integral generators simultaneously split all its included marked lattices, leaving a small nonsplit charged residual. On an r-bin grid its fraction is O(r/√m) and its charge density is at least Ω(m log m/r). It retains all specified fixed-grid primitive indices and native fold costs exactly for block-preserving coefficients, including the designated group-ring actions. Arbitrary equivariant maps are not necessarily block preserving. Without additional actions, the exact minimum nonsplit residual rank for two primitive cuts is twice the number of nonunit Smith slots: the native 1536-dimensional fixture needs exactly 96 residual dimensions. No uniform bounded-price residual can do the same job (§1014).

Across the growing tower one can coherently retain a common integral split summand of mass 1−O(m^(-1/4)), with exact earlier grid marks and compositions on that retained part. But any shared marked direct summand retains only a vanishing normalized fraction of a fixed earlier packet's positive fold charge as later stages increase. Thus identical charged-stage diagrams cannot simply be transported by common summands; the stage-specific nonsplit residual is necessary. For precisely two primitive cuts without extra marks or group actions, rational dimensions and primary Smith multiplicities characterize exact stable integral compatibility after finite amplification, with a real three-copy minimum in one fixture. This restricted classification does not solve joint compatibility with translated and additional physical marks or arithmetic tensor operations (§1015).

### V.2 Conditional parity carrier: finite metric and shared refinements

The conditional rank-24 Eisenstein carrier's metric obligation now admits every finite mixed list of its nine marked names, zero and full, for all positive invertible covariance in the prescribed order-two group algebra. The prior 2/3 restriction is removed by a precise complementary determinant identity, a half-unit Schur shift and a nested flag pivot argument that does not assume commuting covariance channels. Column, projection, rational-coordinate-change and singular-value inequalities also hold on the finite carrier. These remain model-specific results and do not establish actual source gate values or identify its continuation degree (§1004).

Under those same three additional source gates, discrete equal-coefficient physical grids on the two parity bits and disjoint common-frame spectators admit a shared growing integral refinement. An exact local modulo-three graph-and-involution witness has weight λ/24 on each cell of probability λ, forcing rank 24 times the least common denominator of rational cell probabilities. The minimum is therefore 48 for two equal halves or 24q for q equal cells; irrational positive cell mass excludes exact finite free realization. The rank-24 attempted splitting meets individual half-rank readings but fails the joint witness. Quantile boxes refine consistently with d/Q ambiguity, retaining shared marks, fixed higher witnesses, the prescribed involution, ordinary independent spectator tensors and finite metric calibration (§1008).

A scalar noncentral singleton selector fails by a 1/4 discrepancy. A conditional *noncommuting* integral extension for positive singleton thresholds repairs one-frame readings, involution and metric calibration. Full joint positive-primitive agreement requires further tests of nested Eisenstein-stable subgroups and local image lengths. Individual incidence is insufficient; a measured subgroup restriction formula and common-depth pp recovery prove sufficiency only once these additional readings hold. Actual source values, negative and multiple noncentral extensions, and global degree remain unresolved (§1011).

### V.3 Local Hankel reduction: an actual new constraint, not a scalar solution

The uniform seam compression now compares the complementary rank R to a smaller unit-seam rank r by |R−pr|≤28D. For equal widths the unrestricted endpoint-eliminated test u differs from R after normalization by at most 12 plus the discarded-rank bound, whose independently reviewed constant has improved from eight to four. The ordinary f_k≥√k/4 uniformly over all primes, together with the earlier f_k=O(k/log(2k)) under the stated prime guard, makes this additive approximation negligible on the relative f_k scale. A coefficient automorphism removes two spectator digits, and exact successive restorations produce two clipped Smith-loss pencils. The auxiliary k=p=3 signed changes −44,+428 illustrate why termwise positivity is false. At p=5, R=76 versus pr=540, so no exact multiplication simplification is available (§1005).

For completed widths a≤b the clipped balance gives |q_b−q_a|≤4f_(b−a), with unsigned contribution ≤8f_(b−a). Under p≥8b short intervals of length o(√a log(2a)) have negligible relative change. Multiplicative adaptive bins reduce a uniform diagnostic to O(δ⁻¹ log J) widths with error6δ; covering all guarded widths requires the entire cutoff. For doubling intervals p≥16k, the maximal signed excursion is bounded by δ_(2k)+2δ_k+2B_k+12, with δ_k=2f_k−f_(2k) and B_k the maximal interior subadditivity defect. Its weighted dyadic tail is O(1/log K). Relative decay follows only on runs with sufficiently little density change; there is no unsigned-mass theorem. Scalar pulse countermodels satisfy the specified growth, balance and lower estimates with endpoint defect ratios vanishing, interior defect ratio tending to one, and relative excursion tending to two. They establish the sharpness of the scalar bounds, not existence of any actual Hankel profile (§§1006,1010,1012).

An actual endpoint-space calculation supplies information not contained in those scalar inequalities: mandatory imbalance of the first and second restoration increments is at least 2Δ_kΔ_(k−1), from the squared singular-tail difference and regular overlap. This forces cumulative Ω(K^(7/16)) imbalance on the pulse principal ramps and rules out their equal-stage allocation. It does not rule out other allocations of the same width totals. The width-two count correction and 3888 independent endpoint controls are preserved (§1016). The smallest outstanding problem is to control actual higher-order lift/Smith mass, not rerun the exhausted census.

The source pressure refinement also now gives positivity of the specific mixed reading at threshold t=3/2 for n log p≥6080 log 2 using r>1/6400 and determinant allowance <(19/20)log 2 (§1005).

These additions record genuine constructive theorems and explicit obstructions. None settles the unrestricted comparison. The key unresolved questions remain actual shared source subgroup and gate values; coherent integral *charged* multistage transport respecting physical maps, tensors and metric; and actual higher-order local lift constraints. The full chronological supplement through §1016 records the independent audits, hash-bound originals, exact controls and failed paths, not just successes.

## Part VI. Shared integral observations and the revised research frontier (07:19 ET, December 26)

### VI.1 A common refined carrier is conditional, not a proof of source equality

For the three signed directions the independently reviewed rank-48 carrier has a common mesh 1/12 and exact complement pairs at their midpoint. Naïve scalar rounding has a forced aggregate mismatch 1/12; unequal threshold rounding can create a spurious 1/24 intersection. An alternating common refinement repairs the latter for the prescribed marks. The full mixed-half covariance with arbitrary admissible X/Y/H weights follows by the explicit sitewise Hadamard determinant calculation, including unequal interpolation. Both signs of the split decision are retained. The supplementary subgroup gates remain conditions, not measured source entries (§1017).

For a general fixed finite regular group Γ and denominator q, the common stipulated grid of mesh 1/(12q) requires rank 24|Γ|q in the equal-cell construction (48q for CNOT, 576q for S4). The fresh regular metric gives the mean of the three transported old volume readings; no single fixed inner product on an arbitrary number r of old copies can realize all these readings unless 3 divides r. Keeping the full S4 arrows requires 12|r in that prescribed representation. Cycling at coarse level gives only the fixed-test limit (§1018).

A signed translation decomposition over the six-site affine blocks is exact at every odd prime. At the dyadic prime it is essential to retain the shared integral lattice. For d disjoint four-character transforms F, the inverse is F transpose divided by 4^d. The transform image FM has the exact shared mod-4^d membership condition, and depth n in a flat ambient representative needs n+2d bits. Successive mod-four inverse steps only work on the reconstructed lattice, not merely independently tested raw axes. The rank and lift-obstruction index formula supplies the nonnegative correction δ=c−dr. Its normalized log-volume correction is δ log 2/N, with image debit δ_S−δ_Z−δ_Y after kernel and target corrections. It tensorizes with the appropriate partner ranks; a noninjective composition cannot freely erase an intermediate index. All 169 two-block rectangle tests pass for the common prescribed metric. These are exact finite tests, not a general metric or source identification (§1021).

### VI.2 Charge-record reconstruction and the remaining compatibility problem

For two primitive cuts, their finite primary block records determine fixed scalar tensor observations once the signed coordinate data are retained. The partial fold groups embed canonically into the tensor-addition charge group. Comparable-stage rectangle folds alone can have vanishing normalized charge even when the actual tensor-addition charge diverges. For the native example the equivariant retraction criterion is a minimal-exponent singleton orbit size coprime to the relevant prime; it fails under the specified binary exchange. Thus neither a split surrogate nor a set of individual scalar charges suffices. The integral extension, the actual maps between cuts, and the full compatible metric remain necessary obligations. The finite example is not an asymptotic obstruction to every source construction (§1019).

### VI.3 Actual Hankel filtration versus upper matching capacity

The independently audited weighted Hankel deformation has finite positive Smith slots equal to the difference between its special-fiber nullity and generic nullity. The intermediate restored mixed rank is exactly the exponent-one count. The second compensated form W₂u−W₁z is computed on the first radical after solving W₀z=W₁u; it is valid also in characteristic two. Exact controls include all 16 later finite slots at exponent two in one characteristic-two example and cancellation of raw rank 276 to zero on a specified pair of characteristic-three grades. Nonlinear digit changes preserve ordinary rank totals but do not identify the original signed slices.

The weighted matching capacity has normalized unmatched mass b+O(r/√m), where b=Θ(√m); earlier exact matches are accounted for in that bound. For the prescribed scalar pulse profiles, f_n=n^(23/32+o(1)), while later finite mass is O(√m). Hence for depth r=o(√m f_n) this capacity remains asymptotic to f_n. This closes off a proposed shallow matching-only exclusion strategy, not the profiles themselves. The actual compensated rank and its asymptotics still need a new estimate (§1020).

The chronological supplement through §1021 records the full reviewed sequence. Additional candidate endpoint rank recurrences, higher-factor metric obstructions, and multi-cut integral extensions are under independent review and deliberately not asserted as established results. The attempted census is unchanged (34,997 independently replayed attempted exclusions of 34,998; one not attempted); the separate 28-support theorem stays within its marked hypotheses. The unrestricted global bridge remains OPEN.

## Part VII. Product calibration boundary and exact local recurrence (07:24 ET, December 26)

### VII.1 Every fixed rectangle count passes under the specified model; a genuine signed-sum failure

The previous two-block calibration extends to arbitrary fixed disjoint factor counts for the stipulated common metric and mixed covariance. A one-sided determinant bound, derived using empty/full site Schur complements, auxiliary positive scale optimization, and sitewise complementary orthonormal columns, yields the necessary rectangle inequality without factorizing covariance. Tensor primitive volume per column adds and the twelve one-block integer inequalities suffice. An earlier sufficient half-entropy argument fails at 32 copies of index 11, but the stronger determinant estimate passes. This is a conditional finite carrier result rather than evidence the source possesses all the required joint observations.

A distinct marked signed-sum family has a provable obstruction in the natural product metric. Its half-rank normalized squared Gram log-volume first exceeds log 2 at 19 factors. The independent rigorous quadrature bounds are [0.677617, 0.678620] at 18 and [0.696192, 0.697195] at 19. Monotonicity in the factor count establishes this is the first crossing for that metric and the specified family. The dyadic volume correction vanishes for those particular marks; the failure is genuinely metric rather than a missing integral correction. This is not an obstruction to every nonproduct metric or to the source itself. It isolates a new necessary compatibility test, separate from rectangle calibration (§1022).

### VII.2 Compensated second-rank recurrence and the precision-p boundary

For the weighted local Hankel deformation the finite exponent-two mass is the clipped precision curvature 2Λ₂−Λ₁−Λ₃ with the specified normalization. This is an exact ordinary-rank recurrence from three outer endpoint losses. The two interior restoration paths add to the same loss through precision p; after that cutoff the translated digit term cannot be silently removed. Independent exact controls include the characteristic-two precision-three translation difference −21/64 with net curvature 1/64, the characteristic-three opposing terms −1004/6561 and 1008/6561 giving 4/6561, and an odd-prime control with correction −10/9 at precision four. Thus both small-characteristic and odd-prime higher precision require the same discipline.

For the prescribed pulse hypotheses, the signed recurrence must achieve relative cancellation O(K^(-7/32)) across rising intervals. This is a diagnostic target, not an actual disproof. The broad interior rank bound remains open (§1023). In particular none of this changes the attempted census or the distinct unrestricted global comparison question.

All verified developments through §1023, including mathematical failure controls, independent reviews and exact replay hashes, are retained in the combined supplement. Further metric and equivariant-extension candidates are still under independent review.

### VII.3 Exact signed extension obstruction and marked integral compatibility (07:28 ET)

The native two-color one-site example has 48 binary charge dimensions and trivial color-exchange action on charge, but only 24 of those dimensions lift with negative sign in the integral marked span. An abstract comparator with matching scalar invariants admits all 48. The native three-color finite example goes further: each pair has six binary charge dimensions, but the three pair images in the triple coincide at dimension two. Independent subset charge maps cannot be assumed injective. In the two-color tensor family every nonempty complement-stable word selection has precisely negative sign-defect dimension 64^k−40^k and positive defect zero. Under the stated growing-source assumptions this normalized sign defect vanishes uniformly over finite tensor arities, but that statement does not imply the full index charges vanish.

A separately constructed three-line integral diagram agrees under local marked equivalence at all primes, including every finite tensor selection and signed defect, yet admits no single integral marked isomorphism. Its grouped two-copy amplification repairs the obstruction exactly. The example is abstract, not a second native source realization. The resulting necessary and sufficient criterion for finite marked saturated-span transport retains the named input maps, integral relation kernel, and actual embedded saturation subgroup in the rational span modulo the raw lattice. Extending to the ambient lattice additionally requires the integral extension equation for the quotient action. Merely matching the local diagonal actions and scalar data is insufficient (§1024).

The consolidated evidence now runs through §1024. New native charged-residual repairs and stronger metric bounds remain candidates under review; their potential does not change the verified census or the open unrestricted comparison.

## Part VIII — Global comparison frontier, December 26 (08:20 ET)

The new independent audits sharpen what a global extension must preserve. None changes the attempted wider census, the separate marked-support result, or the open unrestricted bridge.

### VIII.1 Metric and copied-rank compatibility

For the specified determinant-one hexagonal product metric, the alternative family first violates the half-rank log-volume calibration at 31 factors. Pointwise joint-site volume tests subsequently give failure by 20; the independently corrected threshold bound is 0.693236 > log 2. The fixed-pair averaged test independently crosses between 19 and 20. These are obstructions in explicitly identified metric/comparator classes, not arbitrary metrics (§§1025,1028).

For the proposed additive tensor-word realization, the stronger 65,536-factor integrated threshold-area argument conditionally rules out arbitrary common grade-mixing metrics: the integrated lower bound exceeds 3.7σ while entropy contributes less than 2.8σ. It requires the designated uniform labels, common label-independent determinant-one site metric and semistable threshold family; the source does not establish these extra premises. A label-dependent inverse-pullback counterexample shows why the restriction matters (§1031).

The source-level copied-rank tests are distinct from those metric arguments. The specified shared alternating table has full first and second join rank one but a generated copied join rank at most 2399/2400. Under the full first coarse join and a generated simultaneous splitter of the three flags, every summand's contrast law must be Gaussian, by replication and the moment root-filter argument. A different opposite-digit refinement passes the earlier outer-staircase necessary test but fails a stronger synchronous copy test: on the 48-cell grid, one-block rank is exactly 1/2 while the independently certified interior compression forces at least 25/48, a gap of 1/48. The generated disjoint-product graph identities suffice; no copied tensor-word presentation or metric assumption is needed. Exact endpoint bounds preserve 339, 294 and 315 interior cells and deliberately omit uncertain boundaries. Both relative coefficient-field identifications are covered; modular minors certify rational rank, not a claim of a prime-field model. The three coarse gates alone and the one-digit alternative remain unresolved (§§1032,1035,1037).

### VIII.2 Native integral repair and ordered versus uncapped quantities

A finite native charge projection admits no equivariant section after including the specified orbit, even though charge projection is onto. A marked residual repair of rank 96 retains the signs and permutations; the earlier section also fails the designated substitution modulo 4. Separate integral repairs give exact rational minimum 43d and integral residual range 49d–77d with a rank-77 construction. Imposing the stronger shared whole multiplication requirement forces a nilpotent projected section and full auxiliary rank 192d, but the source does not force that additional operation. Separate output wires retain their own designated multiplication/substitution and tensor restrictions (§§1026,1029,1030,1033).

For the exact separate power example, six of ten common input dimensions lift; four auxiliary dimensions are necessary and sufficient, with minimum 4d for d ordinary copies. For boundary multipliers b=2a,2a,2a,6a, the lost congruence length is min(h,max(0,k+h−v_p(b))). The simultaneous finite family instead has minimum in [8,64], with 64 necessary for the specified fixed monomial inclusion. Its checked marked substitutions and independent tensor restrictions are not arbitrary contractions. For the growing compressed repair, drift disappears precisely when Σw=o(mL^g) in the specified normalization. Restoring the omitted tied-minimum letters removes drift. The limiting ordered-read comparison uses the upstream CP120-U theorem, including its CP120-V integral-flag hypothesis (not independently audited in this package). The completed residual has almost all the dimension; fixed-modulus readings can vanish while the native uncapped fold diverges as Θ(√m log m). Finite upper estimates do not justify exchanging the precision limit with the uncapped index. No source replacement permission follows (§1036).

### VIII.3 Actual coupled-rank frontier

The weighted Hankel deformation retains two independent tail conditions, with finite mass o(√m) in the prescribed central and outer regions; a pulse would have to reside in the intermediate region. The finite capacity distinction remains 104 versus zero, not a global exclusion. The audited uniform digit errors 3 and 4, corner interpolation bound 4δ(1−δ), and adjacent error 6 require tracking both gains and losses. The conditional positive-pulse propagation is established for the stated controls, but a nonpositive unbounded subsequence for the actual rank process has not been proved (§§1027,1034).

### VIII.4 Status and reproducibility

The combined supplement now includes §§750–1037 with consecutive headings, native receipt SHA-256 hashes, exact controls and independent-review boundaries. In particular the copied-pencil obstruction rules out a proposed extension, not the original coarse-gate problem. New derivative-rank, common-face and symmetric metric candidates are held for independent mathematical review. The four distinct work fronts remain the actual source-level coarse gates, local-to-global rank control, integral compatibility, and metric/price comparison. No claim of global closure, changed census scope or proof of an absolute shtuka construction is made.


## Part IX — Consolidated global frontier through §1099 (December 26, 11:49 ET)

This is an append-only synthesis of the subsequently independently reviewed source-level work. The complete chronological supplement records the exact assumptions, parent and independent replays, failed controls, and archive hashes. The finite census record remains 34,997 attempted and verified exclusions out of 34,998 registered entries, one not attempted; the 28-support implication remains separate. Neither is the unrestricted global comparison.

### IX.1 Actual source score-copy obligations

The completed integral-table tests exclude all six uniform binary twists in the named architecture; the widened crossing exceeds 0.117115050072 whereas a uniform transposition gives 1/12. The unequal C,C,E control survives, so nonuniform alternatives and the original coarse gates remain open (§1047). Subsequent actual interval-rank and primitive joint refinement calculations establish which comparisons survive particular marked operations (§§1066–1068). Most recently the specified 625-copy coherent tower has initial crossing below 0.000531924 and a required independent-copy lower bound above 0.000617037. The strengthened CRT construction retains a discounted lower bound above 0.000539908 at every prime; the original tower argument holds outside finitely many primes. The necessary inequalities use finite formula tests, auxiliary padding and variance concentration; separate triangular minors do not suffice (§1098). These exclude named realizations, not arbitrary refinements of the source.

**Open obligation A:** derive the genuinely joint source gate values and independent-copy relations on the full intended observation language, not just on an imposed architecture. A sufficient construction or incompatible source consequence must use only actual source premises.

### IX.2 Native comparison and exact integral transport

The nine-mark common primitive trim problem reduces to approximate integral conjugacy of derived operators under the pinned chart hypotheses. Primitive-tree transport gives at least 1/3−o(1) relative rank and the exchange reduction reaches 1/2−o(1) for its two operators (§§1053,1055). A positive genuine comparison has vanishing simultaneous loss for the specified common-alphabet, consecutive coprime boxes and m-versus-2m harmonic sites. A separate n-versus-n² setting rules out a stated subpolynomial-spread local circuit class, not unrestricted nonlocal maps (§1061). A nonlocal construction matches seven of nine marks and all simultaneous color permutations approximately, but additional upper marks require coupled block equations (§1062). The separately constructed twelve-mark symmetric upper benchmark remains 11/108+o(1). Bounded-common-tree width forces loss at least 11/84; the quantitative source-dependent clock makes the necessary width diverge, rather than furnishing a bound for every implementing matrix (§§1065,1080–1081).

The exact approximate-extension criterion needs both primitive compatibility and the rational pairing discrepancy. Jointly chosen primal-dual starts avoid the obstruction from independently prepared lists, but the guaranteed normal count is insufficient to establish the desired global result (§§1070,1072,1079). Finite rectangular primitive lifting uses the rational minor gcd and local tests together; a local-only two-line obstruction and its doubled repair show the scope of the criterion (§1085). Independent random flags are not a substitute for the native comparator: the true native pairs have collectively full output span in both directions, even equivariantly, although low-rank and successive bounded-layer maps kill a near-full common domain under the stated clocks (§§1086,1089,1092).

The simultaneous scalar Hom-envelope bound has sharpened from 20K to 14K and then 7K, while the companion-pencil obstruction holds only under a common degree-b annihilator, common testing field and the specified approximation regime (§§1084,1096,1099). These results cannot replace a common ambient witness. The exact joint integral criterion and the actual matching problem remain distinct from independent scalar Hom inequalities.

**Open obligation B:** establish or refute a jointly compatible, genuinely high-rank marked integral transport for the actual difficult native pair, with all named maps, relation kernels, simultaneous color operations and reductions, including nontrivial charge. No local-only, random surrogate or bounded-width theorem fulfills this obligation.

### IX.3 Actual local coupled ranks, valuation and cohomology

Two prescribed pulse profiles are excluded by independent determinant and commutator methods. Differentiating the complete symmetric coupled equations gives the determinant-square annihilator, without division by d or by two in the truncated ring. The uniform guarded mixed-rank estimate u=O(n^(3/8) B^(5/8)) implies B=Ω(n^(11/20)) at the formerly proposed rank scale (§§1049–1050). The finite Smith-order bound (r+1)L_r≤2pk(k−1) uses stable-head subtraction; these formal-series orders are not arithmetic valuation orders (§1055). The actual squarefree-row finite-depth route leaves a positive eventual split fraction greater than 13/255 at its shallow cutoff, while the central interval of half-width .329N controls the actual terminal cohomology within exponentially small normalized error; the terminal central power-law remains unresolved (§§1073,1075).

The corrected incoming degree and actual positive shallow cancellation are established, with exact nested restorations retaining the compensating terms; neither individual greedy gains nor separated status sums control the joint terminal rank (§§1077–1078,1082,1088). The common unused-central deletion has exact multiplicity; late common status pages and the full/common two-cap tails have uniform exponentially small normalized errors in their respective guarded regimes (§§1083,1090,1094). Separating even one fixed low status or replacing the actual pairing with a one-sided rank introduces an exponentially large additive overcount on the normalized scale. The exact surviving difference uses the actual liftable primal/field-dual two-sided pairing, with both endpoints and full subtraction; the local transpose is not the global dual (§§1093,1095,1097).

**Open obligation C:** bound the individual actual central cohomological ranks and their signed paired-grade contributions. A tail estimate, finite field computation, or method-cost obstruction cannot establish the missing central estimate; formal filtration orders also cannot silently become arithmetic valuations.

### IX.4 Metric, charged compatibility and the global bridge

The source comparison must use a single coherent marked structure across the complete operation language, coefficient changes, placements and metric calibration. Earlier fixed integral, moving-prime, coherent packet and actual incidence results determine more necessary conditions (§§1038–1048,1051–1054,1056–1064). For the precise allowed constructions, matched primitive lists, finite-depth transfers and scalar envelope estimates are positive evidence of restricted subtheories; the wider price/charge and global score requirements are not implied. In particular an ordered precision limit does not establish uncapped convergence, and a restriction on a candidate metric, circuit or packet is not a restriction on every source construction.

**Open obligation D:** establish simultaneous physical/metric and charge-compatible realization (or a source-forced contradiction), retaining the actual marked coefficient and operation records. Even successful separate solutions to A–D must then be proven mutually compatible in one comparison; this final integration is the unrestricted global bridge.

No theorem of unrestricted comparison, arithmetic tensor equivalence, or source-to-census exhaustion is asserted. Candidates not independently reviewed are excluded. Negative results and corrected proofs are kept alongside positive ones so the next researcher can reproduce the reasoning rather than restarting the same failed methods.


## Part X — Verified frontier update through §1104 (December 26, midday)

The most recent advances narrow the actual comparison, rather than enlarging the finite census. The registered count (34,997 attempted verified exclusions of 34,998, one not attempted), separate 28-support implication, and open global bridge are unchanged.

**Source-law frontier.** The independently audited aspect theorem applies to every admissible parity table under the pinned copy and opposite-frame tests, including every fixed prime-power depth. Its uniform narrow-side bound is D−F≤h²/(5s)+sφ(L/s), recovering the entire smaller mass in the thin-side limit; one explicit positive window forces over 95.4778% of the input rank. The comparable-width integrated profile has a positive mean-one representation C(a,b)=E min(aZ,b), with normalized center convergence in Lebesgue L¹. This is not a common scalar realization (§1101). A direct independent root-level audit establishes the further scalar floor C(1,1)≥4Q(√(2 log 2))∈(.4780,.4781), and the nonnegative half-incidence defect correction. It preserves an error in the original deterministic-continuation argument for all-scale rigidity; a proposed stop-and-continue repair remains held pending separate review. The proof of the scalar floor and small-scale equality implication is not dependent on the proposed repair. Comparable-width maximality and source realization remain open (§1104).

**Actual central rank.** Exponentially large odd-degree mass confined to |t|<.164r excludes the specified positive smoothing of neighboring cohomological ranks, for sufficiently large even width uniformly over guarded primes; it does not determine either central degree (§1100). More importantly, the exact terminal signed-digit reduction now identifies the two actual endpoint ranks as the kernel and cokernel of one induced map M. The remaining joint target is dim ker M+dim coker M=O(n^(11/16)/Z), with full correction terms kept. The outside-guard independent control yields dimensions 114→70 and rank 65, hence kernel 49 and cokernel 5. Omitting occupied-coordinate transfers destroys square-zero; both the original and separate independent checks detect the failure. The reduction is exact but the estimate is open (§1103).

**Native transport.** Under an additional small-response-cover hypothesis with log cardinality n^(β+o(1)), β<2, the native half-cut orbit forces loss at least arccos(sqrt(β/2))/π asymptotically, including the sharp quarter threshold at β=1. The independent concentration argument works in both transfer directions and over arbitrary replication, moving fields, and finite depths. Neither the original source nor the twelve marks alone require this compressed-response condition; no unrestricted obstruction or transport follows (§1102). A complementary native tag-action/block-convolution candidate and the all-scale rigidity repair remain unpromoted pending independent review.

The resulting research frontier is still the joint source observations, actual simultaneous twelve-mark integral transport, the explicit central map M estimate, and coherent metric/charge/physical-arrow compatibility. These separate obligations must ultimately fit one and the same construction. The material through §1104 is recorded in the chronological supplement with hashes, original and independent replay controls, and failures kept. This is a working manuscript, not a completed theorem of global arithmetic comparison.
