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
