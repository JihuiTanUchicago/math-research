import itertools,subprocess,collections,sys,time
exec(open('r217.py').read().split("C5=[(i")[0])
def pm(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if not a&b: R^={a|b}
    return R
def det(off):   # variables off+0..2 (v), off+3..5 (x), off+6..8 (u)
    return {(1<<(off+s[0]))|(1<<(off+3+s[1]))|(1<<(off+6+s[2])) for s in itertools.permutations(range(3))}
if sys.argv[1]=='verify':
    n=9; T=sorted(det(0)); slots=[0,-1,1,2]+[-2,-2]
    open('sat/c_r228.q','w').write('%d '%n+' '.join(map(str,slots))+' %d '%len(T)+' '.join(map(str,T))+'\n')
    o=subprocess.run(['sat/cdcl4','-q','sat/c_r228.q','20'],capture_output=True,text=True).stdout
    bits=' '.join(l[1:] for l in o.split('\n') if l.startswith('v')).split()[0]
    pairs=[(1<<i)|(1<<j) for i in range(n) for j in range(i+1,n)]; nq=len(pairs)
    Qd=[{pairs[k] for k in range(nq) if bits[nq*i+k]=='1'} for i in range(6)]
    L=set(); S=set()
    for i in range(6):
        if slots[i]>=0: L^=pm({1<<slots[i]},Qd[i])
    for i in range(3): S^=pm(Qd[2*i],Qd[2*i+1])
    nm=['v1','v2','v3','x1','x2','x3','u1','u2','u3']
    sh=lambda P:' + '.join(''.join(nm[i] for i in range(n) if m>>i&1) for m in sorted(P)) or '0'
    print('det_3 in 2 pairs: (L) ok:',L==det(0),' (S) ok:',not S)
    print(' pair 1: (a v1 + %s)(%s)'%(sh(Qd[1]),sh(Qd[0]))); print(' pair 2: (a v2 + %s)(a v3 + %s)'%(sh(Qd[3]),sh(Qd[2])))
    # identity and 5-pair double duty on 18 variables: v 0-2, x 3-5, u 6-8, v' 9-11, y 12-14, w 15-17
    X=[3,4,5];U=[6,7,8];Y=[12,13,14];W=[15,16,17]
    M={(1<<X[i])|(1<<W[i]) for i in range(3)}; Mp={(1<<U[j])|(1<<Y[j]) for j in range(3)}
    N={(1<<X[i])|(1<<Y[i]) for i in range(3)}; Np={(1<<U[j])|(1<<W[j]) for j in range(3)}
    lhs=pm(M,Mp)^pm(N,Np); rhs=set()
    Q={};P={}
    for i,j in ((0,1),(0,2),(1,2)):
        k=3-i-j; Q[k]={(1<<X[i])|(1<<U[j]),(1<<X[j])|(1<<U[i])}; P[k]={(1<<Y[i])|(1<<W[j]),(1<<Y[j])|(1<<W[i])}; rhs^=pm(Q[k],P[k])
    print('E-identity M M\' + N N\' = sum Q_k P_k:',lhs==rhs)
    Lsum=set(); Ssum=pm(M,Mp)^pm(N,Np)
    for k in range(3): Lsum^=pm({1<<k},Q[k])^pm({1<<(9+k)},P[k]); Ssum^=pm(P[k],Q[k])
    print('5-pair double duty for det_3 + det_3\': (L) ok:',Lsum==det(0)|det(9),' (S) ok:',not Ssum)
else:
    w=int(sys.argv[1]); n=18; T=sorted(det(0)|det(9)); t0=time.time()
    A1=[0,1,2]; B1=[0,3,6]; A2=[9,10,11]; B2=[9,12,15]
    jobs=[]
    for name,f in (('AA',A1+A2),('AB',A1+B2),('BB',B1+B2)):
        for a in arrangements(f,3):
            if -1 in a: continue
            jobs.append((name,a))
    out=collections.defaultdict(collections.Counter); sat=[]
    for i,(name,a) in enumerate(jobs):
        if i%2!=w: continue
        if time.time()-t0>470: out[name]['not run']+=1; continue
        r=batchN([(n,a,T)],'r228_%d'%w,20,6); out[name][r[0] if r else 'none']+=1
        if r and r[0]=='s SATISFIABLE': sat.append((name,a))
    print('worker',w,{k:dict(v) for k,v in out.items()},'SAT:',sat,'%.0fs'%(time.time()-t0))
