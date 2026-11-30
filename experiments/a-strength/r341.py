# r341.py: PURE-DATA PIPELINE for Q_3 (deletion of group x).
# Input: t pairs (F_i, G_i) of quadrics on W = <y0,y1,y2,z0,z1,z2,w0,w1,w2> (W index j = variable 3+j) with sum F_i G_i = 0.
# Output: whether there are A_i = F_i + sum_a x_a a_{i,a} + sum_{a<a'} alpha_i^{aa'} x_a x_a', B_i likewise, with sum A_i B_i = Q_3.
# Method: degree 1 in x: three linear systems T_a = sum_i (a_{i,a} G_i + b_{i,a} F_i); solution = particular + syzygy space (dim d);
# degree 2 and 3: bilinear system in the 3d syzygy parameters and the 6t numbers alpha, beta; solved by CryptoMiniSat (small).
# A positive answer is verified by multiplying out in the 12-variable exterior algebra.
import sys,json
from itertools import combinations
import pycryptosat
NW=9
P2=list(combinations(range(NW),2)); I2={q:i for i,q in enumerate(P2)}
P3=list(combinations(range(NW),3)); I3={q:i for i,q in enumerate(P3)}
def lin_quad(l,Fm):       # linear (9-bit mask) * quadric (36-bit mask) -> cubic mask
    out=0
    for j in range(NW):
        if l>>j&1:
            for i,(u,v) in enumerate(P2):
                if Fm>>i&1 and j!=u and j!=v: out^=1<<I3[tuple(sorted((j,u,v)))]
    return out
def quad_quad_zero(pairsFG):
    acc={}
    for F,G in pairsFG:
        for i,(u,v) in enumerate(P2):
            if F>>i&1:
                for j,(s,w) in enumerate(P2):
                    if G>>j&1 and len({u,v,s,w})==4:
                        k=tuple(sorted((u,v,s,w))); acc[k]=acc.get(k,0)^1
    return not any(acc.values())
T=[sum(1<<I3[tuple(sorted((b,3+(a+b)%3,6+(a+2*b)%3)))] for b in range(3)) for a in range(3)]
def solve_affine(cols,target):
    # cols: list of masks (one per unknown); returns (particular solution as bitmask over unknowns or None, kernel basis)
    basis={}; ker=[]
    for i,c in enumerate(cols):
        v=1<<i
        while c:
            h=c.bit_length()-1
            if h in basis: c^=basis[h][0]; v^=basis[h][1]
            else: basis[h]=(c,v); break
        else: ker.append(v)
    sol=0; c=target
    while c:
        h=c.bit_length()-1
        if h not in basis: return None,ker
        c^=basis[h][0]; sol^=basis[h][1]
    return sol,ker
