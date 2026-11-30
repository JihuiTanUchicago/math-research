# semi-direct: Lsp fixed (coordinate subspace), forms unknown inside it (degenerate pairings allowed).
import sys
exec(open('r87.py').read().split("\nif __name__=='__main__':")[0])
def restrict(coords,n,s):
    def extra(c,Fv,Dv,quad):
        for j in range(2*s):
            for k in range(n):
                if k not in coords: c.cl.append([-Fv(j,k)])
    return extra
T1={(1<<i)|(1<<j)|(1<<(5+k)) for k,(i,j) in enumerate([(0,1),(1,2),(2,3),(3,4),(4,0)])}
Tb=set(T1)
for m in pmul(pmul({1<<10,1<<2},{1<<11,1<<3}),{1<<12,1<<7}): Tb^={m}
if __name__=='__main__':
    tl=float(sys.argv[1])
    for name,coords in (('K*+u2 (dim 6), any pairing',[1,4,10,11,12,2]),('K* alone (dim 5), degenerate pairings',[1,4,10,11,12])):
        r=solve(Tb,13,3,tl,'semi',restrict(coords,13,3))
        print('%-40s %-16s verified=%s vars %d clauses %d %.1fs  %s'%(name,r[0],r[1],r[2],r[3],r[4],r[5]),flush=True)
