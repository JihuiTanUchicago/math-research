# Round 1078: tight-support lemma test for mu_2(4) >= 9.
# If T (multiplication in F_16 over F_2) had a rank-8 decomposition sum a_l (x) b_l (x) c_l, then C_A, C_B, C_C
# (x -> (a_l(x))_l etc.) are [8,4,>=4] binary codes, hence each is the extended Hamming code up to a coordinate
# permutation (uniqueness of the [8,4,4] code). Tight-support lemma: if a(x) has weight exactly 4 = n, then its support
# S is an information set of C_B (and of C_C), because M_x = sum_{l in S} a_l(x) b_l (x) c_l has rank 4.
# For the [8,4,4] code a 4-set S is an information set iff S is not the support of a weight-4 word (a 'plane').
# So the plane families P_A, P_B, P_C (14 planes each) must be pairwise disjoint as families of 4-subsets.
# Check: does there exist a permutation pi of the 8 coordinates with P and pi(P) disjoint?
from itertools import permutations, combinations
pts = list(range(8))            # points of AG(3,2): 3-bit vectors
def plane_family():
    planes = set()
    for S in combinations(pts, 4):
        # S is an affine plane iff XOR of all elements is 0 and they are not ... in AG(3,2) a 4-set is a plane iff a^b^c^d = 0
        a, b, c, d = S
        if a ^ b ^ c ^ d == 0: planes.add(frozenset(S))
    return planes
P = plane_family()
print("planes:", len(P))
good = []
for perm in permutations(pts):
    Q = {frozenset(perm[i] for i in S) for S in P}
    if not (P & Q): good.append(perm)
print("permutations pi with P and pi(P) disjoint:", len(good))
# three pairwise-disjoint families: need pi1, pi2 with P, pi1 P, pi2 P pairwise disjoint
fams = {}
for perm in good:
    Q = frozenset(frozenset(perm[i] for i in S) for S in P)
    fams[Q] = perm
fl = list(fams)
print("distinct families disjoint from P:", len(fl))
cnt = 0
for i in range(len(fl)):
    for j in range(i+1, len(fl)):
        if not (fl[i] & fl[j]): cnt += 1
print("pairs of families pairwise disjoint with P (triples P, Q1, Q2):", cnt)
