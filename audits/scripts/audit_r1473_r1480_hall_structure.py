# Second AI audit, run 112, second unit: Sections 334 to 341 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
# (R516 HALL-CHECK, R518 BAD-CHAR, R519 SLOT-CHAR, R520 LEVEL-CHAR, R521 INDEG, R522 PIVOT-CE, R523 MIN-FILL).
# Independent of experiments/s41: column-space membership, omega and kernel supports are computed by direct elimination,
# ranks by a separate routine.  ALL pivots are tested (the author's scripts test min-degree pivots only).
# Standard library only.  Run: python3 audits/scripts/audit_r1473_r1480_hall_structure.py   (about 2 minutes)
import itertools, random
from fractions import Fraction
from math import comb
def rank_rows(rows):
    r=0; rows=list(rows)
    while rows:
        p=rows.pop()
        if p==0: continue
        r+=1; low=p&-p
        rows=[x^p if x&low else x for x in rows]
    return r
def adj(N,edges):
    a=[0]*N
    for x,y in edges: a[x]|=1<<y; a[y]|=1<<x
    return a
def elim(a,N,S):
    # rows of A_S with combination tracking; returns (basis [(vec,combo,pivotbit)], kernel [combo])
    basis=[]; ker=[]
    for i in range(N):
        if not S>>i&1: continue
        v=a[i]&S; c=1<<i
        for bv,bc,pb in basis:
            if v&pb: v^=bv; c^=bc
        if v: basis.append((v,c,v&-v))
        else: ker.append(c)
    return basis,ker
def solve(basis,vec):
    # x with A_S x = vec (vec supported in S), or None
    c=0
    for bv,bc,pb in basis:
        if vec&pb: vec^=bv; c^=bc
    return c if vec==0 else None
def par(x): return bin(x).count('1')&1
def schur(a,N,u,v):
    b=[0]*N
    for i in range(N):
        if i in (u,v): continue
        row=a[i]
        if a[i]>>u&1: row^=a[v]
        if a[i]>>v&1: row^=a[u]
        b[i]=row&~(1<<u)&~(1<<v)
    return b
def hall(D,cap,N,want_indeg=False):
    bad=[S for S in D if D[S][1]==D[S][0]-1]; slots={}; indeg={}
    def cand(S):
        out=[]
        for w in range(N):
            if S>>w&1:
                T=S&~(1<<w)
                if D[T][0]==D[S][0]-1 and cap[T]>0: out.append(T)
        return out
    for B in bad:
        for T in cand(B): indeg[T]=indeg.get(T,0)+1
    def aug(B,seen):
        for T in cand(B):
            for c in range(cap[T]):
                s=(T,c)
                if s in seen: continue
                seen.add(s)
                if s not in slots or aug(slots[s],seen):
                    slots[s]=B; return True
        return False
    ok=all(aug(B,set()) for B in bad)
    return (ok,len(bad),indeg) if want_indeg else (ok,len(bad))
def tables(a,N,R,u,v):
    rest=[i for i in range(N) if i not in (u,v)]; bu=1<<u; bv=1<<v; D={}; cap={}
    for m in range(1<<len(rest)):
        S=0
        for i,x in enumerate(rest):
            if m>>i&1: S|=1<<x
        y=(R[S|bu|bv]-2)//2; D[S]=(y,R[S]//2,R[S|bu]//2,R[S|bv]//2); cap[S]=(D[S][2]==y+1)+(D[S][3]==y+1)
    return D,cap
def rule_pivots(a,N):
    deg=[bin(x).count('1') for x in a]; E=[(x,y) for x in range(N) for y in range(x+1,N) if a[x]>>y&1]
    dmin=min(d for d in deg if d>0); c=[e for e in E if min(deg[e[0]],deg[e[1]])==dmin]
    mm=min(max(deg[x],deg[y]) for x,y in c)
    return [e for e in c if max(deg[e[0]],deg[e[1]])==mm], E
