import random, sympy as sp
t=sp.symbols('t')
def blockdiag(P,n): 
    M=sp.zeros(n*n,n*n)
    for G in range(n): M[G*n:(G+1)*n,G*n:(G+1)*n]=P
    return M
def test_step1(n,r,p,trials):
    bad=0
    for _ in range(trials):
        X=sp.Matrix(n*n,r,lambda i,j:random.randrange(p)); Z=sp.Matrix(n*n,r,lambda i,j:random.randrange(p))
        P0=sp.Matrix(n,n,lambda i,j:random.randrange(p)); P1=sp.Matrix(n,n,lambda i,j:random.randrange(p))
        Phi=P0+t*P1
        f=sp.Poly((X.T*blockdiag(Phi,n)*Z).det(method='berkowitz'),t,modulus=p)
        g=sp.Poly(Phi.det(method='berkowitz'),t,modulus=p)
        if g.is_zero: continue
        if not f.rem(g).is_zero: bad+=1
    return bad
random.seed(1)
print("Step1 n=3 r=7 p=5: non-divisible cases out of 30:",test_step1(3,7,5,30))
print("Step1 n=3 r=7 p=2: non-divisible cases out of 30:",test_step1(3,7,2,30))
print("control n=3 r=6 p=7: non-divisible cases out of 30:",test_step1(3,6,7,30))
print("Step1 n=4 r=13 p=7: non-divisible cases out of 8:",test_step1(4,13,7,8))
# Step 4: coefficient of t in det(P0+tA) equals tr(adj(P0)A); adj of rank n-1 = lambda u v^T
def test_step4(n,p,trials):
    ok=0;tot=0
    for _ in range(trials):
        u=sp.Matrix(n,1,lambda i,j:random.randrange(p)); v=sp.Matrix(n,1,lambda i,j:random.randrange(p))
        if all(x%p==0 for x in u) or all(x%p==0 for x in v): continue
        # build P0 with kernel <u>, image v^perp: P0 = B*C where columns of B span v^perp, C has kernel u
        # random matrices until conditions hold (mod p)
        for _ in range(200):
            P0=sp.Matrix(n,n,lambda i,j:random.randrange(p))
            P0=P0-P0*u*sp.Matrix([[0]*n]) # placeholder
            # project: P0 := (I - w v^T/(v^T w)) P0 (I - u s^T/(s^T u)) with random w,s
            w=sp.Matrix(n,1,lambda i,j:random.randrange(p)); s=sp.Matrix(n,1,lambda i,j:random.randrange(p))
            a=(v.T*w)[0]%p; b=(s.T*u)[0]%p
            if a==0 or b==0: continue
            ia=pow(int(a),-1,p); ib=pow(int(b),-1,p)
            P0=((sp.eye(n)-w*v.T*ia)*P0*(sp.eye(n)-u*s.T*ib)).applyfunc(lambda x:x%p)
            if sp.Matrix(P0).rank(iszerofunc=lambda x:x%p==0)==n-1: break
        A=sp.Matrix(n,n,lambda i,j:random.randrange(p))
        c1=sp.Poly((P0+t*A).det(),t,modulus=p).coeff_monomial(t)
        adj=P0.adjugate().applyfunc(lambda x:x%p)
        tr=(adj*A).trace()%p
        # adj proportional to u v^T ?
        UV=(u*v.T).applyfunc(lambda x:x%p)
        prop=any(all((adj[i,j]-lam*UV[i,j])%p==0 for i in range(n) for j in range(n)) for lam in range(1,p))
        tot+=1; ok+= (int(c1)%p==tr%p) and prop and (P0*u).applyfunc(lambda x:x%p).is_zero_matrix and (v.T*P0).applyfunc(lambda x:x%p).is_zero_matrix
    return ok,tot
print("Step4 checks (n=3,p=5):",test_step4(3,5,20)); print("Step4 checks (n=4,p=3):",test_step4(4,3,20)); print("Step4 checks (n=3,p=2):",test_step4(3,2,20))
