# sigma(Q_3): 3 or 4? Status after round 335 (Claude research session)

\(Q_3=\sum_{a,b\in\mathbb F_3}x_ay_bz_{a+b}w_{a+2b}\), 12 variables. Known:
\(3\le\sigma(Q_3)\le4\) (LB09; R034). This note records what was learned
in round 335. Nothing here is a proof of either value.

## Facts established (all by verified SAT witnesses or elementary algebra)

1. **One variable at a time is linear.** If \(Q'=Q|_{x_2=0}=\sum_{i\le t}A_iB_i\)
   on the remaining 11 variables, then decompositions of \(Q\) restricting
   to it are exactly \(\sum(A_i+x_2c_i)(B_i+x_2d_i)\) with linear forms
   \(c_i,d_i\), and the condition is the LINEAR system
   \(\iota_{x_2}Q=\sum_i(c_iB_i+d_iA_i)\). Hence
   \(\sigma(Q)\le t\) iff some \(t\)-product decomposition of \(Q'\) with
   factor space \(U\) satisfies \(\iota_{x_2}Q\in U\cdot V'\) (cubic part of
   the ideal of \(U\)). The same holds for any variable and any quartic.
2. \(\sigma(Q_3|_{x_2=0})\le3\): a 3-product decomposition on 11 variables
   exists (found in 6.5 s; `r339.py`). So the obstruction, if any, appears
   only with all twelve variables.
3. Relaxing by \(x\)-degree: the equations with at most one \(x\) variable
   are satisfiable with \(t=3\); adding the 108 equations with two \(x\)
   variables makes the instance undecided.
4. The restricted problem \(x_1=x_2=0\) (tight case of Theorem M) has no
   rigid structure: sampled solutions have linear-part spans of dimension
   4, 5 and 6.

## Why a decision is hard

- **Counting.** The system has \(2t\binom{12}{2}=396\) unknowns and
  \(\binom{12}{4}=495\) equations for \(t=3\); for \(t=4\) it has 528
  unknowns. The generic strength in dimension \(n\) is about
  \((n-2)(n-3)/24\), which is 3.75 at \(n=12\). So \(t=3\) is overdetermined
  by about 99 equations and \(t=4\) underdetermined; a form in general
  position has strength 4 here.
- **Caps.** Every lower-bound method in the archive is capped at
  \((n-1)/3\) (LOWER_BOUND_METHODS_NOTES.md), i.e. at 3 for \(n=12\).
  And \((n-2)(n-3)/24>(n-1)/3\) first holds at \(n=12\). So
  "\(\sigma(Q_3)\ge4\)" is the SMALLEST possible instance of the problem the
  program is about: a strength lower bound beyond all known methods.
- **Solvers.** CryptoMiniSat finds the \(t=4\) solution in 0.6 s but does
  not refute \(t=2\) in 60 s, although \(t=2\) is impossible by a short
  argument (Theorem M). Refuting \(t=3\) by a general solver is therefore
  not a matter of minutes.

## Assessment (not a result)

Evidence favours \(\sigma(Q_3)=4\): the count above, and \(t=3\) remaining
undecided with three solvers (own CDCL, CaDiCaL, Glucose, CryptoMiniSat)
that solve \(t=4\) quickly. No proof.

## Ways forward

(a) A proof of \(\sigma(Q_3)\ge4\) would be a new lower-bound technique at
the first size where one is needed; fact 1 gives a clean target: show that
for every 3-product decomposition of \(Q'\) the cubic \(\iota_{x_2}Q\) is
outside \(U\cdot V'\).
(b) Exhaustive search organised by fact 1 and the \(x\)-grading, with
symmetry reduction; cost unknown.

## Correction (round 336) of the section "Why a decision is hard"

The counting paragraph above is wrong; the correction was supplied by the
owner (from the ChatGPT session) and checked here.

- The unknown count must be taken modulo the change of factor basis
  (\(Sp(2t,2)\)): the variety of lifts of rank at most \(2t\) in
  \(\Lambda^2E\), \(N=\dim E\), has dimension \(D_t=t(2N-2t-1)\). For
  \(n=12\) (\(N=66\), target dimension 495): \(D_3=375\), \(D_4=492\),
  \(D_5=605\). So even four products do not fill the space: a uniformly
  random form in 12 variables has \(\sigma\ge5\) with probability
  \(>3/4\), and \(\sigma\le3\) with probability \(<2^{-119}\). The
  statement "a form in general position has strength 4 here" is false.
- For \(n=11\): \(D_3=3(110-7)=309<330\). So forms with \(\sigma\ge4\)
  already exist in 11 variables, while the caps give at most 3 there. The
  first dimension beyond the caps is therefore 11, not 12. (For \(n=10\):
  \(D_2=170<210\le D_3=249\), generic strength 3, equal to the cap.)
- These are statements about random forms. \(Q_3\) has nine monomials and
  a large symmetry group; no probability for \(\sigma(Q_3)=4\) follows.
  The "assessment" paragraph above should be read as an opinion without a
  quantified confidence.
- Also noted: \(\sigma(Q_3|_{x_2=0})=3\) exactly (it still contains a
  slice of strength 3), and the equivalent form can be stated without
  factor bases: \(\sigma(Q_3)=3\) iff there is a 6-dimensional
  \(U\subseteq\Lambda^2\mathbb F_2^{11}\) with
  \(Q'\in\mu(\Lambda^2U)\) and \(\iota_{x_2}Q_3\in U\cdot\mathbb F_2^{11}\).

## Division of work agreed in round 336 (owner's proposal)

ChatGPT session: classify the pure kernel lifts of rank four and six that
remain after LB25 to LB28 (cases \((\rho,r)=(5,4),(6,6)\)). Claude
session: the complete decision procedure from pure data, using the linear
extension principle. Interface:

**Input:** the pure parts (pairs avoiding the deleted group) of a
symplectic basis \(A_1,B_1,A_2,B_2,A_3,B_3\) of a hypothetical factor
space: six quadrics on the nine remaining variables with
\(\sum F_iG_i=0\). **Output:** whether they extend to a 3-product
decomposition of \(Q_3\). Given the pure data, the degree-one parts solve
three LINEAR systems \(T_a=\sum_i(a_{i,a}G_i+b_{i,a}F_i)\) (54 unknowns,
84 equations each); their solution spaces are affine spaces over the
linear syzygies of the pure factors; the degree-two equations are then
bilinear in the few remaining parameters plus linear terms, and degree
three is linear. So each pure datum is decided by linear algebra and a
small residual search.

Data of this round (`experiments/a-strength/r340.py`, CryptoMiniSat):
with the pure part of \(A_1\) forced to zero (this covers case (5,4) for
deletion of \(x\)), the equations of \(x\)-degree at most one are
satisfiable (92 s); the full system is undecided at 120 s. So in case
(5,4) too, the contradiction, if there is one, needs the degree-two
equations.

## Pure-data pipeline available (round 336)

`experiments/a-strength/r341.py`, function `pipeline(FG)`: input a list of
\(t\) pairs of 36-bit masks (quadrics on \(y_0..w_2\), pairs in
lexicographic order) with \(\sum F_iG_i=0\); output YES (with factors,
verified by multiplication), NO (with the stage that fails), or UNKNOWN.
Tests: the pure data of two different 4-product decompositions give YES;
a perturbed datum gives NO; two \(t=3\) candidates taken from solutions of
the \(x\)-degree \(\le1\) relaxation (one of them in case (5,4)) give NO in
under a second (syzygy dimensions 12 and 17). So each pure datum is
decided immediately; what remains for \(\sigma(Q_3)\) is a COMPLETE list
of pure data (rank-four and rank-six kernel lifts on nine variables whose
ideal contains \(T_0,T_1,T_2\) in degree three), up to the symmetries.

## Owner instruction: FROZEN

3 ≤ σ(Q₃) ≤ 4，倾向 4；已排除交叠维数 ≥ 2 的情形、秩零与秩二纯 lift、秩四纯核 b = 0 分支的三维收缩像；剩余情形见归档。The decision is frozen, including all remaining cases. Existing evidence remains available; do not resume the Q3 decision. The user asks only to generalize R034's constructive mechanism to larger primes, see [R034_GENERALIZATION_01.md](R034_GENERALIZATION_01.md). Please archive the exact second independent four-product solver witness if its coefficients are available; the log alone does not recover it.


## Auditor revision (2026-12-04, second AI audit, recurring audit session)

Remarks only; no statement of this note is changed.

1. Correction section, "(For n = 10: ... generic strength 3, equal to the
   cap)". The dimension count \(D_2=170<210\le D_3=249\) proves only that
   most forms in 10 variables have strength at least 3. It does not prove
   that strength at most 3 is generic over \(\mathbb F_2\) (the map from
   lifts of rank at most 6 need not be nearly surjective). Read "generic
   strength 3" as a heuristic.
2. Same section, basis-free form "\(\sigma(Q_3)=3\) iff there is a
   6-dimensional \(U\) with \(Q'\in\mu(\Lambda^2U)\) and
   \(\iota_{x_2}Q_3\in U\cdot\mathbb F_2^{11}\)". The direction "if" uses
   \(\sigma(Q')\ge3\): then every \(T\in\Lambda^2U\) with \(\mu(T)=Q'\) has
   rank exactly 6 and support \(U\), so a symplectic basis of \(T\) spans
   \(U\) and fact 1 applies. For a general quartic the statement is false
   as written when the lift has rank at most 2 less than \(2t\) (two
   spare directions \(u,u'\) of \(U\) would need a product \(uu'\)).
3. The exact counts over \(\mathbb F_2\) behind "probability > 3/4" and
   "< 2^{-119}" were recomputed from the number of alternating matrices
   of given rank: 0.1813 and \(0.72\cdot2^{-119}\). Both witness files of
   four products multiply back to \(Q_3\).

Not re-run: every SAT computation (facts 2, 3, 4; r339 to r341). Details:
[audits/AUDIT_Q3_NOTES.md](../audits/AUDIT_Q3_NOTES.md).
