# Independent review of R230 (group algebras F_p[Z/m] are sharp for R229)

Verdict: **CORRECT.** No gaps. The statement and proof are already in papers/term_rank_char2.tex as Proposition
prop:groupalg (line 110), which also proves the matching lower bound nu = m - 1. I checked that proof line by line.
Two small corrections: one to the attribution, one to the registry wording.

## Proof (written independently)
Setup: p is an odd prime, m >= 2 is even, m | p - 1, and T = sum_{a,b in Z/m} e_a x e_b x e_{a+b}.

(i) Q(T) = BQ(T) = m. F_p^* is cyclic of order p - 1, so it contains a primitive m-th root of unity w. Let
A[k,a] = w^{ka}, which is invertible (Vandermonde with distinct nodes w^a), and C[k,c] = w^{-kc}. Then
(A x A x C)T[i,j,k] = sum_a w^{(i-k)a} sum_b w^{(j-k)b} = m^2 delta_{ik} delta_{jk}. Since m != 0 in F_p, T is
equivalent to <m>. The format gives Q <= BQ <= m.

(ii) nu(supp T) <= m - 1. Take m cells that are pairwise distinct in all three coordinates. Then a, b and c = a + b
each run over all of Z/m. Summing c = a + b over the cells gives S = 2S with S = sum_{x in Z/m} x, so S = 0. But
S = (m/2)(m - 1) = m/2 (mod m), which is nonzero for even m. Contradiction.
The bound is attained (paper): (a,a,2a) for 0 <= a < m/2 together with (a,a+1,2a+1) for m/2 <= a <= m-2 gives m - 1
cells. So nu = m - 1.

(iii) nu^{(p)}_f(supp T) = m for f = 1, 2, 3. Upper bound: the cells are pairwise distinct in some coordinate of size
m. Lower bound: f = 3 uses (a,a,2a), where each value of coordinate 3 occurs at most 2 <= p - 1 times. f = 1 uses
(0,b,b), where the value 0 occurs m <= p - 1 times. f = 2 uses (a,0,a). In fact any m cells that are distinct in the
other two coordinates work, because m <= p - 1.

## Numeric check
experiments/s25/review_r230/check_r230.py checks the following by exhaustive search for
(p,m) in {(3,2),(5,2),(5,4),(7,2),(7,6),(13,4),(13,6),(17,8),(31,6)}:
- the DFT gives exactly m^2 <m>;
- nu = m - 1;
- nu^{(p)}_f = m for all f.
Control: for odd m = 3, 5, 7 it finds nu = m. All runs pass.

## Prior occurrence
- R230 is new in THEOREM_REGISTRY.md (row 493).
- The m = 2 case is F045/R118 and subrank_complexity.tex line 46.
- The full statement is papers/term_rank_char2.tex Prop. prop:groupalg, with abstract and line 34.

## Corrections
1. Attribution. Drop "Euler" (proofs/CHARP_TERM_RANK_CLAUDE.md, registry R230), unless someone checks it in Euler's
   text. The surveys I checked (Wanless, Quasigroups Related Systems survey; Montgomery 2024, arXiv:2406.19873) credit
   the even-cyclic case to Maillet 1894 (Wanless) or give the parity argument with no attribution (Montgomery). They
   cite Euler 1782 only for the 36-officers conjecture. The parity proof is self-contained, so the citation is for
   attribution only. Suggested strings:
   - M. Hall, L. J. Paige, Complete mappings of finite groups, Pacific J. Math. 5 (1955), no. 4, 541--549,
     doi:10.2140/pjm.1955.5.541. (The paper's \bibitem{HP} is correct; the DOI can be added.)
   - L. J. Paige, A note on finite abelian groups, Bull. Amer. Math. Soc. 53 (1947), no. 6, 590--593.
     (Covers the abelian, hence cyclic, case.)
   - E. Maillet, Sur les carrés latins d'Euler, Assoc. Franç. Caen 23 (1894), 244--252. (Earliest source, as the
     surveys give it.)
2. Registry R230 should say nu = m - 1 (equality, as in the paper) and nu^{(p)}_f = m for every f, not only f = 3.
