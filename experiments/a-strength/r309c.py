# exhaustive: largest linear L in M_r(F2) with I + L inside GL_r(F2), r = 2, 3 (affine spaces of nonsingular matrices; base I wlog)
import itertools
def run(r):
    N=r*r
    def det_nonzero(m):
        rows=[(m>>(r*i))&((1<<r)-1) for i in range(r)]; rk=0
        for c in range(r):
            p=next((i for i in range(rk,r) if rows[i]>>c&1),None)
            if p is None: return False
            rows[rk],rows[p]=rows[p],rows[rk]
            for i in range(r):
                if i!=rk and rows[i]>>c&1: rows[i]^=rows[rk]
            rk+=1
        return True
    I=sum(1<<(r*i+i) for i in range(r))
    ok=[det_nonzero(I^v) for v in range(1<<N)]
    best=[0]
    def rec(span,start,dim):
        best[0]=max(best[0],dim)
        for v in range(start,1<<N):
            if v in span: continue
            if all(ok[s^v] for s in span):
                rec(span|{s^v for s in span},v+1,dim+1)
    rec({0},1,0); return best[0]
for r in (2,3): print('r =',r,': largest dim of L with I + L in GL_r(F2):',run(r),'| r(r-1)/2 =',r*(r-1)//2)
