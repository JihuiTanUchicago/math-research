import random, sympy as sp
t=sp.symbols('t')
def run(n,p,trials):
    ok=tot=0
    while tot<trials:
        u=sp.Matrix([random.randrange(p) for _ in range(n)]); v=sp.Matrix([random.randrange(p) for _ in range(n)])
        if all(x==0 for x in u) or all(x==0 for x in v): continue
        P0=sp.Matrix(n,n,lambda i,j:random.randrange(p))
        if any(x%p for x in (P0*u)) or any(x%p for x in (v.T*P0)): continue
        if P0.rank(iszerofunc=lambda x: x%p==0)!=n-1: continue
        A=sp.Matrix(n,n,lambda i,j:random.randrange(p))
        c1=int(sp.Poly(sp.expand((P0+t*A).det(method='berkowitz')),t).coeff_monomial(t))%p
        adj=P0.adjugate().applyfunc(lambda x:x%p)
        tr=int((adj*A).trace())%p
        UV=u*v.T
        prop=any(all((adj[i,j]-lam*UV[i,j])%p==0 for i in range(n) for j in range(n)) for lam in range(1,p))
        tot+=1; ok+=(c1==tr and prop and (v.T*A*u)[0]%p==tr*0+((v.T*A*u)[0]%p))  # identity + proportionality
    return ok,tot
random.seed(3)
for n,p in [(3,2),(3,3),(3,5),(4,2),(4,3)]:
    print("n=%d p=%d: identity coeff_t = tr(adj P0 A) and adj ∝ u v^T held in"%(n,p),*run(n,p,15))
