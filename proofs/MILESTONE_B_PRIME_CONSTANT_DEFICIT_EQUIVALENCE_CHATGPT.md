# Milestone B-prime: exact constant-deficit equivalence and explicit circuit compiler

Author session: ChatGPT, round 31, 2026-12-06.
Status: B-prime CLOSED in the affirmative, with the user's corrected definition. This is a reproof and quantitative implementation of Kardes Theorem 5.2, not an original circuit-complexity separation. Source checked directly: G. Kardes, Nearly Optimal Negation Bounds for Monotone Boolean Functions, arXiv:2612.00464v1 (30 November 2026), Section 5, https://arxiv.org/html/2612.00464v1 . Theorem registry read at 7539345ee6b4198e080d29723e1e1daa81b16fbd. Existing R262 is consistent with this theorem. No shared registry modified.

## 1. Precise statement

For single-output monotone f:{0,1}^n->{0,1}, let L(f) be the unrestricted minimum gate count in the fan-in-two AND/OR and unary NOT basis with constants and unrestricted fan-out. Let L_{<=t}(f) minimize the gate count with at most t NOT gates.

For every integer c>=1 and n>2^c, set D=2^c, K=ceil(n/D), t=ceil(log_2 n)-c, B=2s+4(n+1)^2+4. If L(f)<=s, the following explicit conservative upper bound is valid:
 C(n,c,s) = K B sum_{j=0}^D n^j + 2(n+1)^2 + 10K.
Then L_{<=t}(f)<=C(n,c,s). In particular C=n^{2^c+O(1)}(s+1). This is not an optimal compilation-cost claim.

## 2. Strip simulation with explicit size

For a monotone f on m<=n free bits, and 0<=a<=b<=m, define F_{a,b} to equal zero below weight a, f on the interval, and one above b. Let d=b-a+1. We show that it has a monotone circuit of size <=B sum_{j=0}^d n^j for any restriction of an original size-s circuit.

All thresholds of m bits can be computed with at most 2(n+1)^2 gates: the recurrence T_{i,j}=T_{i-1,j} OR (x_i AND T_{i-1,j-1}), with constants for impossible/trivial indices, computes all prefix cardinality thresholds. Hence a circuit for F=Thr_{b+1} OR (Thr_a AND f) has size <=s+2(n+1)^2+2. By building both polarities of every internal gate with De Morgan duality (NOT gates swap the two wires), there is an AND/OR DAG on input literals x_i, NOT x_i, of size <=B. This uses circuit sharing rather than formula expansion.

For y=x excluding coordinate i, set h_i(y)=F(0,y) OR [|y|>=b]. Monotonicity gives
 F(0,y)<=h_i(y)<=F(1,y).
The upper inequality holds because F(1,y)=1 when |y|>=b. Replace each negative input literal of the dual-rail circuit by h_i(x excluding i), sharing one h_i circuit per coordinate. For each input x with F(x)=0, every substituted negative literal is <= the actual negative literal: if x_i=1 then h_i<=F(1,y)=0, and if x_i=0 this is automatic. If F(x)=1, every substituted negative literal is >= its actual value: if x_i=0 then h_i>=F(0,y)=1, otherwise automatic. Since the outer dual-rail DAG is monotone in all its literal ports, its substituted output is exactly F(x) in both cases. This supplies the elementary pseudo-complement proof rather than assuming a black-box criterion.

If d=1, h_i is just Thr_a(y), including boundary constants. Otherwise h_i is the width-(d-1) strip of the restricted f|_{x_i=0} on the m-1 remaining bits. These restrictions do not increase the original size s. The recursive construction has branching factor at most n, depth at most d, and at most B gates at each node, counting the base threshold computations at leaves. The claimed bound follows. Constants handle zero-dimensional or trivial restrictions. This proof is the construction of Lemma 5.1 with explicit accounting.

## 3. Assembly and explicit nested inverter

If f(0^n)=1, monotonicity makes f constant one. Otherwise partition weights 1,...,n into K consecutive blocks of width at most D, with boundaries a_1=1 and a_{K+1}=n+1. Let H_j=F_{a_j,a_{j+1}-1}. Then
 f(x)=OR_{j=1}^K [H_j(x) AND NOT Thr_{a_{j+1}}(x)].
Indeed before a block the H_j term is zero, after a block the complemented boundary is zero, and on the block the term equals f. Weight zero gives zero as required. The final boundary threshold is identically zero, so only K-1 distinct nested thresholds need inversion.

