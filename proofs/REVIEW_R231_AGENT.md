# Referee report on R231 (real subrank at threshold 2)

Verdict: **correct.** The theorem and both directions of the proof hold, over R and over algebraically closed fields of
characteristic != 2. There are no mathematical gaps. I suggest three small presentation fixes (P1-P3 below); none of them
changes the statement.

## Item-by-item

(a) **Real orbit of <2> is {Delta > 0}.** True, and every real 2x2x2 tensor with Delta > 0 is equivalent to <2>, not
just of rank 2. The rank-2 tensors with Delta = 0 are the degenerate biranks; they are not in the orbit and they have
Delta = 0. The de Silva-Lim citation is right in substance (SIAM J. Matrix Anal. Appl. 30 (2008), Section 7: real
GL-orbit classification of R^{2x2x2}; Delta > 0 is the generic rank-2 orbit and Delta < 0 is the rank-3 "C over R"
orbit). The proof file gives no table or theorem number, though, and I recommend replacing the citation with the
following self-contained argument (P1).

Suppose Delta(S) > 0. Then the binary form det(s S1 + t S2) has two distinct real roots (s_i : t_i).
- Neither R_i = s_i S1 + t_i S2 is 0. If one were, S1 and S2 would be proportional, the form would be a multiple of a
  square, and Delta would be 0.
- So each R_i = u_i v_i^T has rank 1, and the two roots give a basis of the third factor.
- If u_1 and u_2 were parallel (or v_1 and v_2), every element of the pencil would have rank <= 1, so det would vanish
  identically and Delta would be 0.
- Hence S ~ u_1 x v_1 x e_1 + u_2 x v_2 x e_2 with both pairs independent, so S ~ <2>.

The scaling rule is also right: Delta(g.S) = (det g1 det g2 det g3)^2 Delta(S). Numerically, 1571 random tensors with
Delta > 0 all reduced by this construction (0 failures).

(b) **Delta equals the discriminant of det(s S1 + t S2).** Correct. Against Cayley's explicit formula on 2000 random
tensors, the largest difference is 3.6e-14.

(c) **Indefinite restriction to a plane iff indefinite.** Correct. Take u and v with q(u) > 0 > q(v); they are
independent, and on span(u, v) the binary form is indefinite, so its discriminant is positive. The converse is trivial.
- When rank C < 2, the binary form is lambda (linear form)^2 and has discriminant 0. So restricting the search to planes
  loses nothing.
- Over C, a form has a restriction of rank 2 to some plane iff its rank is >= 2. Diagonalize (characteristic != 2) and
  restrict to span(e1, e2).

(d) **Linear spaces of semidefinite forms have dimension <= 1.** The proof is correct. In a plane P = K u (-K), with K
a closed convex cone, K cannot have opening angle < pi. So K contains a line, and PSD intersected with -PSD is {0}, which
is a contradiction. Over C, the analogous fact is also correct: if l1^2 and l2^2 are independent, then l1^2 + l2^2 has
rank 2.

(e) **Multilinear lemma.** Correct.
- If F is identically 0, there is nothing to prove.
- Otherwise fix x with F(x) != 0. The set of y for which every intermediate value
  F(y_1, ..., y_k, x_{k+1}, ..., x_m) is nonzero is Zariski-open, and it is nonempty because it contains x. On this set
  each step stays on the line R F(x), because the partial map in variable k has rank <= 1 and its image contains a
  nonzero point of that line.
- A nonempty Zariski-open set is dense, and "F(y) is in the line" is a closed condition, so it holds everywhere. Over an
  algebraically closed field, use Zariski density instead of continuity.
- The case "image is 0 for generic arguments" just means F = 0, which the first bullet covers.

(f) **Converse and the complex version.** Correct.
- Cauchy-Binet: f_{A,B} = sum det A[:,I] det B[:,J] minor_{I,J}. So every f_{A,B} lies in L. Coordinate choices of A and
  B give each minor, so the f_{A,B} span L. The proof states "image spans L(T)" without this one-line justification;
  adding it is P2.
