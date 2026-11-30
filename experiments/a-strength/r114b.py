import random, itertools, time, sys, collections, json
src=open('r113b.py').read().split("\nif __name__=='__main__':")[0].replace("f.write('8 '+","f.write('%d '%NVc+")
exec(src); NVc=9
tri=[sum(1<<i for i in c) for c in itertools.combinations(range(9),3)]
def dT(C):
    E={0}
    for m in C: E=E^{x|m for x in E if not x&m}
    return max(bin(x).count('1') for x in E)//3
def T(*ts): return {sum(1<<(int(ch)-1) for ch in t) for t in ts}
t0=time.time(); res=collections.Counter(); hits=[]
P5={ (1<<0)|(1<<1)|(1<<5), (1<<1)|(1<<2)|(1<<6), (1<<2)|(1<<3)|(1<<7), (1<<3)|(1<<4)|(1<<8) }
rng=random.Random(9)
while time.time()-t0<float(sys.argv[1]):
    C={m for m in tri if rng.random()<rng.choice([0.08,0.15,0.25,0.4])}
    if not C: continue
    d=dT(C); lam,r,ks=decide(C,'n9',maxk4=300); v=r.split(' (')[0]; res[(lam,d,v)]+=1
    print(lam,d,r[:60],len(ks[3]),len(ks[4]),'%.0f'%(time.time()-t0),flush=True)
    if v.startswith('s>=3') and d<=2: hits.append(sorted(C)); print('  *** s >= 3 with d =',d,'lambda',lam,r,sorted(C),flush=True)
for k in sorted(res): print(k,res[k],flush=True)
json.dump(hits,open('r114_hits.json','w'))
