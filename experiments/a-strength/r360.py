# r360.py (round 352): (2) cross ratios for the four subgroups; (1) entropy optimization of sums-differences configurations.
from fractions import Fraction as Fr
from itertools import combinations, product
import numpy as np
from scipy.optimize import minimize
print('(2) target slope s in the normalization small slopes = {0,1,inf}, for the subgroup fixing each group')
def orbit(s): return sorted({s,1-s,1/s,1/(1-s),s/(s-1),(s-1)/s})
for lam in (2,3,4,5):
    forms=[(1,0),(0,1),(1,1),(1,lam)]
    for g in range(4):
        fg=forms[g]; oth=[k for k in range(4) if k!=g]
        h=(fg[1],-fg[0]) ; e=(1,0) if fg[0]==1 else (0,1)
        assert fg[0]*h[0]+fg[1]*h[1]==0 and fg[0]*e[0]+fg[1]*e[1]==1
        mu=[forms[k][0]*e[0]+forms[k][1]*e[1] for k in oth]; nu=[forms[k][0]*h[0]+forms[k][1]*h[1] for k in oth]
        s=Fr((mu[1]*nu[2]-mu[2]*nu[1])*nu[0],(mu[0]*nu[2]-mu[2]*nu[0])*nu[1])
        print(' lambda',lam,'fixed','xyzw'[g],'s =',s,'orbit',[str(x) for x in orbit(s)],'same as orbit of 1-lambda:',orbit(s)==orbit(Fr(1-lam)))
def H(q):
    q=q[q>1e-300]; return float(-(q*np.log(q)).sum())
def proj(pts,vals,P):
    d={}
    for v,w in zip(vals,P): d[v]=d.get(v,0)+w
    return np.array(list(d.values()))
def best(pts,lam,tries=4,seed=0):
    f=[[i for i,j in pts],[j for i,j in pts],[i+lam*j for i,j in pts]]; t=[i+(lam-1)*j for i,j in pts]
    def ratio(P):
        den=max(H(proj(pts,v,P)) for v in f)
        return H(proj(pts,t,P))/den if den>1e-6 else 0.0
    def obj(x):
        P=np.exp(x-x.max()); P/=P.sum(); return -ratio(P)
    rng=np.random.default_rng(seed); bestv=(0,None)
    for k in range(tries):
        x0=rng.normal(0,0.5 if k else 0.0,len(pts))
        r=minimize(obj,x0,method='Nelder-Mead',options={'maxiter':20000,'maxfev':20000,'xatol':1e-10,'fatol':1e-13})
        r=minimize(obj,r.x,method='Powell',options={'xtol':1e-10,'ftol':1e-13})
        if -r.fun>bestv[0]:
            P=np.exp(r.x-r.x.max()); P/=P.sum(); bestv=(-r.fun,P)
    return bestv
print('(1) entropy ratios  sup_P H(target)/max H(small projections)')
named=[('lam2 triangle',2,[(0,0),(0,1),(2,0)]),
       ('lam2 full {0,1,2}^2',2,[(i,j) for i in range(3) for j in range(3)]),
       ('lam3 7pt',3,[(i,j) for i in (0,3,6) for j in (0,1,2) if i+3*j in (3,6,9)]),
       ('lam3 {0,3,6}x{0,1,2}',3,[(i,j) for i in (0,3,6) for j in (0,1,2)]),
       ('lam3 {0,3}x{0,1}',3,[(i,j) for i in (0,3) for j in (0,1)]),
       ('lam3 {0,1,3,4}x{0,1}',3,[(i,j) for i in (0,1,3,4) for j in (0,1)]),
       ('lam3 {0,3,6,9}x{0,1,2,3}',3,[(i,j) for i in (0,3,6,9) for j in (0,1,2,3)]),
       ('lam3 {0,1,2,3,4,5,6}x{0,1,2}',3,[(i,j) for i in range(7) for j in range(3)]),
       ('lam4 {0,4,8}x{0,1,2}',4,[(i,j) for i in (0,4,8) for j in (0,1,2)]),
       ('lam5 {0,5,10}x{0,1,2}',5,[(i,j) for i in (0,5,10) for j in (0,1,2)]),
       ('lam2 {0,2,4}x{0,1,2}',2,[(i,j) for i in (0,2,4) for j in (0,1,2)])]
for name,lam,pts in named:
    v,P=best(pts,lam)
    print(' %-26s points %2d uniform-count alpha %.4f  entropy alpha %.5f  exponent %.5f'%(name,len(pts),0,v,2-1/v),flush=True)
    if 'lam3' in name and len(pts)<=9: print('    weights',dict(zip(pts,np.round(P,4))))

import math
def Hx(q): return -sum(x*math.log(x) for x in q if x>0)
w={(0,1):94,(0,2):94,(3,0):107,(3,1):355,(3,2):107,(6,0):1215/10,(6,1):1215/10}
tot=sum(w.values()); w={k:v/tot for k,v in w.items()}
def pr(fn):
    d={}
    for (i,j),v in w.items(): d[fn(i,j)]=d.get(fn(i,j),0)+v
    return list(d.values())
num=Hx(pr(lambda i,j:i+2*j)); dens=[Hx(pr(lambda i,j:i)),Hx(pr(lambda i,j:j)),Hx(pr(lambda i,j:i+3*j))]
print('direct check, lam3 7pt, weights (94,94,107,355,107,121.5,121.5)/1000: H(target)=%.6f, H(i)=%.6f H(j)=%.6f H(i+3j)=%.6f, ratio %.5f'%(num,*dens,num/max(dens)))