def ranks(a,N): return [rank_rows([a[i]&S for i in range(N) if S>>i&1]) for S in range(1<<N)]
C=dict(S_cases=0,badchar=0,slotchar=0,levelgen=0,level_cases=0,aud_lemma=0,exc=0,exc_type_omega0=0,exc_not_badtype=0,fill=0,bad=0,case2_slot_hit=0)
def structure(a,N):
    R=ranks(a,N); EL=[elim(a,N,S) for S in range(1<<N)]
    # R520 (i) for every principal submatrix and every w
    for V in range(1,1<<N):
        supp=0
        for k in EL[V][1]: supp|=k
        for w in range(N):
            if V>>w&1:
                C['level_cases']+=1
                if (R[V&~(1<<w)]==R[V]-2)!=(not supp>>w&1) or R[V&~(1<<w)] not in (R[V],R[V]-2): C['levelgen']+=1
    _,E=rule_pivots(a,N)
    for (u,v) in E:
        D,cap=tables(a,N,R,u,v); b2=schur(a,N,u,v); st={}
        for S in D:
            basis,_=EL[S]; A_=a[u]&S; B_=a[v]&S
            xa=solve(basis,A_); xb=solve(basis,B_); xab=solve(basis,A_^B_)
            ia=xa is not None; ib=xb is not None; iab=xab is not None
            om=par(xa&B_) if (ia and ib) else None
            st[S]=(ia,ib,iab,om); C['S_cases']+=1
            y,x0,xu,xv=D[S]; isbad=(x0==y-1)
            if isbad!=(not ia and not ib and not iab): C['badchar']+=1
            su=((not ia) and (ib or iab)) or (ia and ib and om==1); sv=((not ib) and (ia or iab)) or (ia and ib and om==1)
            if su!=(xu==y+1) or sv!=(xv==y+1): C['slotchar']+=1
            if isbad:
                C['bad']+=1
                if not any(S>>i&1 and S>>j&1 and (b2[i]>>j&1)!=(a[i]>>j&1) for i in range(N) for j in range(i+1,N)): C['fill']+=1
        for S in D:
            if D[S][1]!=D[S][0]-1: continue
            for w in range(N):
                if not S>>w&1: continue
                T=S&~(1<<w); ia,ib,iab,om=st[T]
                if ia and ib: C['aud_lemma']+=1          # auditor lemma: never both inside after one deletion from a bad set
                if D[T][0]==D[S][0]-1:
                    if cap[T]==0:
                        C['exc']+=1
                        if ia and ib and om==0: C['exc_type_omega0']+=1
                        if ia or ib or iab: C['exc_not_badtype']+=1
                    elif ia and ib: C['case2_slot_hit']+=1
random.seed(1121); pairs6=list(itertools.combinations(range(6),2)); ng={6:0,7:0,8:0}
for code in range(1,1<<15,13):
    structure(adj(6,[pairs6[t] for t in range(15) if code>>t&1]),6); ng[6]+=1
for N,cnt in ((7,150),(8,40)):
    P=list(itertools.combinations(range(N),2))
    for _ in range(cnt):
        d=random.choice([0.3,0.5,0.7]); e=[x for x in P if random.random()<d]
        if e: structure(adj(N,e),N); ng[N]+=1
print('A. structure tests, ALL pivots; graphs per order:',ng); print('   ',C)
print('    (badchar, slotchar, levelgen, aud_lemma, exc_type_omega0, exc_not_badtype, fill, case2_slot_hit are mismatch counts; expected 0)')
# B. all 6-vertex graphs, min-degree rule pivots: number of bad sets (R518: 18540), in-degree histogram, Hall
nb=0; hist={}; hf=0
for code in range(1,1<<15):
    a=adj(6,[pairs6[t] for t in range(15) if code>>t&1]); R=ranks(a,6); rule,_=rule_pivots(a,6)
    for (u,v) in rule:
        D,cap=tables(a,6,R,u,v); ok,n,indeg=hall(D,cap,6,True); nb+=n; hf+=(not ok)
        for T,d in indeg.items(): hist[d]=hist.get(d,0)+1
