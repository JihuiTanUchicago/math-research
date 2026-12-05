# Referee report: Round 953, Lemma A and Theorem R224 (TERM_RANK_F2_CLAUDE.md)

**Verdict: correct.** Lemma A and Theorem R224 (a), (b), (c) are all correct as stated. I found no gaps that need fixing. Two optional improvements are listed at the end: a sharper version of (a) and (b), and a tightening of one remark.

Scratch check: /home/claude/scratch/rev224.py (runs in under a minute).

## Lemma A

- **Case where every two cells share at least two coordinates.** Two distinct cells share exactly two coordinates, so after renaming take u = (a,b,c) and v = (a,b,c') with c != c'. Suppose a cell w has (w1,w2) != (a,b). Then w differs from u in coordinate 1 or 2, so agreeing with u in two coordinates forces w3 = c. Agreeing with v in two coordinates forces w3 = c' in the same way. Both cannot hold, so every cell has the form (a,b,.). Families with 0 or 1 cells are trivially stars. Correct.
- **Case where some u, v share exactly coordinate 1.** Then b != b' and c != c'. An off-a cell w must satisfy (w2 = b or w3 = c) and (w2 = b' or w3 = c'). The only consistent choices are (b,c') and (b',c). Two off-a cells of different types differ in coordinates 2 and 3, so they share a coordinate only if their first coordinates agree. Correct. Two off-a cells of the same type always share coordinates 2 and 3.
- **One type only, say (x,b,c').** Any on-a cell must meet an off-a cell outside coordinate 1, so y = b or z = c'. Every cell then agrees with p = (a,b,c') in at least two coordinates, so Z lies in M(p). Correct.
- **Both types occur.** Take any type-1 cell (x,b,c') and type-2 cell (y,b',c). They must satisfy x = y, so all off-a cells share one first coordinate d. An on-a cell must satisfy both disjunctions, so (y,z) is (b,c) or (b',c'). Z therefore lies in the even cube on {a,d} x {b,b'} x {c,c'}. Correct.
- **Computer check.** I re-ran the classification independently on all maximal intersecting families in [m]^3 for m = 2, 3, 4 (16, 90 and 508 families). Every one lies in a star, an M(p) or an even cube; there were 0 failures.

## Theorem R224

- **Star.** The tensor has slice rank 1, and subrank is at most slice rank, so Q <= 1. Correct.
- **M(p) is a restriction of W.** Write p = (a,b,c'). The cells of M(p) are p, the cells (x,b,c') with x != a, the cells (a,y,c') with y != b, and the cells (a,b,z) with z != c'. The decomposition T = x(x)e_b(x)e_c' + e_a(x)y(x)e_c' + e_a(x)e_b(x)z, with t_p put into z, reproduces T exactly.
  - The maps e0 -> e_a, e1 -> x (and the analogous maps for the other two factors) are arbitrary linear maps. Restriction does not require them to be injective, so the argument holds when x, y or z is 0.
  - Then Q(T) <= Q(W).
- **Q(W) = 1 over every field.** A restriction W -> <2> between 2x2x2 concise tensors must use invertible maps, so it would make W and <2> GL-equivalent. That is impossible: the slice pencil of W has determinant -lambda^2 and contains only one rank-1 point, while the pencil of <2> contains two. Brute force over F2 and F3 confirms Q(W) = 1.
- **Every three cells of an even cube lie in a majority family.** The triple lies in M(p) where p is the antipode of the missing cell (the corresponding cell of the odd cube). All four cases were checked. Any two cells of an even cube share exactly one coordinate, so a two-cell support lies in a slice. Correct.
- **F2[Z/2] identification.**
  - Relabelling each factor maps any even cube onto {(0,0,0),(0,1,1),(1,0,1),(1,1,0)}, which is the support of (g,h,gh) for Z/2.
  - In the basis 1, e = 1 + g over F2 we have e^2 = 0, so the cells are (0,0,0), (0,1,1), (1,0,1). These lie in M((0,0,1)) and form W after swapping 0 and 1 in the third factor.
  - The change of basis is invertible, so Q is unchanged and Q = 1. Brute force over F2 confirms Q(full cube) = 1.
  - Over F2 the only nonzero coefficient is 1, so "arbitrary coefficients" is no extra case. Correct.
- **Statement (a) and its hypothesis.**
  - (a) is true as stated: by Lemma A, an intersecting support that is not a full even cube lies in a star or some M(p).
  - Note that a star or M(p) never contains a full even cube. An even cube needs 4 cells that pairwise share exactly one coordinate, and M(p) holds at most 3 such cells. So "contains a full even cube" is equivalent to "is exactly a full even cube".
  - The hypothesis is sufficient but not necessary; see the sharpening below.
- **(c) is correct.** In characteristic != 2 the all-ones cube is F x F, so Q = 2. Brute force over F3 confirms this.

## Optional improvements (not errors)

1. **Exact criterion for a full even cube.** Let the cube have coefficients alpha, beta, gamma, delta.
   - Scaling the basis vectors leaves alpha·delta/(beta·gamma) unchanged up to squares. Normalising three coefficients to 1 gives the slice pencil [[mu, nu], [nu, lambda·mu]], where lambda = alpha·beta·gamma·delta modulo squares.
   - The determinant of this pencil is lambda·mu^2 - nu^2.
   - So Q = 2 if and only if char F != 2 and alpha·beta·gamma·delta is a nonzero square in F. Otherwise Q = 1: the tensor is either F(sqrt lambda), a field, or W.
   - Brute force over F3 matches exactly for all 16 coefficient patterns: Q = 2 precisely when the product is 1 (a square). For example, coefficients (1,1,1,-1) over F3, Q or R give Q = 1.
   - Consequently **(b) holds over every field of characteristic 2**, not just F2. In characteristic 2, lambda·mu^2 - nu^2 is either a square of a linear form or irreducible, so it never has two distinct roots.
2. **The closing remark.** It says the cube tensor "is W exactly when 2 = 0". Over a non-perfect field of characteristic 2 with lambda not a square (for example F2(t) with lambda = t), the tensor is the inseparable extension F(sqrt t) rather than W. It still has Q = 1. Suggested wording: "Q = 1 exactly when 2 = 0 or the product of the coefficients is a non-square".

## Required fixes

None. Improvements 1 and 2 are optional.
