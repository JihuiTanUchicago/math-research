import sys,json,time,os,itertools,collections,random,subprocess
MYARGV=list(sys.argv)
exec(open('r251.py').read().split("k3=collections.Counter()")[0])
exec(open('r246.py').read().split("\nif __name__=='__main__'")[0].split("def second(")[0].split("exec(open('r245.py')")[0]) if False else None
exec("def conv"+open('r246.py').read().split("def conv")[1].split("def solve_aff")[0])
IDX8=[(k,l) for k in range(8) for l in range(k+1,8)]
FV8=[1<<i for i in range(8,20)]
def code2B(code):
    B=[0]*8
    for i,(k,l) in enumerate(IDX8):
        if code>>i&1: B[k]|=1<<l; B[l]|=1<<k
    return B
def elim2(cols,target):
    basis={}
    for vv in cols:
        while vv:
            h=vv.bit_length()-1; b=basis.get(h)
            if b is None: basis[h]=vv; break
            vv^=b
    vv=target
    while vv:
        h=vv.bit_length()-1; b=basis.get(h)
        if b is None: return False
        vv^=b
    return True
class P8:
    """C: 8 quadrics (sets of masks on free bits 8..19); T2: monomials with exactly two K bits (0..7)"""
    def __init__(s,C,T2): s.C=C; s.T2=T2
    def line(s): return ' '.join('%d '%len(c)+' '.join(str(t>>8) for t in c) for c in s.C)
    def test(s,B):
        D=[]
        for k in range(8):
            d=set()
            for a in range(8):
                if B[a]>>k&1: d^=s.C[a]
            D.append(d)
        m3={}
        def enc(j,S): return sum(1<<m3.setdefault((j,t),len(m3)) for t in S)
        mD=[[pm(D[k],{m}) for m in FV8] for k in range(8)]
        cols=[]
        for k in range(8):
            for mi in range(12):
                cols.append(enc(k,mD[k][mi]))
                for l in range(k+1,8): cols.append(enc(l,mD[k][mi])^enc(k,mD[l][mi]))
        tau=0
        for t in s.T2:
            ks=[k for k in range(8) if t>>k&1]; m=t&~255
            tau^=enc(ks[1],pm(D[ks[0]],{m}))
        return 'pass' if elim2(cols,tau) else 'FAIL'
def fo8(lines,maxlist=0):
    o=subprocess.run(['sat/fo8'],input='\n'.join(lines)+'\n',capture_output=True,text=True,env=dict(os.environ,FO8LIST=str(maxlist))).stdout.split('\n')
    return [list(map(int,l.split())) for l in o if l.strip()]
def side4():
    if os.path.exists('r273_side4.json'): return json.load(open('r273_side4.json'))
    out=[]
    for k in rd('r242_C5_k4.txt'):
        T=conv(T0,n,list(k)); Cs=[[t>>4 for t in T if t&15==1<<j] for j in range(4)]
        T2=[[t&15,t>>4] for t in T if bin(t&15).count('1')==2]
        N,d=reduced([set(c) for c in Cs]); out.append({'k':list(k),'C':Cs,'T2':T2,'cls':[d,len(N)-maxrank(N)]})
    json.dump(out,open('r273_side4.json','w')); return out
def pair(a,b):
    C=[{m<<8 for m in c} for c in a['C']]+[{m<<14 for m in c} for c in b['C']]
    T2=[km|(m<<8) for km,m in a['T2']]+[(km<<4)|(m<<14) for km,m in b['T2']]
    return P8(C,T2)
if __name__=='__main__':
    t0=time.time()
    # control
    y=lambda i:1<<i
    Q=[{y(8)|y(9),y(2)|y(8)},{y(8)|y(10)},{y(11)|y(12)},{y(11)|y(13),y(0)|y(11)},{y(14)|y(15)},{y(14)|y(16)},{y(17)|y(18)},{y(17)|y(19),y(5)|y(17)}]
    assert not (pm(Q[0],Q[1])^pm(Q[2],Q[3])^pm(Q[4],Q[5])^pm(Q[6],Q[7]))
    Tc=set()
    for j in range(8): Tc^=pm({1<<j},Q[j])
    Pc=P8([{t&~255 for t in Tc if t&255==1<<k} for k in range(8)],[t for t in Tc if bin(t&255).count('1')==2])
    r=fo8([Pc.line()],1000)[0]; Btrue=[2,1,8,4,32,16,128,64]
    codes=r[2:]; print('control: kernel dim',r[0],'rank-8 elements',r[1],'| true B listed:',any(code2B(c)==Btrue for c in codes),'| second order on true B:',Pc.test(Btrue),'| on another rank-8 B:',[Pc.test(code2B(c)) for c in codes if code2B(c)!=Btrue][:3],flush=True)
    S=side4(); print('side cache: %d killers, classes'%len(S),sorted(collections.Counter(tuple(x['cls']) for x in S).items()),'| t=%.0f'%(time.time()-t0),flush=True)
    # probe: residue pairs
    random.seed(273); res=[]
    dep=[x for x in S if x['cls'][0]>0]
    while len(res)<40:
        a=random.choice(dep); b=random.choice(S)
        if a['cls'][1]+b['cls'][1]<=a['cls'][0]+b['cls'][0]: res.append((a,b))
    t1=time.time(); out=fo8([pair(a,b).line() for a,b in res],300); t2=time.time()
    print('probe 40 residue pairs: fo8 %.4f s per pair'%((t2-t1)/40))
    for (a,b),r in zip(res,out):
        P=pair(a,b); t3=time.time(); v=collections.Counter(P.test(code2B(c)) for c in r[2:][:40])
        print('  classes',a['cls'],b['cls'],'| kernel dim',r[0],'| rank-8 elements',r[1],'| second order on first 40:',dict(v),'| %.3f s per B'%((time.time()-t3)/max(1,min(40,len(r)-2))),flush=True)
        if time.time()-t0>330: break
