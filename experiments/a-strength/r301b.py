exec(open('r301.py').read().split("\nif __name__=='__main__'")[0])
rnd=random.Random(301); t0=time.time()
allU=[]; subs=set()
for u1 in range(1,64):
    for u2 in range(u1+1,64):
        key=frozenset((u1,u2,u1^u2))
        if key not in subs: subs.add(key); allU.append((u1,u2))
for (i,j) in [(0,0),(0,3),(3,3),(1,2),(4,4)]:
    stats=collections.Counter()
    for u1,u2 in rnd.sample(allU,40): caseU(i,j,u1,u2,stats)
    n=28*40; dl=sum(v for k,v in stats.items() if isinstance(k,tuple) and k[1]<2)
    print('pair',i,j,'| cases',n,'| P in ideal(U):',stats['P in ideal(U)'],'| dead (Ann dim < 2):',dl,'| tested no factor:',stats['nofactor'],'| FACTOR:',stats['FACTOR'],'| too big (>12):',stats['big'],'| median Ann dim',sorted(k[1] for k,v in stats.items() if isinstance(k,tuple) for _ in range(v))[n//2] ,'t=%.0f'%(time.time()-t0),flush=True)
