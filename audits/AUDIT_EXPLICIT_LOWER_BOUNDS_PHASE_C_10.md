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
