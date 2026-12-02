# Randomized test of tightness of a TENSOR (R123): T tight iff a random element (X,Y,Z) of its annihilator Lie algebra g_T
# has all three characteristic polynomials squarefree (distinct eigenvalues).
import sympy as sp, random, itertools
def annihilator(T,dims):
    a,b,c=dims; nv=a*a+b*b+c*c
    syms=sp.symbols(f'v0:{nv}'); X=sp.Matrix(a,a,syms[:a*a]); Y=sp.Matrix(b,b,syms[a*a:a*a+b*b]); Z=sp.Matrix(c,c,syms[a*a+b*b:])
    eqs=[]
    for i,j,k in itertools.product(range(a),range(b),range(c)):
        e=sum(X[i,i2]*T.get((i2,j,k),0) for i2 in range(a))+sum(Y[j,j2]*T.get((i,j2,k),0) for j2 in range(b))+sum(Z[k,k2]*T.get((i,j,k2),0) for k2 in range(c))
        eqs.append(e)
    M=sp.Matrix([[sp.diff(e,s) for s in syms] for e in eqs])
    return M.nullspace(), (a,b,c)
def tight(T,dims,trials=3,seed=0):
    N,(a,b,c)=annihilator(T,dims); rng=random.Random(seed)
    if not N: return False
    for _ in range(trials):
        v=sum((rng.randint(-50,50)*n for n in N), sp.zeros(len(N[0]),1))
        X=sp.Matrix(a,a,list(v[:a*a])); Y=sp.Matrix(b,b,list(v[a*a:a*a+b*b])); Z=sp.Matrix(c,c,list(v[a*a+b*b:]))
        ok=True
        for M in (X,Y,Z):
            p=M.charpoly().as_expr(); 
            if sp.discriminant(p) == 0 if M.shape[0]>1 else False: ok=False;break
        if ok: return True
    return False
W={(1,0,0):1,(0,1,0):1,(0,0,1):1}
unit={(i,i,i):1 for i in range(3)}
MM2={}
for i,j,k in itertools.product(range(2),repeat=3): MM2[(2*i+j,2*j+k,2*k+i)]=1
rng=random.Random(5); gen={c:rng.randint(1,9) for c in itertools.product(range(3),repeat=3)}
# a tight support with generic coefficients (cyclic group Z3 algebra pattern a+b+c=0 mod 3 -> not injective; use a+b=c labels): support {(i,j,k): i+j=k} in [2]x[2]x[3]
tsup={(i,j,i+j):rng.randint(1,9) for i in range(2) for j in range(2)}
# W in a random basis (still tight as a tensor)
import numpy as np
def change(T,dims,seed):
    r=random.Random(seed); P=[sp.Matrix(d,d,lambda i,j:r.randint(-3,3)) for d in dims]
    while any(p.det()==0 for p in P): P=[sp.Matrix(d,d,lambda i,j:r.randint(-3,3)) for d in dims]
    out={}
    for (i,j,k),v in T.items():
        for i2,j2,k2 in itertools.product(range(dims[0]),range(dims[1]),range(dims[2])):
            out[(i2,j2,k2)]=out.get((i2,j2,k2),0)+v*P[0][i2,i]*P[1][j2,j]*P[2][k2,k]
    return {k:v for k,v in out.items() if v!=0}
cases=[("W",W,[2,2,2]),("W random basis",change(W,[2,2,2],1),[2,2,2]),("unit <3>",unit,[3,3,3]),("unit <3> random basis",change(unit,[3,3,3],2),[3,3,3]),
       ("<2,2,2>",MM2,[4,4,4]),("tight support generic coeffs",tsup,[2,2,3]),("generic 3x3x3",gen,[3,3,3])]
for name,T,d in cases: print(f"{name}: tight = {tight(T,d)}",flush=True)
