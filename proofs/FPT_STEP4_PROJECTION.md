# R008, step 4: universal projection (second-party proof and construction)

Written in round 316 of the Claude session. The archived fragment
([universal_projection.tex](universal_projection.tex)) states a target
property and reports a deterministic family without construction. This
note proves existence by a random argument and gives an explicit
deterministic family with proof. The explicit family reaches dimension
\(O(t^2\log t)\), not the reported \(O(t^2)\); see the last section.

## Target

\(V=\mathbb F_2^n\). Given subspaces \(S_1,\dots,S_m\subseteq V\) and a
subspace \(W_3\subseteq\Lambda^3V\) with
\(\sum_j\dim S_j\le N\) and \(\dim W_3\le N\) (in R008, \(N\le24t^2\) by
[FPT_STEP3_GAUGE.md](FPT_STEP3_GAUGE.md)), a linear map
\(\pi:V\to X\) is *good* if \(\pi\) is injective on every \(S_j\) and
\(\Lambda^3\pi\) is injective on \(W_3\).

For \(w\in\Lambda^3V\) and \(x,y,z\in V^*\) put
\(w(x,y,z)=\iota_z\iota_y\iota_xw\in\mathbb F_2\), a trilinear form that
vanishes when two arguments coincide; \(w(e_a,e_b,e_c)\) is the
coefficient of \(z_az_bz_c\), so \(w\ne0\) gives a nonzero form.

**Lemma P0.** If \(\pi=\sum_{i\le D}\pi_i\otimes f_i\) with \(\pi_i\in V^*\)
and \(f_i\) a basis of \(X\), then
\(\Lambda^3\pi(w)=\sum_{i<j<k}w(\pi_i,\pi_j,\pi_k)f_if_jf_k\).

*Proof.* For \(w=v_1v_2v_3\) both sides equal
\(\sum_{i<j<k}\operatorname{per}\bigl(\pi_a(v_b)\bigr)_{a\in\{i,j,k\},b}\,f_if_jf_k\)
(expand the product, use \(f_i^2=0\); and Leibniz for the contractions).
Extend linearly. ∎

## Part 1: existence by a random map

**Lemma P1.** For a nonzero trilinear form \(w\) and independent uniform
\(x,y,z\in V^*\): \(\Pr[w(x,y,z)\ne0]\ge1/8\).

*Proof.* \(x\mapsto w(x,\cdot,\cdot)\) is linear and nonzero, so it is
nonzero with probability at least \(1/2\); repeat for \(y\) and \(z\). ∎

**Theorem P2.** Let \(D=3\lceil(N+1)/\log_2(8/7)\rceil\) (at most
\(15.6\,N+19\)). A uniformly random \(\pi:V\to\mathbb F_2^D\) is good with
positive probability.

*Proof.* Fix \(w\ne0\) in \(W_3\). The \(D/3\) triples
\((\pi_{3k+1},\pi_{3k+2},\pi_{3k+3})\) are independent, so by P0 and P1
\(\Pr[\Lambda^3\pi(w)=0]\le(7/8)^{D/3}\le2^{-N-1}\). The union over fewer
than \(2^N\) elements is below \(1/2\). A fixed nonzero \(v\) has
\(\Pr[\pi(v)=0]=2^{-D}\); the nonzero vectors of the \(S_j\) number at
most \(2^N\), and \(D\ge N+2\), so this union is below \(1/2\) as well. ∎

So good projections into dimension \(O(t^2)\) exist. This is not yet an
algorithm: the \(S_j\) and \(W_3\) are unknown, so a universal family is
needed.

## Part 2: an explicit universal family

Let \(q=2^s\), \(K=\mathbb F_q\), \(B=n+1\), and
\(R=\{r,\,rB,\,rB^2:1\le r\le N\}\) (at most \(3N\) exponents). For
\(\alpha\in K\) let \(M_\alpha:K^n\to K^R\) have entries
\((M_\alpha)_{\rho,a}=\alpha^{\rho a}\) (\(\rho\in R\), \(a=1,\dots,n\)).
Composing the inclusion \(\mathbb F_2^n\subseteq K^n\), \(M_\alpha\), and an
\(\mathbb F_2\)-linear identification \(K^R\cong\mathbb F_2^{|R|s}\) gives an
\(\mathbb F_2\)-linear map
\(\pi_\alpha:V\to\mathbb F_2^{|R|s}\).

**Theorem P3.** Let \(\Delta=3N^2(n+1)^2n+N^2n\). For every target
\((S_j,W_3)\) as above, \(\pi_\alpha\) is good for all but at most
\(\Delta\) values of \(\alpha\in K\). Hence if \(q>\Delta\) the family
\(\{\pi_\alpha:\alpha\in K\}\), of size \(q=O(N^2n^3)\) and target
dimension at most \(3Ns=O(N\log(nN))\), contains a good map for every
target.

