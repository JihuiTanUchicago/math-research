# Explicit circuit lower bounds for SAT at length n (queue item 48, from round 1111)

Route link. SAT is NP-complete; a superpolynomial circuit lower bound for SAT is equivalent to NP not in P/poly, and
explicit lower bounds for SAT itself (as a language of strings) are the most direct form of progress. The pequalnp
project (open-goat/pequalnp-proofs, recheck round 1111, commit 277e19e) proves, for its encoding encodeCNF (bit pairs:
[true, d] a digit, [false, true] end of literal, [false, false] end of clause; a literal is its polarity digit, then the
binary digits of the variable index without leading zeros), that circuits of fan-in-two AND, OR, NOT gates (NOT gates
counted) deciding SAT need at least 6q - 1 gates at length 6q (L039), 5k + 1 gates at length 4k + 2 (L041, for k >= 4, ratio 5/4), and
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
about 500 s. [Auditor note, run 60: no circuit of size 9 exists; the minimum at n = 10 is 10 or 11. See 'Auditor
revision' at the end.] At these lengths the language is tiny (a few strings), so small-n data says little about the asymptotic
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
the same n - 1 bound. [Auditor note, run 60: the minima are (essential bits - 1) binary gates plus one NOT gate, 4 + 1 and
6 + 1; and L041 as quoted in the header (5k + 1 at length 4k + 2) gives 6 at k = 1, n = 6, above the exact value 5. See
'Auditor revision' at the end.]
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

## Auditor revision (2026-12-06, second AI audit, run 60)

Scope: the whole file (69 lines, rounds 1111 to 1113). Details and tests: audits/AUDIT_SAT_CIRCUIT_LINEAR_CLAUDE.md;
script audits/scripts/audit_r1109_r1113_thrdeg_sat.py (mode sat; independent decoder). Two bracketed notes inserted
above; no original text removed. The file contains one lemma (Section 1), data (Section 2) and a heuristic discussion
(Section 3); the statements of pequalnp (L039, L040, L041) are quoted, and that repository was NOT read by the auditor.

1. ERROR in a quotation, or a missing range (header, Section 3 (b)): "5k + 1 gates at length 4k + 2 (L041)". At k = 1
   this says 6 gates at length 6, but SAT_6 = {1 p 0 1 0 0} is computed by x0 x3 not(x2 or x4 or x5) with 5 gates (the
   file's own exact value). So either L041 has a range k >= 2 (or another hypothesis), or the encoding used here differs
   from pequalnp's. The file must quote the exact statement. At k = 2 (n = 10) the quoted bound 11 is consistent with
   item 2 below.
2. Auditor data for n = 10 (left open in Section 2). SAT_10 has 8 strings:
   1 p 1 d 1 1 0 1 0 0 (one literal, variable 2 + d) and 1 p 0 1 1 q 0 1 0 0 (two literals of variable 0), so
   SAT_10 = x0 x4 x7 ((x2 and x5) or (not x2 and x3)) not(x6 or x8 or x9): 9 essential bits, and 11 gates (9 binary,
   2 NOT). Lower bound 10: a function with e essential inputs needs e - 1 binary gates, and by Markov's theorem a
   function whose value falls from 1 to 0 twice along an increasing chain needs 2 NOT gates (here: x2 on, x5 on, x6 on,
   starting from x0 = x3 = x4 = x7 = 1). So the minimum is 10 or 11, and the size-9 search of round 1112 could only have
   returned "no". General form of the trivial bound in this basis: (essential bits - 1) + ceil(log2(decrease + 1));
   values 5, 7, 10, 13, 14 for n = 6, 8, 10, 12, 14 (essential bits 5, 7, 9, 12, 13; |SAT_12| = 18, |SAT_14| = 52).
3. MINOR, Section 3 (a): "the exact minima meet this" should read: 4 binary gates + 1 NOT at n = 6, 6 binary + 1 NOT at
   n = 8 (the n - 1 bound counts binary gates only; SAT_6 has 5 essential bits, not 6). L039 = 6q - 1 agrees with
   "essential bits - 1" at n = 12 (12 essential bits), and is weaker than the bound of item 2 by the NOT gates.
4. Section 1 (lemma and densities): no gap found. s + #neg; m <= n/2; polarity-only m <= n/4; b - 1 index data bits
   in 2b + 4 positions; thresholds 5 and 5/2 gates per data bit: correct arithmetic. Section 2 data |SAT_6| = |SAT_8|
   = 2, |SAT_10| = 8, essential bits 5 and 7, minima 5 and 7: reproduced (the minima by hand: upper bound by the
   formulas above, lower bound by item 2).
5. Section 3 (b) and F141 are a heuristic account, not a proof: "within gate elimination the ratio 5/4 is the natural
   limit" is not a theorem of this file, and the "(5 + 3 * 1)/4 = 2" sentence is not a derivation. The literature
   values (Li-Yang 3.1n; Iwama-Lachish-Morizumi-Raz 5n) are quoted, NOT checked.

## Auditor revision (2026-12-21, second AI audit, run 349)

No original text changed. Addition to item 2 of the run 60 revision ('the minimum is 10 or 11'): the minimum circuit
size of SAT_10 (gates AND2, OR2, NOT, all counted) is exactly 11. A circuit of size 10 would have exactly 8 binary
gates and 2 NOT gates (9 essential bits; Markov decrease 2) and no constants. Its 16 binary input slots, followed
backwards through NOT gates, have as sources the 9 essential variables and the 7 binary gates other than the output
gate, each at least once; 9 + 7 = 16, so each exactly once, and the circuit is a read-once formula over AND, OR with
negations, hence unate in every variable. SAT_10 is not unate in x2 (with x0 = x4 = x7 = 1, x6 = x8 = x9 = 0 it is
(x2 and x5) or (not x2 and x3)). So the size-10 search could only have returned "no", and the 11-gate formula of run 60
is optimal; this equals the quoted L041 value 5k + 1 at k = 2. Status: auditor datum, unreviewed by a human.
Details and the check of the facts used: audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md (pass 2 of rounds 1074 to 1122),
audits/scripts/audit_routeB_r1112_sat10_min_pass2.py.
