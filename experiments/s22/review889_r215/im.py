import itertools, numpy as np
def im(a,b,c):
    T=[((i,j),(j,k),(k,i)) for i in range(a) for j in range(b) for k in range(c)]
    best=None
    for size in range(len(T),0,-1):
        for S in itertools.combinations(range(len(T)),size):
            sel=[T[s] for s in S]
            if any(len({t[d] for t in sel})<size for d in range(3)): continue
            U=[{t[d] for t in sel} for d in range(3)]
            if sum(all(t[d] in U[d] for d in range(3)) for t in T)==size:
                return size,sel
print("<3,3,2> induced matching:",im(3,3,2))
# flattening: contract A factor of <3,3,2> with Y, matrix B x C
def minrank(a,b,c,p=2):
    B=[(j,k) for j in range(b) for k in range(c)]; C=[(k,i) for k in range(c) for i in range(a)]
    rk=set()
    import sympy
    for Y in itertools.product(range(p),repeat=a*b):
        if not any(Y): continue
        M=np.zeros((len(B),len(C)),dtype=int)
        for i in range(a):
            for j in range(b):
                for k in range(c):
                    M[B.index((j,k)),C.index((k,i))]+=Y[i*b+j]
        M=sympy.Matrix(M)
        r=M.rank(iszerofunc=lambda x: x % p == 0) if False else None
        # rank mod p via GF elimination
        A=[list(map(lambda v:v%p,row)) for row in M.tolist()]
        r=0; cols=len(A[0])
        for col in range(cols):
            piv=next((x for x in range(r,len(A)) if A[x][col]),None)
            if piv is None: continue
            A[r],A[piv]=A[piv],A[r]; inv=pow(A[r][col],-1,p)
            A[r]=[v*inv%p for v in A[r]]
            for x in range(len(A)):
                if x!=r and A[x][col]: f=A[x][col]; A[x]=[(vx-f*vr)%p for vx,vr in zip(A[x],A[r])]
            r+=1
        rk.add(r)
    return sorted(rk)
print("<3,3,2> ranks of nonzero A-slices over F_2:",minrank(3,3,2,2))
print("<3,3,2> ranks of nonzero A-slices over F_3:",minrank(3,3,2,3))
print("<4,4,3> ranks of nonzero A-slices over F_2:",minrank(4,4,3,2))
