import sys,time,collections
exec(open('r266.py').read().split("\nif __name__=='__main__'")[0])
t0=time.time()
for ri in range(4):
    k3=reps[ri]; adm,total=admissible(k3,K2,maxpi=10**6); P=Pair(k3,K2); res=collections.Counter()
    for (u,cb,M) in adm: res[P.test(u,liftB(cb,M))]+=1
    print('rep',ri,'ALL admissible (u, pi):',len(adm),dict(res),'| t=%.0f'%(time.time()-t0),flush=True)
