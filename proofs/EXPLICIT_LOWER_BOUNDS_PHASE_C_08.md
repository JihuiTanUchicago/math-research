# Phase C eighth batch: exclusion of projected rank two

Baseline a8c2bf5d79a18a9312be42a15daedc15feefa3c5; unchanged at pre-archive check. Scope exterior quadratic-product strength only. Ordinary sigma(Q3) remains in {3,4}. New results below apply to arbitrary rank-six lifts, without reference to R034's support.

## LB27. Every whole-group projection kernel is isotropic

Let Q=Σ_a x_a T_a, T_a=Σ_b y_b z_(a+b) w_(a+2b) over binary exterior coefficients and indices modulo 3. Let H be a hypothetical rank-six lift, S its support equipped with its inverse symplectic form, and β the restriction to S of the quadratic projection deleting all x variables. If ker β contained a symplectic pair A,B, complete it to a symplectic basis of S. Then Q=AB+CD+FG. Upon retaining x0 and killing x1,x2, the first two factors become x0 times linear forms, so their product vanishes. The image of Q has strength three by Theorem M (three disjoint cubic triples). Contradiction. Thus ker β is isotropic, for every group by the code symmetries established in LB26.

Consequently if ρ=rank β then the projected alternating rank is r=2ρ−6 (the dual subspace is the symplectic orthogonal complement of ker β, with radical exactly ker β). LB26 gives ρ≥4. In particular (4,4) is excluded analytically.

## LB28. Complete finite exclusion of (ρ,r)=(4,2)

Suppose this case occurs. Complete a basis A,B of the isotropic kernel to a symplectic basis with Q=AC+BD+FG. The pure projections F0,G0 to the nine-dimensional remaining space W are independent and F0G0=0. By the zero-product lemma in LB26 they have combined linear support at most four. (All variables and scalar operations below are over F2.)

For c∈F2³ nonzero, identify x_i with c_i x. Then A becomes x a(c) and B becomes x b(c), where a,b:F2³→W are linear. Write L(c)=span(a(c),b(c)), T(c)=Σ_i c_i T_i. After quotienting W by L(c) the first two products disappear. Comparing the x coefficient of the remaining product gives the necessary condition
$$\overline T(c)=\ell_c\overline F_0+m_c\overline G_0.$$
Consequently γ₂(overline T(c))=0 since F0G0=0, and support dimension ≤6. For the four odd-weight c, the full-height slice test LB24 implies dim L(c)=2 (the support projection is injective). For the three even-weight c, explicitly enumerate zero and every one-dimensional quotient of W, testing both conditions. None passes (see output). Hence all seven L(c) are planes.

### Step 1: all seven slice planes

For each c enumerate every 2-plane of W once by its two smallest nonzero integer bitmasks a<b with a XOR b>b. There are 43435. To test γ₂ after projection, identify γ₂(T) with its dual 3-covector via the volume basis of W. The projected 6-vector in W/L vanishes iff the double contraction of that dual 3-covector by a,b vanishes: choose a basis beginning with a,b and compare the coefficients. The Python program constructs this contraction explicitly. For every passing plane it also performs the exterior projection directly and verifies the divided square vanishes; compute support dimension by the rank of single contractions of the cubic. Accept iff support dimension ≤6. The resulting ordered-pair masks a|(b<<9), all six per accepted plane, are saved to set0..set6 (slice order 100,010,001,111,110,101,011 in coordinate notation).

For coordinate T_i, the classification has an analytic proof: the dual 3-covector is the sum of disjoint triple volumes, so double contraction vanishes iff the two projections of a,b into each triple are dependent. If exactly two triple blocks have nonzero projections, L is the direct sum of two lines (3*7²=147 choices), and the quotient cubic has support three. If all three blocks have line images, choose the three lines (7³ choices); L is a plane in their sum with defining normal of weight two or three (weight one would remove a block projection). Normals of weight two give quotient support five (3*343 choices), weight three support seven (343 choices). This agrees with the exact enumeration.

The other slice results are in the output. The four odd-weight ordered-pair constraints admit 3624250608 ordered maps (Walsh-Hadamard integer convolution on F2^18; the sum of products of four Fourier transforms divided by 2^18 counts triples satisfying their XOR constraint). For the complete seven constraints, enumerate coordinate pairs x,y,z in the first three sets and require x^y, x^z, y^z in the three corresponding even sets and x^y^z in the all-ones set. Normalize the first ordered basis to the two smallest nonzero vectors of its plane by a common GL2(F2) change of A,B (compensate on C,D). Each orbit has size six since the first coordinate images are independent. Bitset intersections enumerate every normalized triple satisfying the seven conditions, 106812, i.e. 640872 ordered maps. None of these counts is a count of actual decompositions.

### Step 2: a common decomposable pure factor

On span(F0,G0) the divided square is linear because F0G0=0; its image lies in the at-most-one-dimensional degree-four space of their common linear support. Hence a nonzero element has divided square zero, and has rank two by alternating normal form. Change the last symplectic pair by GL2(F2) to write F0=uv, G0=us+vt. The latter expression follows from F0G0=0 by looking at coefficients in a basis beginning u,v. Let M=span(u,v). This single plane is shared by every slice.

