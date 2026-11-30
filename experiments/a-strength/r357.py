# r357.py: check of the triangle configuration used in R038, for the codes (a, b, a+b, a+lam*b) and each fixed group g.
# For the subgroup H = ker(l_g): parameters with l_g = a'; other forms l_k = mu_k a' + nu_k b'.  Plane {sum nu_k r_k = 0},
# small directions r_k (k != g), target direction sum mu_k r_k.  Triangle: 0, v1, v2 with r_{k1}(v1) = 0, r_{k2}(v2) = 0,
# r_{k3}(v1 - v2) = 0.  Check: each r_k takes 2 values on the triangle and the target form takes 3.
import sys
from itertools import product
def check(p,lam):
    forms=[(1,0),(0,1),(1,1),(1,lam%p)]       # l_k(a,b) = f[0] a + f[1] b
    out=[]
    for g in range(4):
        fg=forms[g]
        # new parameters: a' = l_g(a,b); choose b' = a if fg[1] != 0 else b ; invert
        others=[k for k in range(4) if k!=g]
        # find the direction h in F_p^2 spanning ker l_g (the translation direction), and a complement e with l_g(e) = 1
        h=next(v for v in product(range(p),repeat=2) if v!=(0,0) and (fg[0]*v[0]+fg[1]*v[1])%p==0)
        e=next(v for v in product(range(p),repeat=2) if (fg[0]*v[0]+fg[1]*v[1])%p==1)
        mu={k:(forms[k][0]*e[0]+forms[k][1]*e[1])%p for k in others}; nu={k:(forms[k][0]*h[0]+forms[k][1]*h[1])%p for k in others}
        assert all(nu[k] for k in others)
        plane=[r for r in product(range(p),repeat=3) if sum(nu[k]*r[i] for i,k in enumerate(others))%p==0]
        tgt=lambda r: sum(mu[k]*r[i] for i,k in enumerate(others))%p
        good=False
        for v1 in plane:
            if v1==(0,0,0) or v1[0]!=0: continue
            for v2 in plane:
                if v2==(0,0,0) or v2[1]!=0 or (v1[2]-v2[2])%p!=0: continue
                tri=[(0,0,0),v1,v2]
                sizes=[len({r[i] for r in tri}) for i in range(3)]
                if sizes==[2,2,2] and len({tgt(r) for r in tri})==3: good=True
        out.append(good)
    return out
for p in (5,7,11,13):
    for lam in (2,3):
        print('p',p,'lambda',lam,'triangle exists for fixed group x,y,z,w:',check(p,lam))
