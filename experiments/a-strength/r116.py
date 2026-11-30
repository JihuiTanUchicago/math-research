import random, itertools, time, sys, collections, json, subprocess, signal
src=open('r113b.py').read().split("\nif __name__=='__main__':")[0].replace("f.write('8 '+","f.write('%d '%NVc+")
exec(src); NVc=9
tri=[sum(1<<i for i in c) for c in itertools.combinations(range(9),3)]
def dT(C):
    E={0}
    for m in C: E=E^{x|m for x in E if not x&m}
    return max(bin(x).count('1') for x in E)//3
def nk3(C):
    p=subprocess.run(['sat/kgen','9','3','0','x']+[str(m) for m in C],capture_output=True,text=True)
    return len([l for l in p.stdout.split('\n') if l.strip()])
class TO(Exception): pass
def h(*a): raise TO()
signal.signal(signal.SIGALRM,h)
rng=random.Random(116); t0=time.time(); cnt=collections.Counter(); ver=collections.Counter(); hits=[]; ncand=0
while time.time()-t0<float(sys.argv[1]):
    C={m for m in tri if rng.random()<rng.choice([0.3,0.5,0.5])}
    ncand+=1; d=dT(C)
    if d>=3: cnt['d3']+=1; continue
    k=nk3(C)
    if k: cnt['d<=2,lam<=3']+=1; continue
    cnt['d<=2,lam>=4']+=1
    if time.time()-t0>float(sys.argv[2]): continue
    signal.alarm(45)
    try:
        lam,r,ks=decide(C,'n9',maxk4=300); signal.alarm(0)
    except TO: lam,r='?','timeout'
    v=r.split(' {')[0][:40]; ver[(lam,v)]+=1
    print(lam,d,r[:70],'%.0f'%(time.time()-t0),flush=True)
    if r.startswith('s>=3'): hits.append(sorted(C)); print(' ***',sorted(C),flush=True)
print(ncand,dict(cnt)); print(dict(ver)); json.dump(hits,open('r116_hits.json','w'))
