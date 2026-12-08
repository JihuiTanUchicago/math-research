# Second AI audit, run 113 (2026-12-08): Sections 342 to 345 of proofs/MILESTONE_B_FILTERS_CLAUDE.md (R524, R525, R527).
# Own code (helpers as in audits/scripts/audit_r1473_r1480_hall_structure.py); does not import the author's modules.
# A. R524 (i): replay of the author's sample (same seed and call order as experiments/s41/r1481_minfill.py), with
#    the fill count of the script (one-sided: pairs with A2_ij = 1, A_ij = 0), with and without the script's shortcut
#    'no Hall check when the fill is 0', and with the fill of R523 (i) (two-sided: A2_ij != A_ij).
# B. R524 (ii): the explicit graph; exact (REC) on q = i/20.
# C. R524 (iii) / C1390: exact form of (REC) at a fixed j as a mass inequality; is the form of C1390 '(REC) itself'?
import itertools, random
from fractions import Fraction
def rank_rows(rows):
    rows=list(rows); r=0
    for i in range(len(rows)):
        if rows[i]==0: continue
        r+=1; low=rows[i]&-rows[i]
        for k in range(i+1,len(rows)):
            if rows[k]&low: rows[k]^=rows[i]
    return r
def adj(N,edges):
    a=[0]*N
    for i,j in edges: a[i]|=1<<j; a[j]|=1<<i
    return a
def ranks(a,N): return [rank_rows([a[i]&S for i in range(N) if S>>i&1]) for S in range(1<<N)]
def schur(a,N,u,v):
    b=[0]*N
    for i in range(N):
        if i in (u,v): continue
        row=a[i]
        if a[i]>>u&1: row^=a[v]
        if a[i]>>v&1: row^=a[u]
        b[i]=row&~(1<<u)&~(1<<v)
    return b
def compress(b,N,u,v):
    rest=[i for i in range(N) if i not in (u,v)]
    return [sum(1<<y for y,j in enumerate(rest) if b[i]>>j&1) for i in rest]
def fills(a,N,u,v):
    b=schur(a,N,u,v); two=one=0
    for i in range(N):
        for j in range(i+1,N):
            if i in (u,v) or j in (u,v): continue
            if (b[i]>>j&1)!=(a[i]>>j&1): two+=1; one+=(b[i]>>j&1)
    return two,one
def tables(a,N,R,u,v):
    rest=[i for i in range(N) if i not in (u,v)]; bu=1<<u; bv=1<<v; D={}; cap={}
    for m in range(1<<len(rest)):
        S=0
        for i,x in enumerate(rest):
            if m>>i&1: S|=1<<x
        y=(R[S|bu|bv]-2)//2; D[S]=(y,R[S]//2,R[S|bu]//2,R[S|bv]//2); cap[S]=(D[S][2]==y+1)+(D[S][3]==y+1)
    return D,cap
def deficiency(D,cap,N):
    bad=[S for S in D if D[S][1]==D[S][0]-1]; slots={}
    def cand(S):
        return [S&~(1<<w) for w in range(N) if S>>w&1 and D[S&~(1<<w)][0]==D[S][0]-1 and cap[S&~(1<<w)]>0]
    def aug(B,seen):
        for T in cand(B):
            for c in range(cap[T]):
                s=(T,c)
                if s in seen: continue
                seen.add(s)
                if s not in slots or aug(slots[s],seen): slots[s]=B; return True
        return False
    return len(bad)-sum(aug(B,set()) for B in bad), len(bad)
def edges(a,N): return [(x,y) for x in range(N) for y in range(x+1,N) if a[x]>>y&1]
def recursive(a,N,side,shortcut):
    # returns True if some step of the minimum-fill elimination has positive Hall deficiency
    while any(a):
        E=edges(a,N); fl={e:fills(a,N,*e)[side] for e in E}; e=min(E,key=lambda x:fl[x])
        if not (shortcut and fl[e]==0):
            D,cap=tables(a,N,ranks(a,N),*e)
            if deficiency(D,cap,N)[0]>0: return True
        a=compress(schur(a,N,*e),N,*e); N-=2
    return False
print('A. replay of the sample of r1481_minfill.py (seed 1481)')
random.seed(1481)
for N,cnt in [(7,1500),(8,800),(9,300)]:
    P=list(itertools.combinations(range(N),2)); nofree1=nofree2=0; f_script=f_noshort=f_two=f_two_all=f_one_all=0; zero_fill_def=0
    for _ in range(cnt):
        a=adj(N,[e for e in P if random.random()<random.choice([0.3,0.45,0.6,0.75])])
        if not any(a): continue
        E=edges(a,N); m2=min(fills(a,N,*e)[0] for e in E); m1=min(fills(a,N,*e)[1] for e in E)
        f_one_all+=recursive(a,N,1,False); f_two_all+=recursive(a,N,0,False)
        if m1>0:
            nofree1+=1; f_script+=recursive(a,N,1,True); f_noshort+=recursive(a,N,1,False)
        if m2>0:
            nofree2+=1; f_two+=recursive(a,N,0,False)
        # first step only: a pivot creating no edge (one-sided fill 0) with positive Hall deficiency?
        R=ranks(a,N)
        for e in E:
            if fills(a,N,*e)[1]==0:
                D,cap=tables(a,N,R,*e)
                if deficiency(D,cap,N)[0]>0: zero_fill_def+=1
    print(f'   N={N}: {cnt} graphs; without a pivot creating no edge (script count): {nofree1}; recursive failures as in the script: {f_script}; '
          f'same without the fill-0 shortcut: {f_noshort}; over ALL graphs of the sample, no shortcut: {f_one_all}')
    print(f'        two-sided fill (R523 (i)): without a no-fill pivot: {nofree2}; recursive failures among them: {f_two}; over all graphs: {f_two_all}; '
          f'first-step pivots creating no edge but with positive Hall deficiency: {zero_fill_def}')