print(f'B. 6 vertices, all graphs, min-degree rule pivots: bad sets {nb}; slot in-degree histogram {dict(sorted(hist.items()))}; rule pivots failing Hall {hf}')
# C. the explicit examples of Section 340
def rec_and_dom(a,N,R,E):
    r=R[(1<<N)-1]//2; qs=[Fraction(i,20) for i in range(1,20)]; recok=0
    # distribution of rank(A_S)/2 by |S|
    cnt={}
    for S in range(1<<N): cnt[(bin(S).count('1'),R[S]//2)]=cnt.get((bin(S).count('1'),R[S]//2),0)+1
    mingap=None
    for q in qs:
        for j in range(1,r+1):
            lhs=sum(c*q**s*(1-q)**(N-s) for (s,x),c in cnt.items() if x>=j)
            rhs=sum(comb(r,i)*(q*q)**i*(1-q*q)**(r-i) for i in range(j,r+1))
            g=lhs-rhs; mingap=g if mingap is None else min(mingap,g)
    for (u,v) in E:
        D,cap=tables(a,N,R,u,v); n0=N-2; good=True
        for q in qs:
            for j in range(1,r+1):
                dec=Fraction(0)
                for S,(y,x0,xu,xv) in D.items():
                    k=bin(S).count('1'); w=q**k*(1-q)**(n0-k)
                    dec+=w*(q*(1-q)*((xu>=j)+(xv>=j)-2*(y>=j))+(1-q)**2*((x0>=j)-(y>=j)))
                if dec<0: good=False
        recok+=good
    return recok,mingap
for masks in ([396,368,409,245,46,410,394,109,103],[108,196,499,385,100,213,183,366,140]):
    N=9; a=masks; assert all((a[i]>>j&1)==(a[j]>>i&1) for i in range(N) for j in range(N)) and all(not a[i]>>i&1 for i in range(N))
    R=ranks(a,N); rule,E=rule_pivots(a,N); res={}
    for e in E:
        D,cap=tables(a,N,R,*e); res[e]=hall(D,cap,N)[0]
    fills={e:sum((schur(a,N,*e)[i]>>j&1)!=(a[i]>>j&1) for i in range(N) for j in range(i+1,N) if i not in e and j not in e) for e in E}
    mf=min(fills.values()); mfp=[e for e in E if fills[e]==mf]
    recok,gap=rec_and_dom(a,N,R,E)
    print(f'C. masks {masks}: rank {R[-1]}, edges {len(E)}; rule pivots {rule} Hall: {[res[e] for e in rule]}; pivots satisfying Hall {sum(res.values())}/{len(E)}; '
          f'(REC) exact on q = i/20: {recok}/{len(E)}; min exact domination gap {gap} ; min-fill ({mf}) pivots {mfp} Hall: {[res[e] for e in mfp]}')
a=[20,108,187,230,69,78,186,76]; N=8; R=ranks(a,N); D,cap=tables(a,N,R,0,4); ok,n,indeg=hall(D,cap,N,True)
T=(1<<2)|(1<<3)|(1<<6); print(f'C. 8-vertex example, pivot (0,4): symmetric {all((a[i]>>j&1)==(a[j]>>i&1) for i in range(N) for j in range(N))}, is rule pivot {(0,4) in rule_pivots(a,N)[0]}, slot {{2,3,6}} in-degree {indeg.get(T)}, capacity {cap[T]}, max in-degree {max(indeg.values())}')
# D. R523: the lemma defines fill pairs as A2_ij != A_ij (two-sided, as in R504); experiments/s41/r1480_rules.py counts only
#    pairs with A2_ij = 1 and A_ij = 0 (one-sided, via r1461_pivot.schur).  Compare the two rules (ties: smallest index).
def fills(a,N,u,v):
    b=schur(a,N,u,v); two=one=0
    for i in range(N):
        for j in range(i+1,N):
            if i in (u,v) or j in (u,v): continue
            if (b[i]>>j&1)!=(a[i]>>j&1):
                two+=1; one+=(b[i]>>j&1)
    return two,one
def survey(graphs,N,label):
    f2=f1=tot=0; onesided_zero_with_bad=0; bad_without_added=0; ex=None
    for a in graphs:
        R=ranks(a,N); E=rule_pivots(a,N)[1]; tot+=1; fl={e:fills(a,N,*e) for e in E}; hl={}
        def good(e):
            if e not in hl:
                D,cap=tables(a,N,R,*e); hl[e]=hall(D,cap,N)
            return hl[e]
        e2=min(E,key=lambda e:fl[e][0]); e1=min(E,key=lambda e:fl[e][1])
        f2+=(not good(e2)[0]); f1+=(not good(e1)[0])
        if not good(e2)[0] and ex is None: ex=(a,e2,fl[e2])
        for e in E:
            if fl[e][1]==0 and good(e)[1]>0: onesided_zero_with_bad+=1
    print(f'D. {label}: {tot} graphs; min-fill pivot fails Hall: two-sided (definition of R523 (i)) {f2}, one-sided (script) {f1}; '
          f'pivots with one-sided fill 0 but with bad sets: {onesided_zero_with_bad}; first two-sided failure: {ex}')
survey((adj(6,[pairs6[t] for t in range(15) if code>>t&1]) for code in range(1,1<<15)),6,'6 vertices (all)')
random.seed(1122)
for N,cnt in ((7,600),(8,300),(9,120)):
    P=list(itertools.combinations(range(N),2)); gs=[]
    while len(gs)<cnt:
        d=random.choice([0.25,0.4,0.55,0.7]); e=[x for x in P if random.random()<d]
        if e: gs.append(adj(N,e))
    survey(gs,N,f'{N} vertices ({cnt} random)')
survey([[396,368,409,245,46,410,394,109,103],[108,196,499,385,100,213,183,366,140]],9,'the two F245 graphs')
