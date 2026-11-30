# Round 42: exact strength-1 test for R_G = a ^ T_G over F2 (ordinary strength,
# factors anywhere in Lambda^2), via the annihilator: R = AB implies A R = 0.
import itertools, sys
def pmul(P,Q):
    out=set()
    for m in P:
        for q in Q:
            if m&q==0: out^={m|q}
    return out
def nullspace(rows,m):  # rows: ints (bitmasks over m columns)
    piv={}
    for r in rows:
        while r:
            h=r.bit_length()-1
            if h in piv: r^=piv[h]
            else: piv[h]=r; break
    # reduce
    for h in sorted(piv):
        for g in piv:
            if g!=h and (piv[g]>>h)&1: piv[g]^=piv[h]
    free=[c for c in range(m) if c not in piv]; out=[]
    for f in free:
        v=1<<f
        for h in piv:
            if (piv[h]>>f)&1: v|=1<<h
        out.append(v)
    return out
def inspan(vecs,t):
    piv={}
    for r in vecs:
        while r:
            h=r.bit_length()-1
            if h in piv: r^=piv[h]
            else: piv[h]=r; break
    while t:
        h=t.bit_length()-1
        if h not in piv: return False
        t^=piv[h]
    return True
def strength1(R,N):
    quads=[(1<<i)|(1<<j) for i,j in itertools.combinations(range(N),2)]
    deg6={m:i for i,m in enumerate(sum(1<<k for k in c) for c in itertools.combinations(range(N),6))}
    deg4={m:i for i,m in enumerate(sum(1<<k for k in c) for c in itertools.combinations(range(N),4))}
    # A R = 0: for each degree-6 monomial an equation in the coefficients of A
    eq=[0]*len(deg6)
    for qi,q in enumerate(quads):
        for m in R:
            if m&q==0: eq[deg6[m|q]]^=1<<qi
    ns=nullspace([e for e in eq if e],len(quads))
    d=len(ns)
    Rv=0
    for m in R: Rv|=1<<deg4[m]
    def vec(A):
        cols=[]
        for q in quads:
            v=0
            for m in A:
                if m&q==0: v^=1<<deg4[m|q]
            cols.append(v)
        return cols
    if d>22: return None,d
    for c in range(1,1<<d):
        a=0
        for i in range(d):
            if (c>>i)&1: a^=ns[i]
        A={quads[i] for i in range(len(quads)) if (a>>i)&1}
        if inspan(vec(A),Rv): return True,d
    return False,d
def RG(n,edges):
    # variables: u_0..u_{n-1}, a, x_e
    a=n; R=set()
    for k,(i,j) in enumerate(edges):
        R^={(1<<i)|(1<<j)|(1<<a)|(1<<(n+1+k))}
    return R,n+1+len(edges)
tests={'edge':(2,[(0,1)]),'2 disjoint edges':(4,[(0,1),(2,3)]),'path P3':(3,[(0,1),(1,2)]),
 'triangle':(3,[(0,1),(1,2),(0,2)]),'path P4':(4,[(0,1),(1,2),(2,3)]),'C4':(4,[(0,1),(1,2),(2,3),(0,3)])}
for name,(n,E) in tests.items():
    R,N=RG(n,E); res,d=strength1(R,N)
    print(name,'N',N,'ann dim',d,'strength 1:',res); sys.stdout.flush()