- If L = R S with S semidefinite (or L = 0), every f_{A,B} is semidefinite, so by (b) Q_R <= 1.
- If dim L >= 2, some f_{A,B} is indefinite by (d)+(e). If L = R S with S indefinite, some f_{A,B} is a nonzero
  multiple of S.
- The complex case runs the same way: the condition becomes Delta != 0, and "semidefinite" becomes "rank <= 1".

(g) **Restriction step.** Complete. If S = (A x B x C)T has Delta > 0, then S = (g1, g2, g3)<2>, so
(g1^{-1}A x g2^{-1}B x g3^{-1}C)T = <2>. The converse is immediate. Q >= k >= 2 implies Q >= 2 by projection.

(h) **Literature.** I found no prior statement of this criterion. Searches turned up only adjacent results:
- Biaggi-Draisma-Eggleston, "Real subrank of order-three tensors" (arXiv:2503.17273).
  - Lemma 4.7 is only a necessary condition: Q >= r forces the projected slice span to meet the Segre variety in at least
    r points, and their Remark 4.8 says the converse fails.
  - Section 4.2 gives a geometric necessary-and-sufficient condition (a diagonalizable r-dimensional subspace), but no
    minors or quadratic-form criterion.
  - For 2x2x2 they use Delta (citing de Silva-Lim), and they give typical subranks 1 and 2 with P(Q = 2) = pi/4.
  - Small caution: their phrase "Q = 2 iff R = 2" for 2x2x2 must be read as "R = 2 with Delta > 0". Degenerate rank-2
    tensors (Delta = 0) have Q = 1. This does not affect R231.
- Christandl-Gesmundo-Zuiddam (arXiv:2212.01668, Theorem 1.10) cover only algebraically closed fields. The registry's
  "consistent with" wording is appropriate.
- Seigal-Sturmfels (arXiv:1609.09245) treat real border rank 2, which is a different question.

So R231 appears to be new as stated. It is elementary, and I would phrase the novelty claim modestly (P3).

(i) **Independent numerics.** Scripts are in experiments/s25/review_r231/.
- check_r231.py tested these tensors, each with random GL changes of basis:
  - the "C over R" tensor embedded in formats 2x2x2, 3x3x3, 2x4x3, 4x4x4 and 3x3x5. Here dim L = 1, spanned by a PSD
    form of rank 2. The criterion and BFGS search for Delta > 0 both say Q_R = 1.
  - W: Q_R = 1, matching.
  - <2>: Q_R >= 2, matching.
  - a 2x3x4 extension with dim L = 3: Q_R >= 2, matching.
  - a 2x2x3 tensor whose single minor-form is indefinite of rank 3: Q_R >= 2, matching.
  - 300 random tensors: 3 mismatches, all of the type "criterion says True, search says False". In each, the best
    normalized Delta found was about 1e-6, right at the search threshold, and two of the three were confirmed on retry.
    These are optimizer and threshold artefacts, settled by the next check.
- certificate_r231.py replaces search with the proof's own construction. On 400 new tensors:
  - For each of the 276 criterion-True cases, it builds an indefinite f_{A,B}, takes C spanned by a positive and a
    negative eigenvector, and checks that Delta > 0 exactly. There were 0 failures.
  - For each of the 124 criterion-False cases, 2000 random restrictions gave a largest normalized Delta of 1.7e-17,
    which is zero up to roundoff.

## Suggested corrections (presentation only)

- **P1.** Replace the bare de Silva-Lim pointer in (a) with the three-line pencil-root argument above, or give a precise
  table or proposition number.
- **P2.** In (c), add the Cauchy-Binet sentence showing that the f_{A,B} span L(T).
- **P3.** In the multilinear lemma, spell out "the set of y with all intermediate values nonzero is a nonempty Zariski
  open set; the condition F(y) in R F(x) is closed". Over algebraically closed fields, say "Zariski density" instead of
  "continuity".

Status recommendation: **PASS (correct)**, with P1-P3 as editorial fixes.
