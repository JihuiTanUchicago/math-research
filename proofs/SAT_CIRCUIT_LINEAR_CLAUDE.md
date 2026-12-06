# Explicit circuit lower bounds for SAT at length n (queue item 48, from round 1111)

Route link. SAT is NP-complete; a superpolynomial circuit lower bound for SAT is equivalent to NP not in P/poly, and
explicit lower bounds for SAT itself (as a language of strings) are the most direct form of progress. The pequalnp
project (open-goat/pequalnp-proofs, recheck round 1111, commit 277e19e) proves, for its encoding encodeCNF (bit pairs:
[true, d] a digit, [false, true] end of literal, [false, false] end of clause; a literal is its polarity digit, then the
binary digits of the variable index without leading zeros), that circuits of fan-in-two AND, OR, NOT gates (NOT gates
counted) deciding SAT need at least 6q - 1 gates at length 6q (L039), 5k + 1 gates at length 4k + 2 (L041, ratio 5/4), and
that no size bound 0.99 n + c works for all n (L040). The best known explicit lower bounds for any function are about
5n in the basis with free negations (Iwama-Lachish-Morizumi-Raz) and 3.1n in the full binary basis (Li-Yang 2022).

## 1. Round 1111: the data-density barrier for template lower bounds (lemma)

A template is a fixed string skeleton in which some positions carry data bits b (or their negations) and all other
positions are constants; SAT restricted to the template is a function f(b). If C decides SAT at length n with s gates,
then f has a circuit with s + (number of negated data positions) gates. Hence a lower bound L(f) for f gives
s >= L(f) - #neg, and the ratio s/n is at most about (L(f)/m) * (m/n), where m/n is the data density of the template.
Density bounds from the encoding: every digit sits in a pair whose first bit is the marker true, so m <= n/2; a
literal carries one polarity digit and at least 4 bits, so templates whose data are polarities only have m <= n/4;
an index with b digits has a fixed most significant digit 1, so it carries b - 1 data bits in 2b + 4 positions.
Consequently: a template lower bound beats the pequalnp ratio 5/4 only if the template function needs more than
5 gates per polarity data bit, or more than 5/2 gates per index data bit (asymptotically), or uses the marker and
delimiter bits themselves as hard inputs (malformed strings are not in SAT, so the circuit must check them).
Since 5 gates per input bit is about the best known explicit lower bound in this basis, polarity-only templates cannot
beat 5/4 without new gate-elimination results; the promising direction is to make the well-formedness check itself
expensive (every marker bit must be read, and a malformed position changes the answer from "sat" to "not in SAT").

Plan for the item: (a) compute exact minimum circuit sizes of SAT at small lengths (n <= 10) in the {AND, OR, NOT}
basis with NOT counted, to see the true ratio for small n; (b) a gate-elimination argument that charges the marker bits
of a satisfiable skeleton (each marker substitution kills membership) together with polarity bits.
Bearing on P vs NP: direct (explicit lower bounds for SAT), constants only.

## 2. Round 1112: exact data for small n; literature check

Exact computation (experiments/s32/r1112_satmin.py, r1112_out.txt, r1112_n10.txt): decoding all strings of length n by
encodeCNF and deciding satisfiability: SAT_n is empty for n = 2, 4 (the shortest formula with a literal needs 6 bits; the
empty clause alone, 2 bits, is unsatisfiable); |SAT_6| = 2 (depends on 5 bits), |SAT_8| = 2 (depends on 7 bits),
|SAT_10| = 8. Exact minimum circuit sizes over {AND2, OR2, NOT} with NOT counted (CNF encoding of circuit existence,
CaDiCaL via pysat): n = 6: 5 gates; n = 8: 7 gates (ratio 0.83, 0.88). For n = 10 the size-9 instance did not finish in
about 500 s. At these lengths the language is tiny (a few strings), so small-n data says little about the asymptotic
ratio; pequalnp's L039 (6q - 1 at length 6q, q >= 2) is consistent with n = 6 (5 = 6 - 1).
Literature (web search): the best explicit lower bounds remain linear: 3.1n - o(n) in B2 for affine dispersers (Li-Yang,
STOC 2022, ECCC TR21-023), and 5n - o(n) in U2 / the De Morgan basis counting only AND, OR gates (Iwama-Lachish-
Morizumi-Raz; Iwama-Morizumi, MFCS 2002). In pequalnp's basis NOT gates are counted, which can only raise counts.
Conclusion for the item: exact search is limited to n <= 8 (the language is nearly empty there); progress must come
from a gate-elimination argument on the encoding (Section 1 plan (b)).

## 3. Round 1113: why 5/4 is the natural limit; item 48 closed

(a) Trivial bound. If a function depends on all its n inputs, every circuit of fan-in-two gates needs >= n - 1 binary
gates (each binary gate merges two components of the input-gate graph). The exact minima of round 1112 meet this:
SAT_6 depends on 5 bits and needs 5 gates, SAT_8 on 7 bits and needs 7 gates; pequalnp's L039 (6q - 1 at length 6q) is
the same n - 1 bound.
(b) Where 5/4 comes from. Under encodeCNF a literal of variable 0 occupies 4 bits ([true, p, false, true]) and carries
one polarity data bit; the other three are markers that every circuit must read but that a template fixes. Gate
elimination charges gates per substituted input; the classical charge for "essential" inputs in the De Morgan / U2
setting tops out at 5 gates per variable (Iwama-Lachish-Morizumi-Raz, Iwama-Morizumi: 5n - o(n), the best explicit
bound known in U2). Charging 5 gates to each polarity bit and nothing extra to the three markers gives 5 gates per 4
bits, i.e. the ratio 5/4 of pequalnp's L041. To exceed 5/4 one must either (i) charge more than 5 gates per data bit,
which would improve the best explicit lower bound for any function in this basis (a frontier result), or (ii) charge
the marker bits beyond the trivial one gate each. For (ii), a marker substitution that kills membership turns the
function into the constant 0 on that subcube, which in gate elimination removes the gates depending on that input but
gives no recursive gain (the restricted function is trivial), so markers contribute about one gate each, and the
weighted average (5 + 3 * 1) / 4 = 2 per bit is an upper estimate of what this charging can give only if markers could
be charged one gate each on top of the polarity charge; the restriction structure (killing substitutions end the
induction) prevents charging both in one induction.
Conclusion: within gate elimination, the ratio 5/4 for SAT under encodeCNF is tied to the known 5n frontier; an
improvement is a frontier-level problem with only constant-factor payoff and no leverage on superpolynomial bounds.
Item 48 closed (FAILED_APPROACHES F141).
