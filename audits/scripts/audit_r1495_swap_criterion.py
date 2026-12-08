# Auditor script, run 114 (2026-12-08). Usage: python3 audit_r1495_swap_criterion.py N (N = 5 or 6).
# Section 357.4: for a 4-drop configuration (W, uv) at j = 1 and x in W, the triple (W - x + u, z, v) with z in
# N_Z(v) is a P1 triple (r(Z) = r(Z + v) = 2) iff  a ^ b == {x}  or  b == {x}   (a = N_W(u), b = N_W(v)).
import itertools, sys
def rank(rows):
    rows=[r for r in rows]; r=0
    for c in range(8):
        p=next((i for i in range(r,len(rows)) if rows[i]>>c&1),None)
        if p is None: continue
        rows[r],rows[p]=rows[p],rows[r]
        for i in range(len(rows)):
            if i!=r and rows[i]>>c&1: rows[i]^=rows[r]
        r+=1
    return r
N=int(sys.argv[1]); pairs=[(u,v) for u in range(N) for v in range(u+1,N)]
tested=bad=valid=0
for code in range(1<<len(pairs)):
    adj=[0]*N
    for t,(u,v) in enumerate(pairs):
        if code>>t&1: adj[u]|=1<<v; adj[v]|=1<<u
    rk=[rank([adj[i]&U for i in range(N) if U>>i&1]) for U in range(1<<N)]
    for (u0,v0) in pairs:
        if not adj[u0]>>v0&1: continue
        for (u,v) in ((u0,v0),(v0,u0)):
            for W in range(1<<N):
                if W>>u&1 or W>>v&1 or rk[W]!=0 or rk[W|1<<u|1<<v]!=4: continue
                a=adj[u]&W; b=adj[v]&W
                for x in range(N):
                    if not W>>x&1: continue
                    Z=(W&~(1<<x))|1<<u
                    ok = rk[Z]==2 and rk[Z|1<<v]==2          # v ~ u in Z, so a z exists
                    pred = (a^b)==(1<<x) or b==(1<<x)
                    tested+=1; valid+=ok; bad+= ok!=pred
print("N=%d: (W, oriented uv, x) tested %d, valid images %d, mismatches with the criterion %d"%(N,tested,valid,bad))
