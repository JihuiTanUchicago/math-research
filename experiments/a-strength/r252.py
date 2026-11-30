import sys,collections
exec(open('r251.py').read().split("k3=collections.Counter()")[0])
cls=collections.Counter()
for k in rd('r242_C5_k4.txt'):
    N,d=reduced(forced(T0,n,list(k))); cls[(d,len(N)-maxrank(N))]+=1
print('dim-4 killers (d, least corank of pi_N): count'); 
for key,v in sorted(cls.items()): print('  ',key,v)
tot=collections.Counter()
for (d1,c1),n1 in cls.items():
    for (d2,c2),n2 in cls.items():
        kind='both independent' if d1==0 and d2==0 else ('one dependent' if d1==0 or d2==0 else 'both dependent')
        tot[(kind,'pass' if c1+c2<=d1+d2 else 'excluded')]+=n1*n2
for key,v in sorted(tot.items()): print(key,v)
print('total ordered pairs',7291**2)
