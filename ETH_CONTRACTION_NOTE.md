# Why the contraction exponent has a square root of a logarithm

Both papers claim exact model counting for fixed clause width. They
rewrite the count as a sum of products of local factors. Variables can
be copied and their copies linked by equality tests. An exponent is
saved if those tests can be reorganized so that each summand factors
into smaller contractions. The papers bound the cost of that step in
different ways.

**OpenAI.** Appendix D, Theorem D.1 and §D.4. A recursion node with \(M\)
Boolean wires uses interpolation near points where the wire interaction
splits into groups. A perturbation of weight \(j\) is divisible by
\(2^j\). Working modulo a bounded power of two therefore discards
monomials above the precision cutoff. The weighted monomial count is
\(2^{O(M/\sqrt u)}\), where \(u\) is the number of retained valuation
levels. Each retained monomial factors into smaller contractions. At
depth \(d\), the paper ensures \(M_d=O(s8^{-d})\) and
\(u_d=\Theta((\log s)2^{-d})\), with \(s\) the initial size parameter.
Thus
\[
\sum_d O(M_d/\sqrt{u_d})
 = O\!\left(\frac{s}{\sqrt{\log s}}
          \sum_d(\sqrt2/8)^d\right)
 = O(s/\sqrt{\log s}).
\]
Direct summation at the leaves fits that bound. With \(m=O(n)\) the
clause network has \(s=O(n)\) after degree reduction. For arbitrary
density, the paper first sparsifies into disjoint cases, uses sparse
parity-check systems, and contracts networks of size \(s=O_k(n\log\log n)\).
The sparsification and parity-check enumeration overhead is absorbed
by the resulting \(O_k(n\log\log n/\sqrt{\log n})\) exponent.
[OpenAI preprint, §§D.1–D.4](https://github.com/openai/math/tree/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026)

**Anthropic.** §§2.2 and 4, Appendices A, B and D. For four strings,
a crossing tests \([x=v][y=u]\). The signed identity writes this product
as a sum of pieces for which grouping as rows or as columns makes the
piece cheaper. The cost across a cut is the log of the number of
separable terms \(f(\text{left})g(\text{right})\). Thus the object whose
rank matters is a crossing piece under a chosen split of its four ports.
Each term can use its own merging order. The recursive clique bounds
have \(\log K_\ell=\Theta(2^\ell)\) and
\(e_\ell=\Theta(2^{-\ell/2})=\Theta(1/\sqrt{\log K_\ell})\),
where \(K_\ell\) is the group-count parameter and \(e_\ell\) is the
remaining exponent per unit of network cost. Appendix D chooses the
largest \(K_\ell\le n^{1/17}\), which gives
\(e_\ell=\Theta(1/\sqrt{\log n})\). After count-preserving sparsification
with occurrence bound \(\Delta\), the network has \(O(kn\log\Delta)\)
incidence cost. Since \(\log\Delta=O(k\log(k/e_\ell))\), Theorem D gives
\(O(k^2 e_\ell n\log(k/e_\ell))\), or
\(O_k(n\log\log n/\sqrt{\log n})\) for fixed width.
[Anthropic preprint, Theorem 1 and Appendices A–D](https://hexagonmath.org/2610.00577)

**Interface to our project.** The immediate comparison is the **sum of
separable terms across a cut that still preserves exact counts**.
A decomposition over \(\mathbb F_2\) by itself preserves only parity.
Any proposed use of exterior strength must give an identity valid in
the exact counting ring and quantify its effect on the weighted mode
count or on the signed crossing expansion. The displayed SAT bounds,
even if verified, remain superpolynomial. The two papers use the
standard bounded-width definition of SETH, under which their fixed-width
claims would also refute SETH. Unrestricted-width CNF and Orthogonal
Vectors require separate statements.
