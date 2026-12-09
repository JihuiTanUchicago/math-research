# Audit of proofs/SPARSE_VDC_CLAUDE.md (R668; R574, R573 in general degree)

## Audit pass 1: run 132, 2026-12-09

Audited file: proofs/SPARSE_VDC_CLAUDE.md at commit 61ce4d6 (round 1627), 60 lines, whole file.
Why: every clique-parity bound of the Claude line (S4/S5/S6_CHAIN, SGEN_MULTIPARTITE for every s) starts from this
inequality in degree D = C(s,2); run 131 named it as the common unaudited root.

### Findings by step

| Step | Claim | Finding |
|---|---|---|
| Theorem | \|bias_p P\|^(2^(D-2)) <= E_(S,h) 2^(-rank M[S,S]/2); planted form with S' = S - E | OK |
| 2 coupling | x = y AND z is Bernoulli(p)^N; bias_p(P) = E_S bias_unif(P_S); planted restriction | OK (planted: setting coordinates to 1 only lowers degrees, so the degree-D part is the degree-D monomials inside S') |
| 3 Jensen | exponent 2^(D-2) >= 1 | OK |
| 4 tower | bias(F)^2 = E_h bias(D_h F); iterate with Jensen for t^2 | OK (biases are real; h uniform on F2^S is 'uniform subset of S') |
| 5 quadratic | \|bias Q\| in {0, 2^(-rank A/2)} | OK (standard; A is the polarization, diagonal terms are linear) |
| 6 A = M[S,S] | | OK. Shorter proof: D_h(P_S) = (D_h P)_S for h supported in S. Planted: a degree-D monomial with a variable g in E contributes to M only entries in row/column g or terms with h_g = 0 |
| 8 use in the clique proofs | | MINOR: the averaging over the conditioned edges (Jensen once more) is not stated; added in the Auditor revision. Interface with SGEN Section 1 checked: d0 = D - 2 directions, quadratic coefficient of y_e y_f of a degree-D monomial after D - 2 derivatives is the permanent = determinant of the d0 x d0 matrix of h-values (each derivative must hit a distinct variable), which is DET-FORM; Section 12 of SGEN uses M[S,S] with rows and columns in S, as here |

No GAP, no ERROR.

### Tests

    $ python3 audits/scripts/audit_sparse_vdc.py     (3.3 s)
    Theorem (null E = 0 and planted E != 0): cases 171 violations 0 max lhs/rhs 1.0000
    Step 5 planted, A != M[S',S'] on sampled (S, h): 0

(19 random polynomials, D = 2, 3, 4, N = 5; E in {empty, {0}, {2, 4}}; p in {1/2, 1/4, 1/10}; exhaustive over
x, S and (h_1, ..., h_(D-2)). Equality occurs, so the inequality is tight in small cases.) The author's script
r1627_sparsevdc.py was not rerun.

### Verdict

second AI audit: no gap found. The proof has no degree-dependent step; the exact checks stop at D = 4 here and
D = 5 in the author's script.

### What a later pass should look at

DET-FORM (R633) itself in general degree if it has not been audited separately; R622, R640, R646 as used for s >= 7.
