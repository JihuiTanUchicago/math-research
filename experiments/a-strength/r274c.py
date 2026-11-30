import sys,json,time,os,itertools,collections,random,subprocess
exec(open('r274.py').read().split("\nif __name__=='__main__'")[0])
exec(open('r217.py').read().split("def matchings")[0].split("import sys,itertools,subprocess,collections,time")[1])
S=side4(); nm=lambda x:'+'.join(('x%d'%i if i<5 else 'u%d'%(i-5)) for i in range(10) if x>>i&1)
ps=[]
for s in (0,1): ps+=json.load(open('r274_progress_%d.json'%s))['passing']
print('passing entries',len(ps)); ks=sorted(set(i for p in ps for i in p[:2]))
for i in ks: print('  killer',i,[nm(z) for z in S[i]['k']],'class',S[i]['cls'])
def darb8(B):
    def b(x,y):
        r=0
        for i in range(8):
            if x>>i&1: r^=B[i]
        return bin(r&y).count('1')&1
    vs=[]
    for _ in range(4):
        ok=[x for x in range(1,256) if all(not b(x,w) for w in vs)]
        e1=next(x for x in ok if any(b(x,y) for y in ok)); e2=next(y for y in ok if b(e1,y)); vs+=[e1,e2]
    return vs
T20=set(T0)|{t<<10 for t in T0}
def inst(i,j,code):
    g=list(S[i]['k'])+[z<<10 for z in S[j]['k']]; B=code2B(code); V=darb8(B); F=[]
    for r in V:
        f=0
        for k in range(8):
            if r>>k&1: f^=g[k]
        F.append(f)
    NB=complete(F,20); inv=invert(NB,20); img=[{1<<q for q in range(20) if inv[w]>>q&1} for w in range(20)]; T=set()
    for mono in T20:
        P={0}
        for w in range(20):
            if mono>>w&1: P=pm(P,img[w])
        T^=P
    return (20,list(range(8)),sorted(T)),F
random.seed(1); sample=random.sample(ps,min(6,len(ps))); insts=[]; Fs=[]
for i,j,code in sample:
    a,F=inst(i,j,code); insts.append(a); Fs.append(F)
    print('pair',i,j,'B pairs',[(k,l) for (k,l) in IDX8 if code2B(code)[k]>>l&1],'forms',[hex(f) for f in F])
res=batchN(insts,'r274c',30,8); print('exact SAT verdicts (30 s):',res)
