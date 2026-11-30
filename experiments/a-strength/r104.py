import json, itertools, time, sys
n=7
GL=1
for i in range(7): GL*=(2**7-2**i)
def setup(w):
    co=[[0]*n for _ in range(n)]
    for m in w:
        i,a,b=[k for k in range(n) if (m>>k)&1]
        for (p,q,r_) in ((i,a,b),(a,i,b),(b,i,a)):
            co[p][q]^=1<<r_; co[p][r_]^=1<<q
    C=[[0]*n for _ in range(128)]
    for v in range(128):
        for i in range(n):
            if (v>>i)&1:
                for a in range(n): C[v][a]^=co[i][a]
    return C
def stab_order(w,tl):
    C=setup(w); t0=time.time()
    def Wm(a,b):
        x=0
        for i in range(n):
            if (b>>i)&1: x^=C[a][i]
        return x
    par=[bin(x).count('1')&1 for x in range(128)]
    target={}
    for i,j,k in itertools.combinations(range(n),3): target[(i,j,k)]=1 if ((1<<i)|(1<<j)|(1<<k)) in w else 0
    # rank signature of each vector to prune images of basis vectors
    def rk(v):
        piv={}; r=0
        for x in C[v]:
            while x:
                h=x.bit_length()-1
                if h in piv: x^=piv[h]
                else: piv[h]=x; r+=1; break
        return r
    R=[rk(v) for v in range(128)]
    cnt=[0]; imgs=[]; spans=[{0}]
    class TO(Exception): pass
    def rec(k):
        if k==n: cnt[0]+=1; return
        if time.time()-t0>tl: raise TO()
        need=R[1<<k]; sp=spans[-1]
        pairs_=[(Wm(imgs[i],imgs[j]),target[(i,j,k)]) for i in range(k) for j in range(i+1,k)]
        for v in range(1,128):
            if R[v]!=need or v in sp: continue
            ok=True
            for Wx,t in pairs_:
                if par[Wx&v]!=t: ok=False; break
            if not ok: continue
            imgs.append(v); spans.append(sp|{s^v for s in sp}); rec(k+1); imgs.pop(); spans.pop()
    try: rec(0)
    except TO: return None
    return cnt[0]
if __name__=='__main__':
    bins=json.load(open('r103_bins.json')); tot=1; res={}   # zero form counts 1
    for b in bins:
        s=tuple(b['sig'])
        if not b['reps'][0]: continue
        w=set(min(b['reps'],key=len)); t0=time.time()
        so=stab_order(w,float(sys.argv[1]))
        if so is None: print(s,'stabiliser count timed out'); res[str(s)]=None; continue
        assert GL%so==0; orb=GL//so; tot+=orb; res[str(s)]=(so,orb)
        print(s,'stabiliser',so,'orbit',orb,'share %.4f'%(orb/2**35),' sample share %.4f'%(b['freq']/4000),'%.1fs'%(time.time()-t0),flush=True)
    print('sum of orbit sizes (with zero):',tot,' 2^35 =',2**35,' difference',2**35-tot)
    json.dump(res,open('r104_orbits.json','w'))
