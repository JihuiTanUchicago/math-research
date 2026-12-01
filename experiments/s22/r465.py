# r465.py (round 465): calibration for the symmetric lemmas (R077, R078).
# (1) Identity: for quadratic forms Phi_j with sum_j Phi_j^2 = 0 (a kernel element of S^2(S^2V)->S^4V),
#     sum_j Phi_j(x,y) Phi_j = - sum_j (d_x Phi_j)(d_y Phi_j)   where Phi(x,y) = (1/2) d_x d_y Phi.
#     Test on kernel elements built from 2x2-minor relations (x1x2)(x3x4)=(x1x3)(x2x4) written as sums of squares over C.
# (2) The nilpotent-symmetric bound: random linear spaces of complex symmetric nilpotent matrices are tr(N^2)-isotropic.
import sympy as sp, random
X=sp.symbols('x1:7'); I=sp.I
random.seed(1)
def sq_terms_of_product(g,h):
    # g*h = ((g+h)/2)^2 - ((g-h)/2)^2 = ((g+h)/2)^2 + (I*(g-h)/2)^2
    return [(g+h)/2, I*(g-h)/2]
ok=0; tot=0
for trial in range(20):
    a,b,c,d=random.sample(X,4)
    lam=random.randint(1,5)
    # kernel: lam*[(ab)(cd) - (ac)(bd)] = 0 as product sum; write as sum of squares with 4 terms
    Phis=sq_terms_of_product(lam*a*b,c*d)+[I*t for t in sq_terms_of_product(lam*a*c,b*d)]
    assert sp.expand(sum(P**2 for P in Phis))==0
    u,v=random.sample(X,2)
    lhs=sum(sp.Rational(1,2)*sp.diff(P,u,v)*P for P in Phis)
    rhs=-sum(sp.diff(P,u)*sp.diff(P,v) for P in Phis)/1
    tot+=1; ok+= sp.expand(2*lhs-rhs)==0
print('identity checks',ok,'of',tot)
