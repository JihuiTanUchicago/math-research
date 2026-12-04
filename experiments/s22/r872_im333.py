import itertools
n=3
cells=[((i,j),(j,k),(k,i)) for i in range(n) for j in range(n) for k in range(n)]
best=0; bestS=None
def induced(S):
    A={c[0] for c in S}; B={c[1] for c in S}; C={c[2] for c in S}
    if len(A)<len(S) or len(B)<len(S) or len(C)<len(S): return False
    Sset=set(S)
    return not any(c not in Sset and c[0] in A and c[1] in B and c[2] in C for c in cells)
for k in range(9,0,-1):
    for S in itertools.combinations(cells,k):
        if induced(S): print('induced matching size',k,S); raise SystemExit
