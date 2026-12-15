# Audit of proofs/HARDNESS_MAGNIFICATION_DISJ_QUANTIFIER_AND_FAST_FORWARD_CHATGPT.md (ChatGPT round 51)

## Pass 1 (2026-12-15, run 258, checklist row 31bh)

Audited blob: 2b6faab2b1 (before the auditor revision), HEAD 345c92e. Last commit of the file: 838b8ca.
Scope: whole file (146 lines) read line by line. Sections 2 to 6 audited. With tests: Theorem C, Lemma 2,
Lemma 3, the state computation in Theorem D (ii) -> (i), the diagram of Theorem E. By reasoning only:
Lemma 1, Theorem A, Theorem B, Corollary B1, uniform analogue, strategic paragraph, parity paragraph of
Section 4, Theorem D (i) -> (ii) and uniform reverse, Theorem E. Not audited: literature statements of
Sections 1 and 5 (CJSW, MMW, Darwiche and Marquis, Meinel and Theobald: none opened), Section 7. Of round
50 only the definition of a succinct refuter family was reread (its Section 6).

Verdict: second AI audit: no gap found. No GAP, no ERROR, five MINOR.

Findings by statement.

- Lemma 1: induction on the level with quasi-polynomial closure under composition; nonuniform version by
  hardwiring. Standard. OK.
- Theorem A: cap s = n^ceil(log(n+2)); a stream of circuit complexity <= s has, on every dyadic interval,
  a representative of size <= s (the global circuit), so each merge predicate "exists D for all a" is true
  and Sigma_2 on poly(n, s) bits; polylog(n + s) = polylog(n) = o(sqrt n); state (n+1) circuits of size s.
  A successful run represents the stream exactly, since every merge is verified through the predicate.
  OK, conditional on nothing but Lemma 1 (the MMW papers were not needed for this direction).
- Theorem B: both directions checked; the diagonal family k(n) <= n is nonuniform, as stated. MINOR 1.
- Corollary B1: query length n^D, delta < 1/(4D), poly(n) 2^(n^(1/4)) < b. OK. MINOR 2.
- Uniform analogue: parallel caps with clocks; an un-aborted copy is sound on all inputs. OK.
- Theorem C: fewer than 2^(2L) pairs, at most 2M - 1 roots each, bad alpha < 2^(2L+n+1) < 2^r. OK (T2:
  2 bad alpha of 2048 on a toy family; Horner = F_2-linear recurrence; one parity bit is not injective).
- Parity paragraph: each coordinate of H_T(alpha) is a parity over addresses of a polynomial-time bit. OK.
- Lemma 2: OK with the reading of MINOR 3 (T3: 60 formulas, 10 unsatisfiable, exact agreement and exact
  solution sets).
- Lemma 3: M - 1 - int(a) = sum (1 - a_j) 2^j, powers of A commute, W = B_j W_u0 + W_u1. OK (T1: 300
  instances against the expanded stream, 201 with singular A; control). MINOR 4.
- Theorem D: (ii) -> (i) by Lemma 2 + Lemma 3 with advice (T3 checks the state on 60 instances);
  (i) -> (ii) by Theorem C on at most 2^O(n log n) pairs and an NP decoder language; uniform reverse by
  Sigma_2 prefix search for alpha. OK.
- Theorem E: hardness and membership as written. OK (T4 only checks the diagram and the decoding).
  MINOR 5.

A later pass should look at: the statements quoted from CJSW and MMW (not opened); a toy end-to-end run of
the Theorem D decoder (hash of a W3DISJ pair, search for the pair) is cheap and was not done; Section 7.

Tests. Command: python3 audits/scripts/audit_disj_quantifier_fast_forward_pass1.py (under 1 s). Output:

```
T1 Lemma 3: fast-forwarded state = state after the expanded stream, single table and x||y, 300 instances (n <= 6, r <= 6, two random width-3 OBDDs with different orders; 201 singular A)
T1 control: B_j attached to the 1-branch disagrees in 48 of 100
T2 Theorem C: n=2, 8 random tables, r=11: 2 bad alpha of 2048 (bound 2^9); Horner update = F_2-linear recurrence z <- A z + e_0 T[i] on the family
T2 control: single parity bit (r = 1) injective on the family: False
T3 Lemma 2: 60 formulas (50 satisfiable, 10 not): both diagrams have at most 3 reachable states per layer, read every variable once, intersect iff satisfiable, and the common addresses are exactly the satisfying assignments
T3 Theorem D (ii) -> (i): state computed from the two descriptions = state after the 2M-bit stream, 60 instances (M up to 2^10)
T4 Theorem E: singleton e_a has a width-2 diagram; first 1 at position 2^m + int(u), 2^n - a - 1 simulation steps remain (50 instances)
all assertions passed, 0.3 s
```
