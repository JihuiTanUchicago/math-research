# Queue item 34 (from round 980): algebraic refutations of restriction systems as upper bounds for subrank

## Motivation and position relative to the barriers
Every structural route to (H_F) / (H_R) has failed: support parameters (F129, every characteristic), closed bounds
(F116: anything that also bounds border subrank fails on <2,2,2>, where Q = 2 < 3 = border subrank), short certificates
over a fixed finite field (F126), and over R every fixed threshold is polynomial (R231-R233), so hardness needs growing
thresholds. What remains admissible is a proof that the EXACT restriction system
    R_q(T):  (A x B x C) T = <q>   (q^3 polynomial equations of degree 3 in q(n_1 + n_2 + n_3) unknowns)
has no solution, by an algebraic refutation: a Hilbert-Nullstellensatz identity 1 = sum_i p_i g_i over C, a polynomial
calculus refutation, or a real Positivstellensatz identity -1 = sigma + sum_i p_i g_i (sigma a sum of squares) over R.
These are complete (Q_C(T) < q iff a Nullstellensatz refutation of R_q(T) exists; Q_R(T) < q iff a Positivstellensatz
refutation exists), and they are NOT closed bounds, so F116 does not apply: an infeasible system can have approximate
solutions escaping to infinity and still a low-degree refutation (example: {xy - 1 = 0, y = 0} has the degree-2 refutation
1 = x * y - (xy - 1) although (x, y) = (1/eps, eps) is an approximate solution). Over C or R the refutations are not short
NP witnesses over a finite field, so F126 does not apply either (for 0/1 inputs a polynomial-degree refutation would still
be a coNP-type certificate only if its size were polynomial; degree, not size, is the natural measure here).
Question (C980): for the R136 tensors T_phi of unsatisfiable phi, does R_t(T_phi) have a refutation of degree bounded by
a function of the local structure (for instance constant degree after the symmetry reductions of R220 / slice deletion),
and what is the refutation degree on the test beds <2,2,2> (q = 3, border solutions exist) and <3,3,3> (q = 7, R212)?
A small refutation degree on <2,2,2> would be the first non-closed upper-bound certificate of a degeneration gap computed
mechanically; a growing degree on unsatisfiable gadgets would explain why (H_F) resists local arguments.

## Plan (budget 980-989)
1. Literature: Nullstellensatz / polynomial-calculus degree for tensor problems; Positivstellensatz / SOS for tensor
   rank or subrank (search "Nullstellensatz certificate tensor rank", "sum of squares subrank").
2. Test bed <2,2,2>, q = 3 (36 unknowns, 27 cubic equations): reduce by the symmetry group (GL_2^3 and the cyclic
   symmetry) to a gauge-fixed system; compute a Groebner basis or a degree-d Nullstellensatz certificate over Q / F_p
   (linear algebra in the coefficients of the p_i) for d = 1, 2, 3; compare with R191's split-determinant proof, which
   is itself a short refutation and gives an upper bound on the degree.
3. If feasible, the same for the smallest open (H_F) instance (26 cells, q = 12) restricted by the induced-matching
   structure, and for single claws (F052).
4. Close with either a degree statement (theorem or conditional) or FAILED_APPROACHES.
