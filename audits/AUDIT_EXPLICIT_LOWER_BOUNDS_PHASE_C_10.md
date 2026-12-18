# Audit of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md (LB32, LB33)

## Pass 1, 2026-12-04 (second AI audit, run 18, checklist item 24c-10)

Audited blob: 2162ffc2c2f9cefc5ab7b01e89097d9088b48e7d (HEAD 4d7b3f7), before
the auditor revision. Scope: the whole file, line by line. The file is
mostly a record of an exact computation; the hand arguments are short.
Scripts: audits/scripts/audit_lb_phase_c_10.py and
audit_lb_phase_c_10_dim3.py, written from the text. The repository
programs of experiments/exterior-lb/phase_c10 were read only AFTER a
discrepancy appeared (contract.py, generate.py, cover.cpp, graph.py), to
locate its cause; cover.cpp was then also run on the auditor's records.

### Hand arguments

- Interface with LB29 to LB31 (audited in run 17): x_i coefficient
  T_i in a_i C0 + W.U4; contraction B_i = b_i C0 + a_i c + V_i; with b = 0,
  D = image of span(V_i) in Lambda^2 K, so D lies in Ubar. OK.
- LB32, dim Ubar = 3: the kernel of Lambda^2 U4 -> Lambda^2 Ubar is
  u ^ U4 (rank <= 2), so the image of a rank-four bivector is nonzero of
  rank two, P ^ Q with PQ = 0 (the quotient map is an algebra map). OK.
  Note: PQ depends only on the plane <P, Q>, so "an independent pair with
  zero product" means one of the 7 planes of D.
- LB32, dim Ubar = 4: radical line of the inverse form on D, pairing one,
  completion H' = A' ^ B' + r ^ R with rR = A'B'; converse; independence
  of the choice of A', B' (R changes by an element of D). OK. Confirmed by
  brute force over all R on six pairs (below).
- LB33: one common C0' for the three slices; a_i' = 0 only for a zero
  residual; graph form U_i = D_i + c v_i, a_i' = v_i + w_i; the c-part of
  the kernel relation; C0 = e_p c + C_L; final linear system. OK. The
  symmetry reduction is legitimate (the 108 permutations permute the T_i
  and the condition b = 0 is symmetric in i).
- Arithmetic: 3465 + 3636 + 603 + 210 = 7914 and 7914 - 210 = 7704 hold
  for the archived numbers and for the corrected ones.

### Findings

1. ERROR (computation, three counts of LB32 and two of LB33). The archived
   zero-pair test examines 3 of the 7 planes of D (for each line r one
   completing pair (a, b); these seven pairs span only the three
   coordinate planes of the reduced basis). Correct counts: excluded 3411
   (archived 3465), completion without zero plane 3456 (3636), zero plane
   837 (603), low dimension 210 (same); 106 orbits of 4293 pairs (104 of
   4239); 30198 records (30188).
2. GAP (completeness of LB33), repaired. 10 of the 22 projected spaces of
   dimension three were never submitted to the cover and graph tests; for
   two orbits, (27, 27) and (222, 30), 54 pairs, nothing at all was
   tested. Running classify and completions of the archive on the 22
   representatives confirms: 12 found, 8 missed inside tested orbits
   ((3,24), (3,56), (3,240), (3,504), (7,24), (7,216), (27,448), (63,192)),
   2 orbits classified "excluded". Repair: the LB33 tests were run on all
   22 records; none survives (outputs below). The Conclusion of the file
   is therefore unchanged.
3. MINOR. In the dimension-three case the text requires v_3 != 0; the
   archived graph stage does not impose it (weaker filter, harmless).
4. Auditor's own mistake, recorded for later passes: the first version of
   the auditor's cover test used a reduction that is not a normal form
   modulo K.Ubar and disagreed with cover.cpp; fixed (function nf). After
   the fix the two implementations agree on all 22 records.

