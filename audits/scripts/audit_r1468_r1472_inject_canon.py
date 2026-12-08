# Second AI audit, run 112: Sections 329 and 333 of proofs/MILESTONE_B_FILTERS_CLAUDE.md (R511 (i) INJECT, R515 CANON).
# Independent of experiments/s41 (own rank code; y is computed from rank(A_(S0+u+v)) - 2, and the Schur complement
# identity is tested separately).  Standard library only.  Run: python3 audits/scripts/audit_r1468_r1472_inject_canon.py
import itertools, random
from fractions import Fraction
def rank_rows(rows):
    r=0; rows=list(rows)
    while rows:
        p=rows.pop()
        if p==0: continue
        r+=1; low=p&-p
        rows=[x^p if x&low else x for x in rows]
    return r
def all_ranks(a,N):
    R=[0]*(1<<N)
    for S in range(1,1<<N):
        R[S]=rank_rows([a[i]&S for i in range(N) if S>>i&1])
    return R
def adj(N,edges):
    a=[0]*N
    for x,y in edges: a[x]|=1<<y; a[y]|=1<<x
    return a
def schur(a,N,u,v):
    # symplectic complement of the pivot (u,v): A2 = A_rr + a b^T + b a^T (a = column u, b = column v) on the rest
    rest=[i for i in range(N) if i not in (u,v)]; b=[0]*N
    for i in rest:
        row=a[i]
        if a[i]>>u&1: row^=a[v]
        if a[i]>>v&1: row^=a[u]
        b[i]=row&~(1<<u)&~(1<<v)
    return b
def in_col(a,N,S,vec):
    rows=[a[i]&S for i in range(N) if S>>i&1]
    return rank_rows(rows)==rank_rows(rows+[vec&S])
