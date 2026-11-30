# r369.py (round 358): family P3 = y0 z_u + y_v z_s, P3' = y0 z_s on top of the five-row gadget (lambda, p, gamma=1 for lambda=3).
import sys
sys_argv=sys.argv[:]; sys.argv=['x']
from r364 import run
p=int(sys_argv[1]); lam=int(sys_argv[2]); gam=int(sys_argv[3])
inv=pow(lam,-1,p); c=lam-1; beta=(-(lam+1)*inv)%p
base=[('y0w0','y0z%d'%gam),('y%dw0 + z%dw%d'%(beta,c,c),'z%dw0'%c)]
sols=[]
for u in range(p):
    for s in range(p):
        if s==u: continue
        for v in range(1,p):
            rows,ok=run(p,lam,base+[('y0z%d + y%dz%d'%(u,v,s),'y0z%d'%s)],verbose=False)
            if len(rows)>=8: sols.append((u,s,v,rows,ok))
print('p',p,'lambda',lam,'solutions with >= 8 rows:',len(sols))
for x in sols: print('  u,s,v =',x[:3],'rows',x[3],'verified',x[4],'| new rows vs (u, s, s-v):',(x[0],x[1],(x[1]-x[2])%p))