### Tests run

    python3 audits/scripts/audit_lb_phase_c_10.py

    allowed (lambda, c) at b = 0: 7914  with c = 0: 9
    symmetries 108
    LB32 histogram (c != 0, dim D, class): [((False, 3, 'extend'), 9), ((True, 2, 'lowdim'), 210), ((True, 3, 'excluded'), 3411), ((True, 3, 'extend'), 3447), ((True, 3, 'zero_pair'), 837)]
    dim D = 2 orbits: 12 [(1, 8, 54), (1, 72, 27), (7, 56, 6), (7, 504, 3), (9, 9, 27), (9, 64, 27), (9, 73, 27), (63, 63, 3), (63, 448, 3), (63, 511, 3), (73, 9, 27), (511, 63, 3)]
    surviving dim D = 3: orbits 106 pairs 4293
    c = 0 orbit (3, 0) size 9 projected spaces 91 passing the three individual tests: 0
    projected spaces over the orbit representatives: 30198 by (c != 0, dimension): [((False, 4), 91), ((True, 3), 22), ((True, 4), 30085)]

    python3 audits/scripts/audit_lb_phase_c_10.py brute 6      (also brute 3)

    (384, 23) extend four-dimensional spaces: completion 1057 brute force 1057 equal True
    (219, 511) excluded four-dimensional spaces: completion 0 brute force 0 equal True
    (385, 16) zero_pair four-dimensional spaces: completion 61 brute force 61 equal True
    (5, 434) extend four-dimensional spaces: completion 91 brute force 91 equal True
    (176, 5) excluded four-dimensional spaces: completion 0 brute force 0 equal True
    (360, 364) excluded four-dimensional spaces: completion 0 brute force 0 equal True

    python3 audits/scripts/audit_lb_phase_c_10_dim3.py

    record (1, 24) orbit size 54 class zero_pair zero planes 1 found by the 3-plane test: True | individually compatible a_i: [2, 2, 128] joint prefilter triples: 0 | rank-four h: 4 triples: 40960 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 53248 individually 0 jointly 0
    record (1, 80) orbit size 54 class zero_pair zero planes 1 found by the 3-plane test: True | individually compatible a_i: [2, 2, 14] joint prefilter triples: 0 | rank-four h: 4 triples: 40960 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 53248 individually 0 jointly 0
    record (1, 88) orbit size 108 class zero_pair zero planes 1 found by the 3-plane test: True | individually compatible a_i: [2, 2, 14] joint prefilter triples: 0 | rank-four h: 4 triples: 40960 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 53248 individually 0 jointly 0
    record (1, 216) orbit size 27 class zero_pair zero planes 1 found by the 3-plane test: True | individually compatible a_i: [2, 2, 14] joint prefilter triples: 0 | rank-four h: 4 triples: 40960 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 53248 individually 0 jointly 0
    record (3, 8) orbit size 54 class zero_pair zero planes 1 found by the 3-plane test: True | individually compatible a_i: [37, 42, 37] joint prefilter triples: 0 | rank-four h: 4 triples: 16384 individually compatible: 168 jointly compatible: 0 | without v_3 != 0: triples 32768 individually 168 jointly 0
    record (3, 24) orbit size 54 class zero_pair zero planes 1 found by the 3-plane test: False | individually compatible a_i: [0, 3, 3] joint prefilter triples: 0 | rank-four h: 4 triples: 16384 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 32768 individually 0 jointly 0
    record (3, 56) orbit size 18 class zero_pair zero planes 1 found by the 3-plane test: False | individually compatible a_i: [0, 0, 0] joint prefilter triples: 0 | rank-four h: 4 triples: 16384 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 32768 individually 0 jointly 0
    record (3, 80) orbit size 27 class zero_pair zero planes 1 found by the 3-plane test: True | individually compatible a_i: [0, 0, 22] joint prefilter triples: 0 | rank-four h: 4 triples: 16384 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 32768 individually 0 jointly 0
    record (3, 240) orbit size 27 class zero_pair zero planes 1 found by the 3-plane test: False | individually compatible a_i: [2, 0, 2] joint prefilter triples: 0 | rank-four h: 4 triples: 16384 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 32768 individually 0 jointly 0
    record (3, 504) orbit size 9 class zero_pair zero planes 1 found by the 3-plane test: False | individually compatible a_i: [0, 0, 0] joint prefilter triples: 0 | rank-four h: 4 triples: 16384 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 32768 individually 0 jointly 0
    record (7, 24) orbit size 18 class zero_pair zero planes 1 found by the 3-plane test: False | individually compatible a_i: [1, 1, 1] joint prefilter triples: 0 | rank-four h: 4 triples: 40960 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 53248 individually 0 jointly 0
    record (7, 216) orbit size 27 class zero_pair zero planes 1 found by the 3-plane test: False | individually compatible a_i: [0, 0, 1] joint prefilter triples: 0 | rank-four h: 4 triples: 40960 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 53248 individually 0 jointly 0
    record (9, 128) orbit size 54 class zero_pair zero planes 1 found by the 3-plane test: True | individually compatible a_i: [25, 23, 23] joint prefilter triples: 0 | rank-four h: 4 triples: 40960 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 53248 individually 0 jointly 0
    record (9, 384) orbit size 27 class zero_pair zero planes 1 found by the 3-plane test: True | individually compatible a_i: [128, 2, 2] joint prefilter triples: 0 | rank-four h: 4 triples: 40960 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 53248 individually 0 jointly 0
    record (11, 64) orbit size 108 class zero_pair zero planes 1 found by the 3-plane test: True | individually compatible a_i: [50, 42, 40] joint prefilter triples: 0 | rank-four h: 4 triples: 0 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 8192 individually 0 jointly 0
    record (27, 27) orbit size 27 class zero_pair zero planes 1 found by the 3-plane test: False | individually compatible a_i: [0, 3, 3] joint prefilter triples: 0 | rank-four h: 4 triples: 0 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 16384 individually 0 jointly 0
    record (27, 128) orbit size 27 class zero_pair zero planes 1 found by the 3-plane test: True | individually compatible a_i: [22, 22, 22] joint prefilter triples: 8 | rank-four h: 4 triples: 0 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 8192 individually 0 jointly 0
    record (27, 320) orbit size 27 class zero_pair zero planes 1 found by the 3-plane test: False | individually compatible a_i: [0, 3, 3] joint prefilter triples: 0 | rank-four h: 4 triples: 16384 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 32768 individually 0 jointly 0
    record (27, 347) orbit size 27 class zero_pair zero planes 1 found by the 3-plane test: False | individually compatible a_i: [0, 4, 4] joint prefilter triples: 0 | rank-four h: 4 triples: 0 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 16384 individually 0 jointly 0
    record (27, 448) orbit size 27 class zero_pair zero planes 1 found by the 3-plane test: False | individually compatible a_i: [16, 16, 16] joint prefilter triples: 8 | rank-four h: 4 triples: 0 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 8192 individually 0 jointly 0
    record (63, 192) orbit size 9 class zero_pair zero planes 1 found by the 3-plane test: False | individually compatible a_i: [1, 1, 1] joint prefilter triples: 0 | rank-four h: 4 triples: 40960 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 53248 individually 0 jointly 0
    record (222, 30) orbit size 27 class zero_pair zero planes 1 found by the 3-plane test: False | individually compatible a_i: [3, 3, 0] joint prefilter triples: 0 | rank-four h: 4 triples: 0 individually compatible: 0 jointly compatible: 0 | without v_3 != 0: triples 16384 individually 0 jointly 0
    dimension-three records: 22 {'h': 88, 'triples': 483328, 'individually compatible': 168, 'jointly compatible': 0, 'weak triples': 782336, 'weak individually compatible': 168, 'weak jointly compatible': 0}

    Repository cover.cpp (compiled without NDEBUG) on the auditor's records
    (python3 audit_lb_phase_c_10.py dump FILE; different coordinates on K):
    22 dimension-three records:   all individual 12  common 2  ((27,128), (27,448))
    30085 dimension-four records: all individual 26640  common 8707  remaining orbits 60  weighted cases 2574

