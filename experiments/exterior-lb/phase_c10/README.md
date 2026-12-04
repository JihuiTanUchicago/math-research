# Joint contraction/graph exclusion for Q3

Run from this directory (uses ../pilot.py):

```sh
python contract.py
python generate.py
g++ -O3 cover.cpp -o cover && ./cover
python graph.py
g++ -O3 graph_cover.cpp -o graph_cover && ./graph_cover
python restore.py
```

Do NOT compile with NDEBUG: some linear equation insertions occur inside assertions.
The scripts were consolidated from executed local programs; graph.py includes
both the dimension-three and dimension-four cases, as in the combined rerun.
restore.py stops if any degree-one instance is consistent. All intermediate
records are generated locally. No complete exclusion of (5,4) is claimed:
the 210 low-dimensional contraction pairs and the b≠0 branch remain open.

Auditor note (2026-12-04, second AI audit): the zero-pair test in classify
(contract.py) and completions (generate.py) examines only 3 of the 7 planes
of D; see the Auditor revision in proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md
and audits/scripts/audit_lb_phase_c_10_dim3.py for the supplementary run.
The scripts and results.txt are left as archived.
