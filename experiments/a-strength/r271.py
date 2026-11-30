import sys,json,time,os,itertools,collections,random,subprocess
MYARGV=list(sys.argv)
exec(open('r269.py').read().split("\nif __name__=='__main__'")[0])
def quadlines(g):
    NB=complete(g,20); inv=invert(NB,20); img=[{1<<j for j in range(20) if inv[w]>>j&1} for w in range(20)]; T=set()
    for mono in T20:
        P={0}
        for w in range(20):
            if mono>>w&1: P=pm(P,img[w])
        T^=P
    C=[[t>>7 for t in T if t&127==1<<k] for k in range(7)]
    return ' '.join('%d '%len(c)+' '.join(map(str,c)) for c in C)
def fo7(gs):
    inp='\n'.join(quadlines(g) for g in gs)+'\n'
    o=subprocess.run(['sat/fo7'],input=inp,capture_output=True,text=True).stdout.split('\n')
    return [tuple(map(int,l.split())) for l in o if l.strip()]
if __name__=='__main__':
    t0=time.time(); random.seed(271); K3=rd('r242_C5_k3.txt')
    # validation against Gen.first on 12 killers incl. the split case
    gs=[list(reps[0])+[x<<10 for x in K2]]
    for _ in range(11):
        k1=random.choice(K3); k2=random.choice(K3); S1=set(span(list(k1))); S2=set(span(list(k2)))
        x=random.choice([z for z in range(1,1024) if z not in S1]); yv=random.choice([z for z in range(1,1024) if z not in S2])
        gs.append(list(k1)+[z<<10 for z in k2]+[x|(yv<<10)])
    fast=fo7(gs); agree=0
    for g,f in zip(gs,fast):
        G=Gen(g); dims=[G.first(u,cap=0)[1] for u in range(1,128)]
        ref=(max(dims),sum(1 for d in dims if d>=3)); agree+=(ref==f)
    print('validation fo7 vs Gen.first (maxdim, #u with dim>=3): agree',agree,'of',len(gs),'| split case:',fast[0],flush=True)
    t1=time.time(); gs2=[]
    for _ in range(100):
        k1=random.choice(K3); k2=random.choice(K3); S1=set(span(list(k1))); S2=set(span(list(k2)))
        x=random.choice([z for z in range(1,1024) if z not in S1]); yv=random.choice([z for z in range(1,1024) if z not in S2])
        gs2.append(list(k1)+[z<<10 for z in k2]+[x|(yv<<10)])
    r=fo7(gs2); print('speed: %.4f s per killer (100 killers) | (maxdim, nflag) histogram'%((time.time()-t1)/100),sorted(collections.Counter(r).items()))
