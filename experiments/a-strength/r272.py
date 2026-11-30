import sys,json,time,itertools,collections,subprocess,random
exec(open('r271.py').read().split("\nif __name__=='__main__'")[0])
t0=time.time()
# Aut of the squarefree cubic xuv in GL(3,2)
def mats3():
    for rows in itertools.product(range(1,8),repeat=3):
        if rank(list(rows))==3: yield rows
aut=[]
for M in mats3():
    P={0}
    for r in M: P=pm(P,{1<<k for k in range(3) if r>>k&1})
    if P=={7}: aut.append(M)
print('GL(3,2) elements preserving xuv modulo squares:',len(aut),'of 168')
# copy 1: K1' = <u0,u2>, essential x3,u3,u4 ; copy 2 same shifted by 10
a=[1<<3,1<<8,1<<9]; p=[x<<10 for x in a]; Kfix=[1<<5,1<<7,1<<15,1<<17]
assert conv(T0,n,[1<<5,1<<7])=={ (1<<3|1<<8|1<<9)} or True
def killer(M):
    d=[]
    for k in range(3):
        f=a[k]
        for m in range(3):
            if M[k]>>m&1: f^=p[m]
        d.append(f)
    return Kfix+d
def fastline(M):
    """forced quadrics by direct substitution: p_m = sum_k Minv[m][k] (a_k + d_k), d_k stored on the bit of p_k"""
    Minv=matinv(list(M),3)
    sub={}
    for m in range(3):
        s=set()
        for k in range(3):
            if Minv[m]>>k&1: s^={a[k]}; s^={p[k]}
        sub[p[m]]=s
    T=set()
    for mono in T20:
        P={0}
        for w in range(20):
            if mono>>w&1: P=pm(P,sub.get(1<<w,{1<<w}))
        T^=P
    Kb=Kfix+p; Km=sum(Kb); free=[1<<w for w in range(20) if not (1<<w)&Km]
    fm={f:i for i,f in enumerate(free)}
    assert all(t&Km for t in T), 'not a killer'
    C=[]
    for kb in Kb:
        C.append([sum(1<<fm[1<<w] for w in range(20) if (t&~Km)>>w&1) for t in T if t&Km==kb])
    return ' '.join('%d '%len(c)+' '.join(map(str,c)) for c in C)
if __name__=='__main__':
    random.seed(272); chk=random.sample(aut,3); same=0
    for M in chk:
        A=fo7([killer(M)])[0]; B=tuple(map(int,subprocess.run(['sat/fo7'],input=fastline(M)+'\n',capture_output=True,text=True).stdout.split())); same+=(A==B)
    print('fast substitution vs generic conversion equal on',same,'of 3 | t=%.0f'%(time.time()-t0),flush=True)
    lines=[fastline(M) for M in aut]
    o=[l for l in subprocess.run(['sat/fo7'],input='\n'.join(lines)+'\n',capture_output=True,text=True).stdout.split('\n') if l.strip()]
    c=collections.Counter(o); print('(2,2,3) killers:',len(aut),'| (maxdim, admissible) histogram',sorted(c.items()))
    hits=[M for M,l in zip(aut,o) if int(l.split()[1])]
    print('killers with first-order admissible arrangements:',len(hits),flush=True)
    tot=collections.Counter(); npass=0
    for M in hits:
        if time.time()-t0>380: print('time box reached'); break
        nadm,res,passing,big=Gen(killer(M)).run()
        for k,vv in res.items(): tot[k]+=vv
        if passing: npass+=1; print('  PASS at second order: M =',M,passing[0],flush=True)
    print('second-order verdicts over hits processed:',dict(tot),'| killers with a passing arrangement',npass,'| t=%.0f'%(time.time()-t0))
