import sys,time
from r342 import decide,Tc
res={}
for c in (1,3,7):
    t0=time.time(); cnt={True:0,False:0,None:0}; bad=[]
    for l in range(1,512):
        r,_=decide(Tc(c),l,TL=20); cnt[r]+=1
        if r is not True: bad.append((l,r))
    print('c',c,cnt,'not SAT:',bad[:20],'%.0fs'%(time.time()-t0),flush=True)
