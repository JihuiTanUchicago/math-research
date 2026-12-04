import sympy as sp, itertools
a,b,c,d=sp.symbols('a b c d')
Phi=sp.Matrix([[a,b],[c,d]])
Z2=sp.zeros(2)
for name,M in [('diag',sp.diag(Phi,Phi)),('anti',sp.Matrix(sp.BlockMatrix([[Z2,Phi],[Phi.T,Z2]])))]:
    bad=[]
    for R in itertools.combinations(range(4),3):
        for C in itertools.combinations(range(4),3):
            m=sp.expand(M.extract(list(R),list(C)).det())
            if m==0: continue
            q=sp.cancel(m/Phi.det())
            if not (q.is_polynomial(a,b,c,d) and sp.Poly(q,a,b,c,d).total_degree()==1 and len(sp.Poly(q,a,b,c,d).terms())==1):
                bad.append((R,C,m))
    print(name,'bad minors:',bad)
# Cauchy-Binet: generic X,Z
X=sp.Matrix(4,3,lambda i,j: sp.Symbol(f'x{i}{j}'))
Zm=sp.Matrix(4,3,lambda i,j: sp.Symbol(f'z{i}{j}'))
R=X.T*sp.diag(Phi,Phi)*Zm
q,r=sp.div(sp.Poly(sp.expand(R.det()),a,b,c,d), sp.Poly(Phi.det(),a,b,c,d))
print('remainder zero:',r.is_zero, 'quotient degree in Phi:',q.total_degree())
# irreducibility of a^2+bc
for p in [2,3,5,7]:
    print(p, sp.factor_list(a**2+b*c, modulus=p))
print('Q', sp.factor_list(a**2+b*c))
