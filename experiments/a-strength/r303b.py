import sys
ARGV303B=list(sys.argv)
exec(open('r300.py').read().split("\nif __name__=='__main__'")[0])
import json,random,itertools,time,collections
def darb4(cb,B):
    want={(a,b):0 for a in range(4) for b in range(a+1,4)}
    for a,b in B: want[(min(a,b),max(a,b))]^=1
    for M in itertools.product(range(1,16),repeat=4):
        if rk(list(M))<4: continue
        ok=True
        for (a,b),w in want.items():
            c=0
            for p,q in ((0,1),(2,3)):
                c^=((M[p]>>a&1)&(M[q]>>b&1))^((M[p]>>b&1)&(M[q]>>a&1))
            if c!=w: ok=False; break
        if ok:
            out=[]
            for m in M:
                x=0
                for a in range(4):
                    if m>>a&1: x^=cb[a]
                out.append(x)
            return out
def instance(i,j,u1,u2,cb,B):
    D=darb4(cb,B)+[u1,u2]; return (20,[0,1,2,3,4,-1,5,-1,-1,-1],sorted(build(dualforms(i,j,D))))
if __name__=='__main__':
    t0=time.time(); rnd=random.Random(303); S=[]
    for sh in (0,1):
        d=json.load(open('r303_surv_%d.json'%sh))
        for k,v in d.items(): S+= [x for x in v['surv'] if x[6]=='FACTOR']
    smp=rnd.sample(S,int(ARGV303B[1])); tl=int(ARGV303B[2])
    res=batchN([instance(*x[:6]) for x in smp],'r303b',tl,10)
    print('FACTOR survivors available',len(S),'| sampled',[(x[0],x[1],x[2],x[3]) for x in smp],'| verdicts',res,'t=%.0f'%(time.time()-t0))
