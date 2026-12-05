# Audit of proofs/BORDER_SUBRANK_ORDER3_CLAUDE.md (queue item 22 of the research session; F123, F124)

## Pass 1: 2026-12-05, run 35

Audited: blob ddce4dc89f (last author commit 35d9161, HEAD 353533a), before the auditor revision. Scope: the whole
file (50 lines) read line by line. The file is a research log with two mathematical statements: (S1) border
subrank of the triangle graph tensor is 1 < VC = 2 (round 933, F123); (S2) order-3 tensors with a private index
per cell in a fixed coordinate have Q = border Q = a bipartite matching number (round 934). Both were rederived by
hand without using "Theorem TH". NOT checked (citations, taken as stated): border subrank is at most geometric
rank (Kopparty, Moshkovitz, Zuiddam); border subrank of <2,2,2> is 3 (same source); GR(W) = 2; the asymptotic
subrank of W (Strassen; the value 3 / 2^(2/3) = 1.8899 agrees with "about 1.89"); the 100/99 inapproximability of
vertex cover on cubic graphs; R100, R103, R107, R119, R219 themselves.

### Findings

- "Known", first line. MINOR (pointer): R219 is marked in the registry (round 939) as a duplicate of R121(a); the
  statement is unchanged. Annotated.
- "Known", second line: supp <2,2,2> has 8 cells, every coordinate value in exactly two cells, is tight (labels
  x_i - y_j, y_j - w_k, w_k - x_i), and nu_ind = 2 by enumeration of all subsets. OK (the value 3 is a citation).
- Round 933, relabelling. Cells (a, b, p1), (p2, b, c), (a, p3, c) become (0,0,1), (1,0,0), (0,1,0). OK.
- Round 933, border subrank of W is 1. Restated: if <2> is a degeneration of W (both in C^2 (x) C^2 (x) C^2), then
  <2> lies in the Zariski closure of {(A, B, C) W : A, B, C in M_2} = closure of the GL_2^3-orbit of W (GL_2 is dense
  in M_2). This closure is closed and GL_2^3-stable, so it contains the orbit of <2>, which is dense: the closure
  would be the whole space, and the orbit of W would be dense. It is not: Cayley's hyperdeterminant satisfies
  Det((A, B, C) T) = (det A det B det C)^2 Det(T), Det(W) = 0, Det(<2>) = 1, so the orbit closure of W lies in
  {Det = 0}. OK. The second form of the argument (Det vanishes on the closure, Det(<2>) = 1) needs no density and
  works over every algebraically closed field. Q(W) >= 1 is clear. Also checked: over F_2 and F_3 no (A, B, C)
  restricts W to <2> (all triples), so Q(W) = 1 there.
- Round 933, "a matching of G gives an induced matching of supp T_G". Two cells share a value in coordinate c only
  if the two edges share the vertex of colour c (private indices are in one cell). A cell outside a set S has a
  private value that no cell of S carries, so it is never in the box of S. Hence S is an induced matching iff its
  edges are pairwise disjoint: nu_ind(supp T_G) = nu(G) exactly. OK. So nu(G) <= Q(T_G) <= border Q(T_G) <= VC(G);
  equality with nu(G) is proved only for bipartite G (Konig) and for the triangle. The sentence "border Q may equal
  nu(G)" is a question, not a claim: read correctly in the file.
- Round 934 (i), (ii). Rederived without Theorem TH: for T = sum_e u_{e1} (x) u_{e2} (x) w_e (a bipartite multigraph
  B, one private index w_e per edge), a matching of B is an induced matching of the support, so Q >= nu(B); a vertex
  cover C of B gives T in sum_{v in C} (slice of v), so slice rank <= tau(B) = nu(B) (Konig); the set of tensors of
  slice rank <= r is Zariski closed (finite union of images of projective bundles over products of Grassmannians;
  Sawin and Tao), and Q <= slice rank, so border Q <= nu(B). OK.
  MINOR (wording): in (ii), "any order-3 tensor with a private index per cell" must be read as "with a private
  index in the same coordinate for every cell". The graph tensors T_G of round 933 have a private index per cell
  in varying coordinates and are not of this form (for them only nu <= Q <= border Q <= VC is known). Annotated.
- Round 934 (iii) and the conclusion (item closed, problem open): consistent with (S1), (S2). OK.

### Tests

    python3 audits/scripts/audit_border_order3.py      (73 s, standard library)
    A  triangle = W; Q(W) = 1 and Q(<2>) = 2 over F_2, F_3 (all A, B, C); Det = 0 on 300 images of W, Det((A,B,C)<2>) = (detA detB detC)^2: pass
    B  supp <2,2,2>: 8 cells, degree two, tight (explicit labels), nu_ind = 2: pass
    C  132 graph tensors (triangle + random 3-coloured, <= 9 edges): nu_ind(supp T_G) = nu(G) and min slice cover = VC(G); VC > nu on 15 of them: pass
    D  150 private-index supports (bipartite multigraphs): nu_ind = nu = min slice cover: pass

### Verdict

Second AI audit: no gap found (S1 over C, and over every algebraically closed field by the hyperdeterminant; S2
over every field for Q and every algebraically closed field for border Q). Two annotations (pointer to R121(a);
"private index in a fixed coordinate"). A later pass could: verify the cited values (border Q(<2,2,2>) = 3,
GR(W) = 2) from the sources; decide border Q(T_G) for C_5.
