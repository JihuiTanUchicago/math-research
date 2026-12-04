#!/usr/bin/env python3
"""Auditor script for proofs/R034_GENERALIZATION_CLAUDE_01.md sections 1 to 4.
Independent implementation of the criterion R035 (does not import r351_gen.py).
usage: audit_r034_claude_sec1_4.py [KP KQ]   (enumeration with the semantics of r351.c)"""
import sys, itertools, random
p=5
n=3*p; sh=(1,1,2)   # variables: y_i = i, z_i = p+i, w_i = 2p+i
def g(v,j=1):
    grp=v//p; return grp*p+(v%p+j*sh[grp])%p
def gm(mon,j): return frozenset(g(v,j) for v in mon)
def canon(mon): return min(tuple(sorted(gm(mon,j))) for j in range(p))
cross=[frozenset((u,v)) for u in range(n) for v in range(u+1,n) if u//p!=v//p]
cubid={}
def cid(mon):
    c=canon(mon)
    return cubid.setdefault(c,len(cubid))
T=[1<<cid(frozenset((0,p+a,2*p+a))) for a in range(p)]
# vec[m][v] = bit of the class of Tr(v*m), or 0
vec=[[ (1<<cid(m|{v})) if v not in m else 0 for v in range(n)] for m in cross]
def trq(P,Pp):
    """Tr(P P') as a set of quartic orbit classes (XOR)."""
    acc=set()
    for a in P:
        for b in Pp:
            if cross[a]&cross[b]: continue
            acc^={canon(cross[a]|cross[b])}
    return acc
def solve_rows(P,Pp):
    """returns (rowmask, solutions) ; solutions[a] = (lambda set, mu set) with Tr(lambda P + mu P') = T_a"""
    basis=[]  # (pivotbit, vec, tag) tag = bitmask over 2n generators (lambda vars for P: 0..n-1; mu vars for P': n..2n-1)
    for side,S in ((0,P),(1,Pp)):
        for v in range(n):
            x=0
            for m in S: x^=vec[m][v]
            t=1<<(side*n+v)
            for pb,bv,bt in basis:
                if x>>pb&1: x^=bv; t^=bt
            if x: basis.append((x.bit_length()-1,x,t))
    mask=0; sol={}
    for a in range(p):
        x=T[a]; t=0
        for pb,bv,bt in basis:
            if x>>pb&1: x^=bv; t^=bt
        if x==0: mask|=1<<a; sol[a]=t
    return mask,sol
# ---------- end-to-end test of the Proposition by full expansion ----------
def mulx(A,B):
    R=set()
    for m in A:
        for k in B:
            if m&k: continue
            R^={m|k}
    return R
def expand_check(P,Pp):
    """build A,B from the solution, expand sum_j g^j(A) g^j(B) with real monomials;
    x_a is variable 100+a."""
    if trq(P,Pp): return None
    mask,sol=solve_rows(P,Pp)
    A={cross[m] for m in Pp}; B={cross[m] for m in P}
    for a,t in sol.items():
        for v in range(n):
            if t>>v&1: A^={frozenset((100+a,v))}        # lambda_a multiplies P, sits in A
            if t>>(n+v)&1: B^={frozenset((100+a,v))}    # mu_a multiplies P', sits in B
    S=set()
    for j in range(p):
        gA={frozenset((v if v>=100 else g(v,j)) for v in m) for m in A}
        gB={frozenset((v if v>=100 else g(v,j)) for v in m) for m in B}
        S^=mulx(gA,gB)
    target=set()
    for a in sol:
        for b in range(p):
            target^={frozenset((100+a,b,p+(a+b)%p,2*p+(a+2*b)%p))}
    R=S^target
    ok=all(sum(1 for v in m if v>=100)==2 for m in R)
    # invariance of the residual under g
    inv={frozenset((v if v>=100 else g(v,1)) for v in m) for m in R}==R
    return bin(mask).count('1'),ok and inv
def idx(s):
    names={'y':0,'z':p,'w':2*p}
    return cross.index(frozenset((names[s[0]]+int(s[1]),names[s[2]]+int(s[3]))))
if __name__=='__main__':
    assert len(cross)==75
    # dimension of I_2 for several p: all orbits of pairs have size p
    for q in (3,5,7,11):
        N=3*q
        def gq(v): return (v//q)*q+(v%q+sh[v//q])%q
        seen=set(); orb=0; sizes=set()
        for u in range(N):
            for v in range(u+1,N):
                m=frozenset((u,v))
                if m in seen: continue
                o=set(); x=m
                while x not in o: o.add(x); x=frozenset(map(gq,x))
                seen|=o; orb+=1; sizes.add(len(o))
        print('p=%d: invariant quadrics dim %d, (9p-3)/2 = %d, orbit sizes %s'%(q,orb,(9*q-3)//2,sizes))
    # SAT gadget of section 2: P' = y3z4, P = y3w3 + y4z4
    print('section 2 gadget (rows, expansion ok):',expand_check([idx('y3w3'),idx('y4z4')],[idx('y3z4')]), 'rowmask',solve_rows([idx('y3w3'),idx('y4z4')],[idx('y3z4')])[0])
    # LB34 gadget r=0,s=1,b=0: P' = y0 z1, P = y0 z2 + z1 w2
    print('LB34 gadget (rows, expansion ok):',expand_check([idx('y0z2'),idx('z1w2')],[idx('y0z1')]), 'rowmask',solve_rows([idx('y0z2'),idx('z1w2')],[idx('y0z1')])[0])
    random.seed(1); cnt=0; bad=0; hist={}
    while cnt<300:
        Pp=random.sample(range(75),random.randint(1,3)); P=random.sample(range(75),random.randint(1,4))
        r=expand_check(P,Pp)
        if r is None: continue
        cnt+=1; hist[r[0]]=hist.get(r[0],0)+1
        if not r[1]: bad+=1
    print('300 random valid pairs: full expansion agrees with the criterion in all but',bad,'; rows histogram',dict(sorted(hist.items())))
    # converse direction sanity: a row NOT in the mask cannot be produced (brute force over lambda, mu impossible: 2^30); skipped
    if len(sys.argv)==3:
        KP,KQ=int(sys.argv[1]),int(sys.argv[2])
        reps=sorted({cross.index(frozenset(canon(m))) for m in cross})
        tot=val=0; hist=[0]*(p+1); val_nz=0; hist_nz=[0]*(p+1); distinct=set()
        Ps=[c for k in range(1,KQ+1) for c in itertools.combinations(range(75),k)]
        for r in reps:
            for k in range(0,KP):
                for S in itertools.combinations(range(75),k):
                    Pp=set([r])^set(S) if r in S else set([r])|set(S)
                    # precompute product table for speed
                    for P in Ps:
                        tot+=1
                        if trq(P,Pp): continue
                        val+=1; c=bin(solve_rows(P,Pp)[0]).count('1'); hist[c]+=1
                        if Pp:
                            val_nz+=1; hist_nz[c]+=1
        print('KP=%d KQ=%d: tuples %d valid %d histogram %s'%(KP,KQ,tot,val,hist))
        print('   of which with P\' != 0: valid %d histogram %s'%(val_nz,hist_nz))
