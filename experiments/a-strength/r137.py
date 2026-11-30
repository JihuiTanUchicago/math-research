import random, itertools, time, sys, collections, json, subprocess, signal
src=open('r113b.py').read().split("\nif __name__=='__main__':")[0].replace("f.write('8 '+","f.write('%d '%NVc+")
exec(src); NVc=9
def rk_(rows):
    piv={};r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
def stab_(C):
    T=[]
    for i in range(9):
        for j in range(9):
            v=0
            for t in C:
                if t>>i&1:
                    u=t^(1<<i)
                    if not u>>j&1: v^=1<<(u|(1<<j))
            T.append(v)
    return 81-rk_(T)
class TO(Exception): pass
def h(*a): raise TO()
signal.signal(signal.SIGALRM,h)
rng=random.Random(137); t0=time.time(); res=collections.Counter(); zero=[]
quads=[(1<<i)|(1<<j) for i,j in itertools.combinations(range(9),2)]
while time.time()-t0<float(sys.argv[1]):
    C=set()
    for i in range(3):
        for q in quads:
            if not q>>i&1 and rng.random()<0.5: C^={q|(1<<i)}
    if not C or killers(C,2): continue
    s=stab_(C); signal.alarm(45)
    try: lam,r,ks=decide(C,'r137',maxk4=150); signal.alarm(0); v=r.split(' {')[0][:24]; n3=len(ks[3])
    except TO: v='timeout'; n3=-1
    res[(v,s)]+=1; print(v,'| stab',s,'| 3-dim killers',n3,'%.0fs'%(time.time()-t0),flush=True)
    if v.startswith('s<=2') and s==0: zero.append(sorted(C))
print(dict(res)); json.dump(zero,open('r137_zero.json','w'))