*Proof.* (i) *Reduction to \(K\).* There is a natural
\(\mathbb F_2\)-linear map
\(\Lambda^3_{\mathbb F_2}(K^R)\to\Lambda^3_K(K^R)\),
\(v_1v_2v_3\mapsto v_1v_2v_3\), and it sends
\(\Lambda^3\pi_\alpha(w)\) to \(\Lambda^3_KM_\alpha(w)\) for
\(w\in\Lambda^3V\subseteq\Lambda^3K^n\). So it suffices that
\(\Lambda^3_KM_\alpha\) is injective on \(W_3\), and that \(M_\alpha\) is
injective on each \(S_j\).

(ii) *Coordinates of monomials.* For \(a<b<c\) and exponents \(i<j<l\) in
\(R\), the \((i,j,l)\)-coordinate of \(\Lambda^3_KM_\alpha(z_az_bz_c)\) is
\(\sum_\beta\alpha^{\sum_\rho\rho\,\beta(\rho)}\) over the bijections
\(\beta:\{i,j,l\}\to\{a,b,c\}\). The exponent is minimized exactly once, by
pairing the largest \(\rho\) with the smallest index (rearrangement
inequality, all values distinct): the lowest term is
\(\alpha^{la+jb+ic}\) with coefficient 1. For the triple
\(T_r=(r,rB,rB^2)\) this is \(\alpha^{r\,\omega(a,b,c)}\) with
\(\omega(a,b,c)=B^2a+Bb+c\), and \(\omega\) is injective on triples since
\(B>n\).

(iii) *A nonvanishing determinant.* Let \(N'=\dim W_3\). By Gaussian
elimination over \(\mathbb F_2\) choose a basis \(w_1,\dots,w_{N'}\) of
\(W_3\) whose minimal values
\(\mu_s=\min\{\omega(\tau):\tau\text{ a monomial of }w_s\}\) are pairwise
distinct. By (ii) the \(T_r\)-coordinate of \(\Lambda^3_KM_\alpha(w_s)\) is
a polynomial in \(\alpha\) with lowest term \(\alpha^{r\mu_s}\). In the
\(N'\times N'\) matrix with rows \(r=1,\dots,N'\) the determinant
\(\sum_\sigma\prod_s(\cdot)_{\sigma(s),s}\) has the lowest exponents
\(\sum_s\sigma(s)\mu_s\), minimized by a unique \(\sigma\) (rearrangement
again). So the determinant is a nonzero polynomial in \(\alpha\); its
degree is at most
\(\sum_{r\le N}3rB^2n\le3N^2(n+1)^2n\). Outside its roots,
\(\Lambda^3_KM_\alpha\) is injective on the \(K\)-span of \(W_3\).

(iv) *The supports.* For \(S_j\) of dimension \(k_j\), take a basis with
distinct minimal indices \(a_s\); the \(k_j\times k_j\) matrix with rows
\(r=1,\dots,k_j\) has entries with lowest term \(\alpha^{ra_s}\), hence a
nonzero determinant of degree at most \(k_j^2n\). Summing,
\(\sum_jk_j^2n\le N^2n\). ∎

**Corollary P4 (iteration).** Applying P3 again to the images (ambient
dimension \(n_1=3Ns\), same \(N\)) gives ambient dimension
\(n_2=O(N\log(n_1N))\), and so on. After a constant number of stages the
dimension is \(O(N\log N+N\log\log n)\); iterating until the dimension
stops decreasing gives \(O(N\log N)\). Each stage multiplies the family
size by a polynomial in the current dimension and \(N\); the first stage
contributes \(O(N^2n^3)\).

## What is and is not established

- Established: existence of good projections into dimension \(O(t^2)\);
  an explicit family of size \(\operatorname{poly}(n,t)\) into dimension
  \(O(t^2\log(nt))\), and by iteration into \(O(t^2\log t)\) up to
  lower-order dependence on \(n\) as stated in P4.
- Not established: an explicit family into dimension \(O(t^2)\) exactly,
  and the reported family size \(2^{O(t^2\log t)}\operatorname{poly}(n)\).
  One can finish by enumerating all linear maps from dimension
  \(O(t^2\log t)\) to \(O(t^2)\), at cost \(2^{O(t^4\log t)}\); this keeps
  the algorithm fixed-parameter but changes the exponent claimed in R008.
- Whether this is the construction of the original source ("recursive
  compression by polynomial evaluation over finite fields") cannot be
  confirmed.

Review status: written and checked by its author only.
