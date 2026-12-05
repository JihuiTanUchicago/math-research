# What additivity on direct sums would buy (round 517 analysis)

Session analysis, PENDING AUDIT. Question: does additivity of strength on direct sums (the target of R088-R091) feed into the two
open goals, (G1) NP-hardness of full strength / Schmidt rank and (G2) hardness of approximation?

## G2: approximation
The hardness instances (R007, R082) have value t (YES) or t+1 (NO) with t = Theta(m). If strength were additive on direct sums,
k disjoint copies would have value kt or k(t+1): the ratio stays (t+1)/t = 1 + Theta(1/m). **Direct sums do not amplify the gap.**
Amplification needs a product-type construction whose value is multiplicative (or a PCP-based reduction with constant gap from the
start). Additivity is neither necessary nor sufficient for that. Hence the small-case additivity results support a structural conjecture
but do not advance G2.

## G1: full strength
By R084, str_full(f) = min_a (a + min over codimension-a restrictions of S_{2,2}). The NO side of R082 must survive every restriction of
codimension a with a loss of at most a. This is a robustness (restriction) statement about the specific instances (R085 reduces it to a
relative robustness property of the anchor/probes), not an additivity statement. Additivity would only enter if the instance were a
direct sum of independently analysable gadgets, which R007/R082 are not (shared variables y, z and the anchor couple all blocks).
F028 recorded that thick gadgets lose block by block under restriction.

## Consequence for direction
The small-case additivity line (rounds 487-516) produced R088-R091 as evidence for a natural conjecture, but neither goal needs it in the
form verified. Ranked next steps:
1. G1 via R085: prove relative robustness for the R082 probes/anchor, i.e. that restricting to a codimension-a subspace lowers the relative
   rank by at most 2a in the relevant sense; small computational experiments on the actual gadgets (restrict and recompute S_{2,2}) can test it.
   P(success) ~ 10 percent; value: NP-hardness of quartic strength (Schmidt rank) over finite fields and char != 2, a natural open question.
2. G2: look for a multiplicative construction (tensor-power-like) for exterior strength; no candidate yet; P < 3 percent.
3. Additivity small cases: stop unless cheap.

## Auditor revision (2026-12-05, audit run 39)

Second AI audit (audits/AUDIT_ADDITIVITY_VALUE_CLAUDE.md): this file is a strategy note without lemmas; its factual
statements (the gap ratio under direct sums, the quotation of R084) are correct as quoted. Nothing above was changed.
