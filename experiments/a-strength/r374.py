# r374.py (round 361): integer tiles for the hub-and-spokes construction.
# A tile is R = {0, gam} + S-triples t{lam-1, lam, lam+1} + Z-triples v{lam, 1-lam, -lam} (t, v nonzero integers) whose
# N = 2 + 3m elements are pairwise distinct modulo N.  Then R + N*Z = Z, and translated copies (a -> a + sN) of the
# hub with its m spokes cover N rows each with 1 + m products per orbit: sigma <= ((1+m)/(2+3m)) p^2 + O_m(p).
import sys
def tiles(lam,m,limit=3):
    N=2+3*m; fam=[]
    for t in range(1,N):
        S=frozenset(((lam-1)*t%N,lam*t%N,(lam+1)*t%N)); Zs=frozenset((lam*t%N,(1-lam)*t%N,(-lam*t)%N))
        if len(S)==3 and 0 not in S: fam.append(('S',t,S))
        if len(Zs)==3 and 0 not in Zs: fam.append(('Z',t,Zs))
    out=[]
    def dfs(used,chosen,start):
        if len(out)>=limit: return
        if len(chosen)==m:
            gam=[a for a in range(N) if a not in used][0]; out.append((gam,list(chosen))); return
        # choose the smallest uncovered element that must be covered (all but one element are covered): branch on families
        for i in range(start,len(fam)):
            f=fam[i]
            if not (f[2]&used):
                chosen.append(f); dfs(used|f[2],chosen,i+1); chosen.pop()
                if len(out)>=limit: return
    dfs(frozenset([0]),[],0)
    return N,out
for lam in (3,2,4,5):
    for m in range(1,11):
        N,out=tiles(lam,m,limit=1)
        if out:
            gam,ch=out[0]
            print('lambda',lam,'m',m,'N',N,'ratio %.4f'%((2+3*m)/(1+m)),'coefficient (1+m)/(2+3m) = %.4f'%((1+m)/(2+3*m)),'gamma',gam,'spokes',[(f[0],f[1]) for f in ch],flush=True)
        else: print('lambda',lam,'m',m,'N',N,'no tile modulo N',flush=True)