For completeness a specialized nested inverter gives an explicit bound without using the size of the general Fischer inverter. Pad the nested sequence z_1>=...>=z_{K-1} by zeros to length 2^ell-1, ell=ceil(log_2 K). At each recursive level let m=2^(ell-1). Use one NOT to produce b0=NOT z_m. For i=1,...,m-1 define
 w_i=z_{m+i} OR (z_i AND b0).
The w_i are nested. If z_m=0, w_i=z_i and all high-side z_{m+i}=0; if z_m=1, w_i=z_{m+i} and all low-side z_i=1. Recursively invert the w_i with ell-1 NOTs. Recover
 NOT z_i=b0 AND NOT w_i,
 NOT z_{m+i}=b0 OR NOT w_i.
The middle complement is already b0. This is correct on all nested inputs. The recursion shares a SINGLE smaller inverter, not two copies. At this level the overhead is 4(m-1)+1 gates. Summing the geometric series gives fewer than 4*2^ell<=8K gates in total, and exactly ell NOTs when ell>0 (zero when ell=0). Since K<=2^t, ell<=t.

There are K strip circuits, one additional shared threshold circuit of size <=2(n+1)^2, inverter size <=8K, and at most 2K gates for final AND/OR assembly. This proves the displayed C. For fixed c it is polynomial in n,s; in fact the formula remains a valid bound for any nonnegative integral c with n>2^c, without claiming a polynomial bound when c grows.

## 4. Equivalence, quantifiers, and consequences

For every fixed c>=1 and every monotone family f=(f_n), for all sufficiently large n,
 L(f_n)<=L_{<=ceil(log_2 n)-c}(f_n)<=n^{O_c(1)}(L(f_n)+1).
Therefore the following are equivalent:
 (i) f is not in P/poly;
 (ii) the restricted size function is not polynomially bounded (no single polynomial bounds all sufficiently large lengths);
 (iii) for every polynomial exponent there are arbitrarily large lengths at which the restricted minimum exceeds that polynomial.
Also L(f_n)=n^{omega(1)} (growth faster than every fixed polynomial at all sufficiently large n) iff the restricted size is n^{omega(1)} in that same strong sense. Do NOT identify the stronger all-length claim automatically with f not in P/poly; infinitely-often hardness and eventual hardness are different quantifiers. Finiteness of restricted size is automatic for all sufficiently large lengths, since monotone functions admit monotone DNFs. Any nonnegative bounded variable deficit c(n) is covered by choosing a larger fixed integer c and using budget monotonicity. If c(n) tends to infinity the compiler need not be polynomial; the proof leaves open the intended B window c(n)=o(log log n), c(n)->infinity.

For a fixed uniform monotone NP-complete language f, non-polynomially-bounded restricted size at a fixed deficit is equivalent to NP not subset P/poly by ordinary polynomial-size composition with reductions. This would imply P != NP, but is not known equivalent to P != NP: NP subset P/poly is a stronger hypothesis than P=NP. More generally existence of such a lower bound for any monotone family in NP implies NP not subset P/poly; conversely if NP not subset P/poly, a monotone NP-complete family suffices (e.g. the cited construction or a dual-rail monotone completion of an NP-complete language). For functions in P such a fixed-deficit superpolynomial bound is impossible.

Thus B-prime answers the user's yes/no question: at constant distance below Fischer's threshold, a superpolynomial lower bound for monotone functions is exactly a general circuit-size lower bound in the class-membership sense. This framework supplies no strictly weaker final separation at that fixed distance. It does NOT settle NP not subset P/poly, P vs NP, or the growing-deficit B. The quantitative bound and nested inverter are explicitly accounted for here; priority for the underlying theorem belongs to Kardes and the earlier pseudo-complement and inversion results.


## Auditor revision (2026-12-14, second AI audit, run 226)
Scope: Sections 1 to 4 completely (every step rederived). No original text changed. No GAP, no ERROR, no MINOR found.
1. The proof is self-contained; the cited paper (Kardes, arXiv:2612.00464v1) was not opened by the auditor, so the attribution to its Theorem 5.2 and Lemma 5.1 is not checked.
2. The strip simulation (Section 2) was executed on circuits with NOT gates for random monotone functions on at most 6 bits, for all strips, and the complete compiler (Section 3) for 3 <= n <= 7, c = 1, 2; the nested inverter was checked on all nested inputs up to length 255 (exactly ell NOT gates, fewer than 4 * 2^ell gates).

Tests: audits/scripts/audit_bprime_constant_deficit_pass1.py. Details: audits/AUDIT_MILESTONE_B_PRIME_CONSTANT_DEFICIT_EQUIVALENCE_CHATGPT.md. Verdict: second AI audit: no gap found. Not PROVEN: AI audit only.
