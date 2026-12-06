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

## 3. Round 1118: known, wrong, or new? (outcome) and the source of the factor 2

Re-derivation from scratch (looking for hidden assumptions): the first NOT gate in topological order reads a wire computed
by AND/OR gates only, so B is monotone in the inputs; replacing that NOT gate by a constant gives circuits with one NOT
gate fewer, of the same size, and C = f_1 on {B = 1}, C = f_0 on {B = 0} pointwise; NOT gates may have any fan-out (only
the gate count matters); restrictions are substitutions of constants and keep the remaining circuit's later NOT gates
reading functions of the free inputs, so the induction applies to the restricted circuit. Fischer's theorem is stated for
the same model (AND, OR, NOT gates, size = gates, log(n+1) NOT gates suffice with polynomial overhead). No gap found.
Literature (web search, round 1118): Amano-Maruoka (MFCS 1998 / SIAM 2005): CLIQUE with <= (1/6) log log m NOT gates;
Jukna (note "Superpolynomial lower bounds for circuits with almost maximal number of negations"): some explicit monotone
functions in P need superpolynomial size with log n - O(log log n) NOT gates; Koroth-Sarma (ECCC TR14-072) quote a bound
with log n - 16 log log n negations (for such functions); Rossman (2015): NC^1 with about (1/2) log n negations;
arXiv 2612.00464 (abstract): Theta(sqrt(log m)) NOT gates for CLIQUE at the Amano-Maruoka clique size and "more NOT
gates" for CLIQUE via a monotone projection from an NP-complete family (number not visible). So: negation bounds of order
log n are known for functions in P (Jukna), and R255 transfers this order to CLIQUE with constant 1/2; whether
2612.00464 already reaches c log n for CLIQUE could not be determined from the abstract. Status: no error found; novelty
for CLIQUE uncertain (possibly overlapping 2612.00464 or folklore around Jukna's note).
Source of the factor 2. Each NOT gate halves the vertex set, i.e. keeps one quarter of the n = C(m,2) inputs. For any split
by a vertex set S of size s, case A keeps the pairs inside V \ S, case B the pairs inside S, so the worst case keeps
min((m - s)^2, s^2)/2 pairs, maximised at s = m/2; vertex-based splits (also for k-partite clique instances) therefore cost a
factor 4 of inputs per NOT gate, giving (1/2) log n. Reaching log n - O(log log n) for CLIQUE needs a split that keeps half
of the inputs per NOT gate, i.e. an edge-based family of monotone sub-instances of CLIQUE on which both cases of the
dichotomy leave a clique instance of half the input size; this is the open part of item 50 (C1118).

## 4. Round 1119: the general dichotomy lemma and why edge splits do not obviously beat the factor 4

General dichotomy lemma. Let F be monotone on inputs X = P1 u P2, C a circuit for F whose first NOT gate reads the
monotone B, and H a family of assignments h to P1 with F(h, 0) = 0. Either (A) some h in H has B(h, 0) = 1; then with P1
fixed to h, f_1 AND B computes F(h, .) on P2 with one NOT gate fewer; or (B) B(h, 0) = 0 for every h in H; then on the
domain D = H u {h : F(h, 0) = 1} of assignments to P1 (with P2 = 0), f_0 OR B computes F(., 0). (Proof: as Section 1.)
For a negation-limited lower bound, both outcomes must contain a hard instance: every F(h, .) with h in H (the adversary,
i.e. the circuit, chooses h) and F(., 0) on D.
Vertex splits (Section 1): P1 = pairs meeting S, H = k-free graphs inside S, D = graphs inside S; outcome A is CLIQUE on
V \ S, outcome B is CLIQUE on S; balancing gives a quarter of the inputs in both outcomes, and no choice of |S| does better.
Edge splits. To keep half of the inputs in outcome B, D must contain all assignments of a set P1 of about n/2 pairs that
carries a clique instance (e.g. all pairs among vertex sets U_i of size t/sqrt(2) in a k-partite instance with classes of
size t). Then H must contain the k-free graphs of D, and outcome A must be hard for every such h. But P2 then consists of
pairs with an endpoint outside the U_i, and an adversarial k-free h on the U-part can contain (k-1)-cliques; with them,
F(h, y) becomes true as soon as y adds one suitable vertex adjacent to such a (k-1)-clique, i.e. F(h, .) is an OR of small
monotone terms, which has polynomial monotone size. So the hardness of outcome A is destroyed unless H forbids large
cliques in h, and forbidding them shrinks D (outcome B) back towards the vertex-split situation. This is the obstruction;
it is not a proof that every split loses a factor 4 (FAILED_APPROACHES F143 records the attempt).
Comparison with Jukna's log n - O(log log n): his functions (in P) presumably admit splits keeping half of the inputs in
both outcomes; CLIQUE's vertex structure does not, which is why the method gives (1/2) log n for CLIQUE.
