# Polynomial-time test of tightness of a support (R122): L = {u : u1(a)+u2(b)+u3(c) = 0 on Phi}; tight iff no 'same-part pair' equation is implied by L.
import itertools, random, sympy as sp
def tight(Phi,dims):
    off=[0,dims[0],dims[0]+dims[1]]; n=sum(dims)
    M=sp.Matrix([[1 if j in (a+off[0],b+off[1],c+off[2]) else 0 for j in range(n)] for a,b,c in Phi]) if Phi else sp.zeros(0,n)
    N=M.nullspace()   # basis of L
    if not N: return False
    B=sp.Matrix.hstack(*N)
    for f in range(3):
        for i,j in itertools.combinations(range(dims[f]),2):
            if all(B[off[f]+i,k]==B[off[f]+j,k] for k in range(B.shape[1])): return False
    return True
def tight_brute(Phi,dims,R=4):
    # search injective labels in [-R,R]
    rng=range(-R,R+1)
    for u1 in itertools.permutations(rng,dims[0]):
        for u2 in itertools.permutations(rng,dims[1]):
            # u3 determined by first element containing c
            u3={}
            ok=True
            for a,b,c in Phi:
                v=-(u1[a]+u2[b])
                if c in u3 and u3[c]!=v: ok=False;break
                u3[c]=v
            if ok and len(set(u3.values()))==len(u3): return True
    return False
rnd=random.Random(1); agree=0; tot=0
for t in range(150):
    d=[3,3,3]; Phi=sorted({tuple(rnd.randrange(3) for _ in range(3)) for _ in range(rnd.randint(2,6))})
    # only consider Phi where every z-index used appears (unused indices make injectivity trivially satisfiable)
    a=tight(Phi,d); used=[sorted({e[f] for e in Phi}) for f in range(3)]
    Phi2=[tuple(used[f].index(e[f]) for f in range(3)) for e in Phi]; d2=[len(x) for x in used]
    a2=tight(Phi2,d2); b=tight_brute(Phi2,d2); tot+=1; agree+=(a2==b)
print(f"linear-algebra test vs brute force (labels in [-4,4]): {agree}/{tot} agree")