def rec_exact(a,N,R,E,qs):
    r=R[(1<<N)-1]//2; ok=0; n0=N-2
    for (u,v) in E:
        D,cap=tables(a,N,R,u,v); good=True
        for q in qs:
            for j in range(1,r+1):
                dec=Fraction(0)
                for S,(y,x0,xu,xv) in D.items():
                    k=bin(S).count('1'); w=q**k*(1-q)**(n0-k)
                    dec+=w*(q*(1-q)*((xu>=j)+(xv>=j)-2*(y>=j))+(1-q)**2*((x0>=j)-(y>=j)))
                if dec<0: good=False
        ok+=good
    return ok
print('B. explicit graphs of R524 (ii) and of the seeded search')
qs=[Fraction(i,20) for i in range(1,20)]
for a in ([498,281,408,326,327,449,57,37,63],[498,337,464,448,455,385,159,381,191]):
    N=9; sym=all((a[i]>>j&1)==(a[j]>>i&1) for i in range(N) for j in range(N)) and all(not a[i]>>i&1 for i in range(N))
    R=ranks(a,N); E=edges(a,N); fl={e:fills(a,N,*e) for e in E}; df={}
    for e in E:
        D,cap=tables(a,N,R,*e); df[e]=deficiency(D,cap,N)[0]
    m1=min(x[1] for x in fl.values()); m2=min(x[0] for x in fl.values())
    p1=[e for e in E if fl[e][1]==m1]; p2=[e for e in E if fl[e][0]==m2]
    print(f'   masks {a}: symmetric {sym}, rank {R[-1]}, edges {len(E)}; one-sided min fill {m1} at {p1}, deficiencies {[df[e] for e in p1]}; '
          f'two-sided min fill {m2} at {p2}, deficiencies {[df[e] for e in p2]}; Hall-good pivots {sum(d==0 for d in df.values())}/{len(E)}; '
          f'(REC) exact on q = i/20: {rec_exact(a,N,R,E,qs)}/{len(E)}')
print('C. (REC) at level j as a mass inequality, and the form of C1390')
# For a pivot and j >= 1:  P(X_A >= j) - RHS = -(1-q)^2 BAD_j + q(1-q) SUR_j + (1-q)^2 UP_j, where
#   BAD_j = sum of w(S0) over bad S0 with y(S0) = j, SUR_j = sum of w(T) s(T) over T with y(T) = j-1 (s = number of surplus
#   ends), UP_j = sum of w(T) over T with y(T) = j-1 and X0(T) = j.  C1390 keeps only the T contained in some bad S0 of
#   level j and drops UP_j (aggregate necessary condition of its transport form): SURin_j.
random.seed(113); ident=0; cases=0; rec_ok=0; c1390_agg_fail_but_rec=0; ex=None
P6=list(itertools.combinations(range(6),2)); P7=list(itertools.combinations(range(7),2))
gl=[(6,adj(6,[P6[t] for t in range(15) if code>>t&1])) for code in range(1,1<<15,37)]
gl+=[(7,adj(7,[e for e in P7 if random.random()<random.choice([0.3,0.5,0.7])])) for _ in range(120)]
for N,a in gl:
    if not any(a): continue
    R=ranks(a,N); r=R[-1]//2; n0=N-2
    for (u,v) in edges(a,N):
        D,cap=tables(a,N,R,u,v)
        for q in (Fraction(2707,10000),Fraction(1,2)):
            w={S:q**bin(S).count('1')*(1-q)**(n0-bin(S).count('1')) for S in D}
            for j in range(1,r+1):
                dec=sum(w[S]*(q*(1-q)*((xu>=j)+(xv>=j)-2*(y>=j))+(1-q)**2*((x0>=j)-(y>=j))) for S,(y,x0,xu,xv) in D.items())
                bad=[S for S in D if D[S][0]==j and D[S][1]==j-1]
                BAD=sum(w[S] for S in bad); SUR=sum(w[T]*cap[T] for T in D if D[T][0]==j-1)
                UP=sum(w[T] for T in D if D[T][0]==j-1 and D[T][1]==j)
                SURin=sum(w[T]*cap[T] for T in D if D[T][0]==j-1 and any(T&S==T for S in bad))
                cases+=1; ident+=(dec!=-(1-q)**2*BAD+q*(1-q)*SUR+(1-q)**2*UP)
                if dec>=0:
                    rec_ok+=1
                    if (1-q)**2*BAD>q*(1-q)*SURin:
                        c1390_agg_fail_but_rec+=1
                        if ex is None: ex=(N,a,(u,v),j,str(q),float((1-q)**2*BAD),float(q*(1-q)*SURin),float(dec))
print(f'   (pivot, j, q) cases {cases}; decomposition mismatches {ident}; cases where (REC) holds {rec_ok}; of these, cases where the '
      f'bad mass exceeds the surplus mass inside bad sets (aggregate form of C1390 fails): {c1390_agg_fail_but_rec}')
print('   first example (N, masks, pivot, j, q, bad mass, inside surplus mass, (REC) slack):',ex)