The last line agrees with the archive (8707 four-dimensional records, 60
orbits, 2574 pairs).

### Not checked

The graph stage for the 8707 four-dimensional records (12790 records,
1371136 triples, 47096, 280, 952 graph lifts) and the 7616 final linear
systems were NOT reproduced. The exclusion of the four-dimensional records
rests on the archived run only. The 210 pairs with dim D = 2, the branch
b != 0 and the case (6,6) are open in the file itself.

### Verdict

second AI audit: gap repaired (ten untested dimension-three projected
spaces, now excluded by a supplementary run; five counts corrected). Hand
arguments: no gap found. A later pass should reproduce the graph stage for
the four-dimensional records with an independent program (C needed), and
check with a planted instance that the final linear system accepts a true
decomposition (positive control).

## Pass 2, 2026-12-18 (second AI audit, run 280, checklist item 24c-10)

Audited blob: b913ed3 (shallow clone, so the last commit touching the file cannot be
named; the file ends with the auditor revision of pass 1 and no research
commit exists after 2026-12-15). Scope: the whole file reread
(103 lines, including the auditor revision); this pass does the two things
pass 1 left open: an independent reproduction of the graph stage for the
four-dimensional projected spaces and of the 7616 final systems, and a
positive control for the final solver.

### Hand arguments (rederived for the dimension-four graph stage)

- U4 -> Ubar is injective when dim Ubar = 4, so V_i (the U4 part of
  B_i = a_i c + V_i, b = 0) is THE lift of D_i, and one may take U_i = V_i.
  With B_i = D_i + c w_i and a_i = a_i' + eps_i c: V_i = D_i + c (w_i + a_i'),
  so a_i' = v_i + w_i. OK.
- H = sum h_ij U_i U_j = sum h_ij D_i D_j + c sum h_ij (v_i D_j + D_i v_j)
  (c^2 = 0, squarefree commutative algebra); the two parts lie in
  Lambda K' and c Lambda K', direct summands, so both vanish. h runs over
  the 28 alternating 4 x 4 matrices of pfaffian 1. Changing R by an element
  of D is a change of basis, absorbed by h. OK.