For a particular quotient W/L and its image M', the following test is necessary and is sufficient for the individual quotient to admit *some* projected second pure factor, without enforcing consistency between different quotients. If dim M'=2, choose basis u',v' of M' and a complement W'. Write the cubic as u'v'ℓ + u'P + v'R + T_pure, with P,R in Λ²W'. Since the projected second factor has form u's'+v't', one must have T_pure=0 and P,R share a common linear factor m' in W'. This is equivalent to existence of a nonzero m' with m'P=m'R=0, including zero P or R: the annihilator of multiplication by a nonzero vector consists of its multiples in the exterior algebra. Conversely write P=m's', R=m't', and take the projected second factor u's'+v't'. If both zero, any nonzero m' suffices. If dim M'=1, F0' vanishes and the remaining G0' is divisible by the image line, so the nonzero cubic is decomposable and contains that line. If dim M'=0 the cubic vanishes. Our enumerated cubics are all nonzero, so this case never passes.

The common.cpp program computes this exact test for every accepted L(c) and every possible M (43435). It uses coordinates of W/L in seven dimensions, precomputed basis changes on all 2667 planes, and a precomputed linear annihilator table for all 1024 quadrics in a five-dimensional complement. For each of the 106812 normalized maps it intersects the seven sets of allowable M. Exactly 36 maps survive, with 72 (map,M) combinations. All are saved to common-records.txt.

### Step 3: the same G0 must work in all quotients

For each of the 72 combinations, fix a basis u,v of M, extend to a basis u,v,e1,...,e7 of W, and enumerate all G0 modulo span(uv) in M W. Precisely 2^14−1 nonzero classes are possible (coefficients of u ei and v ei); adding uv does not change any of the necessary slice image tests. This is complete because F0,G0 independent and G0 in M W. For each class and each c, test by exact elimination whether overline T(c) belongs to Wbar overline F0+Wbar overline G0. The complete.cpp program performs this in degree three in seven variables, first reducing by Wbar F0 and then solving the image membership for Wbar G0. The counts before and after the seven successive tests are:
$$1179576,\ 7488,\ 36,\ 36,\ 0,\ 0,\ 0,\ 0.$$
Thus no common G0 passes, even before imposing the remaining bidegree equations of Q. The independent sparse-set exterior routine verify.py checks all 36 survivors of the three coordinate tests: all three pass and the all-ones slice fails in every case. No solver, random sampling or unverified rank estimate is used in the exclusion.

By code coordinate permutations (LB26), the result applies to deletion of any group, not just x. Hence every rank-six lift must have (ρ,r)=(5,4) or (6,6) after every whole-group deletion. This is an unconditional finite result given the preceding lemmas and the exhaustive code; independent full external audit remains pending.

## Limits and next direction

The ordinary interval 3≤σ(Q3)≤4 is NOT closed. The two remaining classes have larger pure kernel lifts of ranks four and six; no inference from the smaller classes to those cases. In particular R034's four-product witness is not used as a restriction or as evidence of global minimality. The four-dimensional common-generator parameter κ of LB25 remains 4 or 5. No general superlinear bound or O(p) construction established. Next study rank-four pure lifts, especially the case of a single kernel direction, and exploit the same all-slice constraints. Do not use number of excluded structural cases as a percentage progress measure.

## Auditor revision (2026-12-04, second AI audit, run 17)

No statement changed. Details: audits/AUDIT_EXPLICIT_LOWER_BOUNDS_PHASE_C_08.md.

1. (Clarification, LB28, the slice identity.) An element A of ker beta may
   contain monomials x_i x_j in addition to the terms x_i a_i; under the
   identification x_i -> c_i x these become c_i c_j x x = 0, so A does
   become x a(c) with a linear in c. Writing F = F0 + x f + ..., G = G0 +
   x g + ... after the identification, the x coefficient of the equation is
   T(c) = a(c) C0 + b(c) D0 + f G0 + g F0, which gives the displayed
   condition modulo L(c) with l_c = g, m_c = f.
2. (Invariant form of the Step 2 test.) In W/L with u', v' the images of
   u, v and T' the image of T(c): if u', v' are independent the test is
   "u'v'T' = 0 and the kernel of m -> (m u'T', m v'T') has dimension at
   least 3" (the kernel always contains u', v'); if they span a line
   <w>, the test is "wT' = 0 and T' has support dimension 3". This is
   the form used in the independent reproduction; it needs no choice of
   complement.
3. (Independent reproduction.) All finite data used by the proof were
   reproduced from the text by audits/scripts/audit_lb_phase_c_08.c and
   audit_lb_phase_c_08.py: the seven support histograms, no admissible
   quotient by 0 or a line for the three even slices, 106812 normalized
   maps, 36 maps with a common M and 72 pairs (map, M), and the counts
   1179576, 7488, 36, 36, 0. Planted positive controls pass the tests of
   Steps 1 and 2. The count 3624250608 (not used by the proof) was not
   reproduced.
