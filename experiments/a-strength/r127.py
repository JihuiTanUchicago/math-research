import json,subprocess,itertools,random,time,sys
t0=time.time()
tri=[sum(1<<i for i in c) for c in itertools.combinations(range(9),3)]
def prof(C):
    E={0}
    for m in C: E=E^{x|m for x in E if not x&m}
    return [sum(1 for x in E if bin(x).count('1')==3*k) for k in (2,3)]
def rk(rows):
    piv={};r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
def mulrank(C,k):
    rows=[]
    for c in itertools.combinations(range(9),k):
        m=sum(1<<i for i in c); v=0
        for t in C:
            if not t&m: v^=1<<(t|m)
        rows.append(v)
    return rk(rows)
def nk(C,k):
    p=subprocess.run(['sat/kind','9',str(k)]+[str(m) for m in sorted(C)],capture_output=True,text=True)
    return int(p.stderr.split()[-1])
def derivs(C):
    D=[]
    for i in range(9):
        v=0
        for t in C:
            if t>>i&1: v^=1<<(t^(1<<i))
        D.append(v)
    return rk(D)
def row(name,C):
    p=prof(C); print('%-10s |C|=%2d C2terms=%4d C3=%d  k4=%5d k5=%6d  dspan=%d  rank C*E_k (k=1..5): %s  %.0fs'%(name,len(C),p[0],p[1],nk(C,4),nk(C,5),derivs(C),[mulrank(C,k) for k in (1,2,3,4,5)],time.time()-t0),flush=True)
row('THM C',set(json.load(open('r117_C.json'))))
row('control',set(json.load(open('r125_control.json'))['C2']))
rng=random.Random(127); n=0
while n<10 and time.time()-t0<200:
    C={m for m in tri if rng.random()<rng.choice([0.3,0.5,0.5])}
    if prof(C)[1]: continue
    if subprocess.run(['sat/kind','9','3']+[str(m) for m in sorted(C)],capture_output=True,text=True).stdout.strip(): continue
    n+=1; row('rand%d'%n,C)
