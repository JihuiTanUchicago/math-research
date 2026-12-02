import sys,time
exec(open('r594_chow.py').read().split('W={(1,0,0)')[0])
for n in [2,3]:
    T={}
    for i in range(n): T[(0,i,i)]=1
    for i in range(n-1): T[(1,i,i+1)]=1
    d=[2,n,n]; t=time.time(); R=rank(d,T,True,n+2); C=rank(d,T,False,n+2)
    print(f"Jordan pencil n={n}: R_F2={R} Chow_F2={C} [{time.time()-t:.0f}s]",flush=True)