def info(R,N,u,v):
    rest=[i for i in range(N) if i not in (u,v)]; bu=1<<u; bv=1<<v; D={}
    for m in range(1<<len(rest)):
        S=0
        for i,x in enumerate(rest):
            if m>>i&1: S|=1<<x
        y2=R[S|bu|bv]-2
        D[S]=(y2//2,R[S]//2,R[S|bu]//2,R[S|bv]//2)
    return D
def hall(D,N):
    bad=[S for S,(y,x0,xu,xv) in D.items() if x0==y-1]
    cap={S:(xu==y+1)+(xv==y+1) for S,(y,x0,xu,xv) in D.items()}
    slots={}  # slot -> bad set
    def cand(S):
        out=[]
        for w in range(N):
            if S>>w&1:
                T=S&~(1<<w)
                if D[T][0]==D[S][0]-1:
                    out+= [(T,c) for c in range(cap[T])]
        return out
    def aug(B,seen):
        for s in cand(B):
            if s in seen: continue
            seen.add(s)
            if s not in slots or aug(slots[s],seen):
                slots[s]=B; return True
        return False
    return all(aug(B,set()) for B in bad), len(bad)
def canon(a,D,N,u,v,rule):
    bad=sorted([S for S,(y,x0,xu,xv) in D.items() if x0==y-1], key=lambda S:[i for i in range(N) if S>>i&1])
    load={}
    for S in bad:
        mem=[w for w in range(N) if S>>w&1]
        nu=[w for w in mem if a[u]>>w&1]; nv=[w for w in mem if a[v]>>w&1]
        ws={'u':nu[:1],'v':nv[:1],'uv':sorted(set(nu)|set(nv))[:1],'uelse':(nu or nv)[:1],'greedy':mem}[rule]
        ch=None
        for w in ws:
            T=S&~(1<<w); y,x0,xu,xv=D[T]; c=(xu==y+1)+(xv==y+1)
            if y==D[S][0]-1 and c>0 and load.get(T,0)<c: ch=T; break
        if ch is None: return False
        load[ch]=load.get(ch,0)+1
    return True
def rule_pivots(a,N):
    deg=[bin(x).count('1') for x in a]; E=[(x,y) for x in range(N) for y in range(x+1,N) if a[x]>>y&1]
    dmin=min(d for d in deg if d>0); c=[e for e in E if min(deg[e[0]],deg[e[1]])==dmin]
    mm=min(max(deg[x],deg[y]) for x,y in c)
    return [e for e in c if max(deg[e[0]],deg[e[1]])==mm], E
def rec_exact(D,N,q):
    # exact (REC) difference at each level j, and the three-term decomposition of INJECT
    n0=N-2; out=[]
    for j in range(1,N//2+1):
        lhs=rhs=Fraction(0); dec=Fraction(0)
        for S,(y,x0,xu,xv) in D.items():
            k=bin(S).count('1'); w=q**k*(1-q)**(n0-k)
            lhs+=w*(q*q*(y+1>=j)+q*(1-q)*((xu>=j)+(xv>=j))+(1-q)**2*(x0>=j))
            rhs+=w*(q*q*(y>=j-1)+(1-q*q)*(y>=j))
            if y==j-1: dec+=w*q*(1-q)*((xu==y+1)+(xv==y+1))+w*(1-q)**2*(x0==y+1)
            if y==j and x0==y-1: dec-=w*(1-q)**2
        assert lhs-rhs==dec
        out.append(lhs-rhs)
    return out
N=6; pairs=list(itertools.combinations(range(N),2)); random.seed(112)
st=dict(graphs=0,rule_piv=0,rule_piv_bad=0,graph_some_rule_ok=0,graph_all_rule_ok=0,all_piv=0,all_piv_hall_fail=0,maxbad=0,
        graph_no_hall_pivot=0,struct_viol=0,bad_iff_viol=0,nec_viol=0,schur_viol=0,rec_fail_despite_hall=0,rec_checked=0)
canon_fail={r:0 for r in ('u','v','uv','uelse','greedy')}; rule_hall_fail_pivots=0; example=None
for code in range(1,1<<15):
    a=adj(N,[pairs[t] for t in range(15) if code>>t&1]); R=all_ranks(a,N)
    st['graphs']+=1; rule,E=rule_pivots(a,N); per={r:False for r in canon_fail}; okrule=[]; anyhall=False
    for (u,v) in E:
        D=info(R,N,u,v); isrule=(u,v) in rule
        # structure claimed from R503 (ii)
        for S,(y,x0,xu,xv) in D.items():
            if not (xu in (y,y+1) and xv in (y,y+1) and x0 in (y-1,y,y+1) and (x0!=y-1 or (xu==y and xv==y))): st['struct_viol']+=1
            if code%97==0:
                # R515 (i): bad only if a, b, a+b outside col(B); Section 336: iff
                ia=in_col(a,N,S,a[u]); ib=in_col(a,N,S,a[v]); iab=in_col(a,N,S,a[u]^a[v])
                isbad=(x0==y-1)
                if isbad and (ia or ib or iab): st['nec_viol']+=1
                if isbad!=(not ia and not ib and not iab): st['bad_iff_viol']+=1
        if code%97==0:
            b=schur(a,N,u,v); Rb=all_ranks(b,N)
            if any(Rb[S]!=2*D[S][0] for S in D): st['schur_viol']+=1
        ok,nb=hall(D,N); st['all_piv']+=1; st['all_piv_hall_fail']+=(not ok); anyhall|=ok
        if code%211==0:
            for q in (Fraction(1,7),Fraction(1,2),Fraction(9,10)):
                d=rec_exact(D,N,q); st['rec_checked']+=1
                if ok and min(d)<0: st['rec_fail_despite_hall']+=1
        if isrule:
            st['rule_piv']+=1; st['rule_piv_bad']+=(nb>0); st['maxbad']=max(st['maxbad'],nb); okrule.append(ok)
            if not ok:
                rule_hall_fail_pivots+=1
                if example is None: example=([pairs[t] for t in range(15) if code>>t&1],(u,v))
            for r in canon_fail: per[r]|=canon(a,D,N,u,v,r)
    st['graph_some_rule_ok']+=any(okrule); st['graph_all_rule_ok']+=all(okrule); st['graph_no_hall_pivot']+=(not anyhall)
    for r in canon_fail: canon_fail[r]+=(not per[r])
print(st); print('rule pivots failing Hall:',rule_hall_fail_pivots,'first example:',example)
print('graphs where no rule pivot works, per canonical map:',canon_fail)
