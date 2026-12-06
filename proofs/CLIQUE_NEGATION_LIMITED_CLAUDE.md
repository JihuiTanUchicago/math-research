# Negation-limited circuits for Clique via the halving reduction (queue item 50, from round 1117)

Route link. Fischer (1975): every function on n inputs computed by circuits of size s has circuits of size poly(s) with
ceil(log2(n + 1)) NOT gates, so a superpolynomial lower bound for CLIQUE against circuits with log2(n + 1) NOT gates
would give NP not in P/poly. Known (web search, round 1117): Amano-Maruoka (2005): superpolynomial for CLIQUE with at
most (1/6) log log m NOT gates (m vertices); arXiv 2612.00464 (Dec 2026, abstract only): Theta(sqrt(log m)) NOT gates at
the Amano-Maruoka clique size, and more for a monotone NP-complete family via a monotone projection.

## 1. The halving reduction (pequalnp L115544 / L115547, formalised there; restated and re-proved here)

Let C be a circuit of fan-in-two AND, OR gates and NOT gates computing CLIQUE(v, k), with T + 1 NOT gates. Let the first
NOT gate (topological order) read the wire B; B is computed by NOT-free gates, hence monotone. Let f_1 (resp. f_0) be C
with that NOT gate replaced by the constant 0 (resp. 1); both have T NOT gates, and C = f_1 when B = 1, C = f_0 when B = 0.
Hence CLIQUE AND B = f_1 AND B and CLIQUE OR B = f_0 OR B, each a circuit of size <= |C| + 1 with T NOT gates.
Let S be a set of floor(v/2) vertices.
Case A: some k-clique-free graph h with all edges inside S has B(h) = 1. Fix every pair meeting S to its value in h.
Every remaining input x satisfies x >= h, so B(x) = 1, and CLIQUE(x) = [k-clique inside V \ S] (vertices of S have no
edges leaving S and h is k-free inside S). So f_1 AND B, restricted, computes CLIQUE(v - |S|, k) with T NOT gates.
Case B: every k-clique-free graph inside S has B = 0. Fix every pair not inside S to 0. On the remaining inputs (graphs
inside S): if k-free, B = 0 and f_0 OR B = f_0 = C = 0; if not k-free, C = 1 and f_0 OR B >= f_0 = 1 when B = 0 and = 1
when B = 1. So f_0 OR B, restricted, computes CLIQUE(|S|, k) with T NOT gates.
Iterating: a circuit of size s with T NOT gates for CLIQUE(m, k) yields a monotone circuit of size <= s + T for
CLIQUE(floor(m / 2^T), k) (restrictions by constants keep circuits monotone and do not add gates).
Check: brute force of the case analysis for v = 6, k = 3, |S| = 3 with 300 random monotone B and arbitrary f_0, f_1
consistent with CLIQUE: case A in 43 trials, case B in 257, 0 failures (experiments/s33/r1117_halving.py).

## 2. Theorem (R255)

Every circuit over {AND2, OR2, NOT} with T NOT gates computing CLIQUE(m, k) has size >= L_mon(CLIQUE(floor(m/2^T), k)) - T.
With Alon-Boppana (monotone circuits for CLIQUE(n', k) need 2^(Omega(sqrt k)) gates for k <= (n'/log n')^(2/3)/4):
if k <= ((m/2^T)/log(m/2^T))^(2/3)/4, the size is 2^(Omega(sqrt k)) - T. Taking k = (log m)^3:
  circuits computing CLIQUE(m, (log m)^3) with at most log2 m - 4.5 log2 log2 m - O(1) NOT gates need size
  2^(Omega((log m)^(3/2))), superpolynomial;
in terms of the n = C(m, 2) inputs this is (1/2) log2 n - O(log log n) NOT gates, half of Fischer's log2(n + 1). With
k = m^(2 eps/3): T <= (1 - eps) log2 m - O(log log m) NOT gates force size 2^(Omega(m^(eps/3))).
Caveat (important): this exceeds by far the negation bounds reported in the literature found (Amano-Maruoka (1/6) log log m;
arXiv 2612.00464 sqrt(log m) at their clique size), which is surprising for an argument this short. The reduction is
formalised in Lean by the pequalnp project (L115547, "no floor claimed") and re-checked above; the combination with
Alon-Boppana is ours. Either the combination is new, or the stronger bound is known and not visible in the snippets, or
there is an error not yet seen; an independent audit is the priority.
Bearing on P vs NP: direct; the factor 2 gap to Fischer's bound is exactly what separates this from NP not in P/poly.