def pipeline(FG,TL=120,verbose=True,use_pairs=(0,1,2),use_deg3=True):
    t=len(FG)
    if not quad_quad_zero(FG): return 'BAD INPUT: sum F_i G_i != 0',None
    # unknown index for degree one: (i, side, j): side 0 = a_i (multiplies G_i), side 1 = b_i (multiplies F_i)
    cols=[]
    for i in range(t):
        for side in (0,1):
            for j in range(NW): cols.append(lin_quad(1<<j,FG[i][1-side]))
    part=[]; ker=None
    for a in range(3):
        s,ker=solve_affine(cols,T[a])
        if s is None: return 'NO (degree one: T_%d not in W*U0)'%a,None
        part.append(s)
    d=len(ker)
    if verbose: print('  degree one solvable; syzygy dimension d =',d,flush=True)
    S=pycryptosat.Solver(threads=1,time_limit=TL); nv=[0]
    def new(): nv[0]+=1; return nv[0]
    kap=[[new() for _ in range(d)] for _ in range(3)]
    prs=[(0,1),(0,2),(1,2)]
    al=[[new() for _ in range(t)] for _ in prs]; be=[[new() for _ in range(t)] for _ in prs]
    cache={}
    def AND(x,y):
        k=(min(x,y),max(x,y))
        if k not in cache:
            z=new(); S.add_clause([-z,x]); S.add_clause([-z,y]); S.add_clause([z,-x,-y]); cache[k]=z
        return cache[k]
    # affine form of coordinate (i,side,j) of lambda_a: constant bit + set of kappa variables
    def coord(a,i,side,j):
        idx=(i*2+side)*NW+j
        return (part[a]>>idx&1, [kap[a][k] for k in range(d) if ker[k]>>idx&1])
    def addprod(acc,f,g):   # acc: dict var-> parity, key 0 = constant
        c1,v1=f; c2,v2=g
        if c1 and c2: acc[0]=acc.get(0,0)^1
        if c1:
            for y in v2: acc[y]=acc.get(y,0)^1
        if c2:
            for x in v1: acc[x]=acc.get(x,0)^1
        for x in v1:
            for y in v2:
                z=AND(x,y); acc[z]=acc.get(z,0)^1
    def emit(acc):
        rhs=acc.pop(0,0); vs=[v for v,c in acc.items() if c]
        if vs: S.add_xor_clause(vs,bool(rhs))
        elif rhs: S.add_clause([kap[0][0] if d else al[0][0]]); S.add_clause([-(kap[0][0] if d else al[0][0])])
    # degree two
    for pi,(a,a2) in enumerate(prs):
        if pi not in use_pairs: continue
        for (u,v) in P2:
            acc={}
            for i in range(t):
                for (aa,bb) in ((a,a2),(a2,a)):
                    addprod(acc,coord(aa,i,0,u),coord(bb,i,1,v)); addprod(acc,coord(aa,i,0,v),coord(bb,i,1,u))
                if FG[i][1]>>I2[(u,v)]&1: acc[al[pi][i]]=acc.get(al[pi][i],0)^1
                if FG[i][0]>>I2[(u,v)]&1: acc[be[pi][i]]=acc.get(be[pi][i],0)^1
            emit(acc)
    # degree three
    for j in (range(NW) if use_deg3 else []):
        acc={}
        for pi,(a,a2) in enumerate(prs):
            a3=3-a-a2
            for i in range(t):
                addprod(acc,(0,[al[pi][i]]),coord(a3,i,1,j)); addprod(acc,(0,[be[pi][i]]),coord(a3,i,0,j))
        emit(acc)
    sat,sol=S.solve()
    if sat is None: return 'UNKNOWN (residual system, time limit)',None
    if not sat: return 'NO (degree two/three residual system UNSAT; d = %d)'%d,None
    # reconstruct on 12 variables: x_a = a, W index j = 3+j
    lam=[]
    for a in range(3):
        v=part[a]
        for k in range(d):
            if sol[kap[a][k]]: v^=ker[k]
        lam.append(v)
    fac=[]
    for i in range(t):
        pair=[]
        for side in (0,1):
            f=set()
            for q,(u,v) in enumerate(P2):
                if FG[i][side]>>q&1: f.add((3+u,3+v))
            for a in range(3):
                for j in range(NW):
                    if lam[a]>>((i*2+side)*NW+j)&1: f.add((a,3+j))
            for pi,(a,a2) in enumerate(prs):
                if sol[(al if side==0 else be)[pi][i]]: f.add((a,a2))
            pair.append(f)
        fac.append(pair)
    acc=set()
    for A,B in fac:
        for p in A:
            for q in B:
                if not set(p)&set(q): acc^={frozenset(p+q)}
    Q={frozenset((a,3+b,6+(a+b)%3,9+(a+2*b)%3)) for a in range(3) for b in range(3)}
    if tuple(use_pairs)!=(0,1,2) or not use_deg3: return 'PARTIAL SYSTEM SAT',fac
    return ('YES (verified by multiplication)' if acc==Q else 'INTERNAL ERROR: residual SAT but product mismatch'),fac
if __name__=='__main__':
    # tests: pure data of a known decomposition given as a 'v' line of r332d/r336 style (pairs of 12 variables, A rows then B rows)
    ARGV341=sys.argv[1:]
    outf,t=ARGV341[0],int(ARGV341[1])
    pairs12=list(combinations(range(12),2)); m=len(pairs12)
    bits=[l.split()[1] for l in open(outf) if l.startswith('v')][0]
    FG=[]
    for k in range(t):
        pr=[]
        for off in (k*m,t*m+k*m):
            msk=0
            for i,(u,v) in enumerate(pairs12):
                if bits[off+i]=='1' and u>=3: msk|=1<<I2[(u-3,v-3)]
            pr.append(msk)
        FG.append(tuple(pr))
    print('pipeline on the pure data of',outf,':',pipeline(FG)[0])
    if len(ARGV341)>2:
        import random
        rnd=random.Random(1); F0,G0=FG[0]; FG[0]=(F0^(1<<rnd.randrange(36)),G0)
        print('after flipping one coefficient of F_1:',pipeline(FG)[0])
