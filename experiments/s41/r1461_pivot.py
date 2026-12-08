# Round 1461: exhaustive test of C1377 (f(A) <= (1-q^2/2)^(rank/2)) over all graphs on N <= 6 vertices (alternating GF(2) matrices),
# existence of a good pivot, and candidate pivot rules (min joint degree, no fill-in, leaf).
import itertools, math, sys
def rank_masks(rows):
    rows=[r for r in rows]; rk=0
    for bit in range(len(rows)):
        piv=None
        for i in range(rk,len(rows)):
            if rows[i]>>bit&1: piv=i; break
        if piv is None: continue
        rows[rk],rows[piv]=rows[piv],rows[rk]
        for i in range(len(rows)):
            if i!=rk and rows[i]>>bit&1: rows[i]^=rows[rk]
        rk+=1
    return rk
def adj_from(N,edges):
    a=[0]*N
    for (i,j) in edges: a[i]|=1<<j; a[j]|=1<<i
    return a
def sub_rank(a,S):
    idx={v:t for t,v in enumerate(S)}
    rows=[]
    for v in S:
        m=0
        for w in S:
            if a[v]>>w&1: m|=1<<idx[w]
        rows.append(m)
    return rank_masks(rows)
def f(a,q):
    N=len(a); tot=0.0
    for mask in range(1<<N):
        S=[i for i in range(N) if mask>>i&1]
        tot+=q**len(S)*(1-q)**(N-len(S))*2.0**(-sub_rank(a,S)/2)
    return tot
def schur(a,u,v):
    N=len(a); rest=[i for i in range(N) if i not in (u,v)]; idx={x:t for t,x in enumerate(rest)}
    b=[0]*len(rest); fill=0
    for i in rest:
        for j in rest:
            if i==j: continue
            val=(a[i]>>j&1)^((a[i]>>u&1)&(a[v]>>j&1))^((a[i]>>v&1)&(a[u]>>j&1))
            if val: b[idx[i]]|=1<<idx[j]
            if val and not (a[i]>>j&1): fill+=1
    return b,fill//2
def main():
  qs=[2*math.exp(-2),0.2,0.5,0.8]
  for N in range(2,7):
      pairs=list(itertools.combinations(range(N),2)); viol=0; nopivot=0; rule_fail={"mindeg":0,"nofill":0,"leaf":0}; total=0; worst=0
      for code in range(1<<len(pairs)):
          E=[pairs[t] for t in range(len(pairs)) if code>>t&1]
          if not E: continue
          a=adj_from(N,E); r=sub_rank(a,list(range(N)))
          if r==0: continue
          total+=1
          for q in qs:
              fa=f(a,q); tg=(1-q*q/2)**(r/2); worst=max(worst,fa/tg); viol+=fa>tg+1e-12
          q=qs[0]; fa=f(a,q); goods=[]; info=[]
          for (u,v) in E:
              b,fill=schur(a,u,v); fb=f(b,q) if b else 1.0
              ok=fa<=(1-q*q/2)*fb+1e-12; goods.append(ok)
              deg=bin(a[u]).count('1')+bin(a[v]).count('1')
              leaf=min(bin(a[u]).count('1'),bin(a[v]).count('1'))==1
              info.append((deg,fill,leaf,ok))
          if not any(goods): nopivot+=1
          md=min(x[0] for x in info)
          if not any(ok for d,fl,lf,ok in info if d==md): rule_fail["mindeg"]+=1
          nf=[ok for d,fl,lf,ok in info if fl==0]
          if nf and not any(nf): rule_fail["nofill"]+=1
          lf_=[ok for d,fl,lf,ok in info if lf]
          if lf_ and not any(lf_): rule_fail["leaf"]+=1
      print(f"N={N}: {total} graphs (labelled, nonzero rank); C1377 violations over q in {[round(x,3) for x in qs]}: {viol} (max f/target {worst:.6f}); graphs with no good pivot (q=2e^-2): {nopivot}; rule failures {rule_fail}")
      sys.stdout.flush()

if __name__=="__main__":
  main()
