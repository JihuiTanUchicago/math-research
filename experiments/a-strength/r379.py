# r379.py (round 363): two-product gadget with JOINT trace cancellation (found by r378.py at p = 7):
# P1 = z_a w_b, P1' = y_c w_d + z_a w_e, P2 = z_f w_b, P2' = y_g w_b + y_h w_i, with j = f - a, i = b + lam j, d = b - lam j, h = c + j
# (then Tr(P1 P1' + P2 P2') = 0).  Normalization a = b = 0, f = 1.  Enumerate (c, e, g); list those covering 6 rows.
import sys
sys_argv=sys.argv[:]; sys.argv=['x']
from r364 import run
p=int(sys_argv[1]); lam=int(sys_argv[2])
a=b=0; f=1; j=1; i=(b+lam*j)%p; d=(b-lam*j)%p
sols=[]; hist={}
for c in range(p):
    h=(c+j)%p
    for e in range(p):
        if e==b: continue
        for g in range(p):
            pairs=[('z%dw%d'%(a,b),'y%dw%d + z%dw%d'%(c,d,a,e)),('z%dw%d'%(f,b),'y%dw%d + y%dw%d'%(g,b,h,i))]
            rows,ok=run(p,lam,pairs,verbose=False); hist[len(rows)]=hist.get(len(rows),0)+1
            if len(rows)>=6: sols.append((c,e,g,rows,ok))
print('p',p,'lambda',lam,'histogram',dict(sorted(hist.items())),'six-row solutions',len(sols))
for s in sols[:30]: print('  c,e,g =',s[:3],'rows',s[3],'verified',s[4])