- W = <e_p> + L with lambda(e_p) = 1: X + e_p iota(X) is killed by iota for
  every X, so C0 = e_p c + C_L with C_L in Lambda^2 L. OK.
- The final system is linear in C_L once (U4, a_i) are fixed; 2^3 choices
  of eps. OK.

### Test (new script, written from the text; graph.py, graph_cover.cpp,
restore.py of the archive not read)

    python3 audits/scripts/audit_lb_phase_c_10_pass2.py SURVIVORS      (13 s)

The graph stage is run on ALL 30085 four-dimensional records, without the
joint prefilter (a jointly compatible triple of the graph stage passes the
prefilter a fortiori, so the last four numbers must agree with the
archive). SURVIVORS = cover-survivors.txt, written by the archive program
cover.cpp on the dump of audit_lb_phase_c_10.py (30107 records, 8709 pass:
8707 of dimension four and the two of dimension three found in pass 1);
it is used only to print the statistics restricted to the prefilter set.

    orbits with dim D = 3 surviving LB32, c != 0: 105 pairs 4284
    all four-dimensional records: {'spaces': 30085, '(space, h)': 44396, 'triples': 7960320, 'individually compatible': 67293, 'jointly compatible': 280, 'spaces with a jointly compatible triple': 36}
       projected kernel dimensions: [(5, 5760), (6, 19708), (7, 12024), (8, 3872), (9, 672), (10, 1327), (11, 952), (12, 81)]  number of h per space: [(1, 19280), (2, 9308), (3, 148), (4, 1067), (6, 234), (8, 48)]
    restricted to the 8707 records of SURVIVORS: {'spaces': 8707, '(space, h)': 12786, 'triples': 1362944, 'individually compatible': 47096, 'jointly compatible': 280}
       projected kernel dimensions: [(5, 648), (6, 8520), (7, 2250), (8, 1186), (9, 61), (10, 72), (11, 49)]  number of h per space: [(1, 5292), (2, 3131), (3, 24), (4, 204), (6, 52), (8, 4)]
    orbits with a jointly compatible triple: 6 [((3, 24), 54), ((9, 384), 27), ((11, 64), 108), ((15, 64), 54), ((15, 448), 18), ((63, 192), 9)] pairs 270
    distinct (space, h) with a jointly compatible triple: 52
    jointly compatible (space, h, triple): 280  graph lifts: 952  final systems: 7616  consistent: 0
    planted positive controls of the final solver (all consistent): 120

Comparison with the archive (results.txt):

| quantity | archive | this pass |
|---|---|---|
| (space, h) records in the prefilter set | 12790 | 12786 + 4 (the dimension-three record (27, 128), pass 1) |
| triples | 1371136 | 1362944 + 8192 |
| individually compatible | 47096 | 47096 |
| jointly compatible triples | 280 | 280 (also 280 over all 30085 records) |
| (space, h) records carrying one | 52 | 52 (36 distinct spaces) |
| orbits, pairs | 6, 270 | 6, 270 |
| projected kernel dimension histogram | 5: 648, 6: 8520, 7: 2250, 8: 1186, 9: 61, 10: 72, 11: 53 | same, with 11: 49 + 4 |
| number of h per record | 1: 5292, 2: 3131, 3: 24, 4: 205, 6: 52, 8: 4 | same, with 4: 204 + 1 |
| graph lifts | 952 | 952 |
| final systems, consistent | 7616, 0 | 7616, 0 |

For every one of the 952 lifts the script asserts, in W coordinates:
U_i in Lambda^2 L; B_i = D_i + c w_i; B_i + a_i' c = U_i; and
sum h_ij U_i U_j = 0 (the kernel relation multiplied back). Positive
control: for 120 (lift, eps) the targets T_i are replaced by
a_i (e_p c + C*) + (random element of W.U4), C* random in Lambda^2 L; the
same solver reports all 120 consistent, so the 7616 inconsistencies are not
an artefact of the solver.

Remark (not a finding): outside the prefilter set the graph stage sees
31610 more (space, h) records (projected kernel dimension up to 12) and
20197 more individually compatible triples, none jointly compatible, as it
must be.

### Not checked

The prefilter set itself (8707) is the output of the archive program
cover.cpp on the auditor's records, as in pass 1; it is no longer needed
for the exclusion, since this pass runs the graph stage on all records.
No planted control for the graph-stage kernel equation other than the
assertion sum h_ij U_i U_j = 0 on the 952 real lifts. The interface
results LB29 to LB31 are those of items 24c-9 (audited separately). The
210 pairs with dim D = 2, b != 0 and (6,6) are open in the file itself
(frozen by the owner).

### Verdict

second AI audit: no gap found (pass 2). The exclusion of the
four-dimensional records no longer rests on the archived run only. File
unchanged in this pass.
