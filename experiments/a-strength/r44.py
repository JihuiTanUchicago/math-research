# Round 44. (a) Theorem D test: E(sum_{i<=s} A_i B_i) has no component of degree > 4s.
# (b) probe: strength decompositions of padded R_G for triangle, K4, C5.
import random, itertools, time, sys
def pmul(P,Q):
    out=set()
    for m in P:
        for q in Q:
            if m&q==0: out^={m|q}
    return out
def E(Q):
    out={0}
    for m in Q: out=out^pmul(out,{m})
    return out
rng=random.Random(1)
def rq(N,p=0.5): return {(1<<i)|(1<<j) for i,j in itertools.combinations(range(N),2) if rng.random()<p}
bad=0
for N,s in [(10,1),(12,1),(12,2),(13,2),(14,2)]:
    for _ in range(3):
        Q=set()
        for i in range(s): Q^=pmul(rq(N),rq(N))
        top=max(bin(m).count('1') for m in E(Q))
        if top>4*s: bad+=1
print('Theorem D violations',bad,'/ 15',flush=True)
# gamma_q for disjoint monomials
Q={0b1111,0b11110000,0b111100000000}; print('3 disjoint monomials: top degree of E =',max(bin(m).count('1') for m in E(Q)),'=> strength >= 3')
if len(sys.argv)>1:
    from r35 import decompose3
    from r39b import decompose_lowrank
    def RG(n,edges,pad):
        a=n; R=set()
        for k,(i,j) in enumerate(edges): R^={(1<<i)|(1<<j)|(1<<a)|(1<<(n+1+k))}
        return R,n+1+len(edges)+pad
    for name,n,Ed,s in [('triangle',3,[(0,1),(1,2),(0,2)],1),('K4',4,list(itertools.combinations(range(4),2)),2),('C5',5,[(0,1),(1,2),(2,3),(3,4),(0,4)],2)]:
        R,N=RG(n,Ed,max(0,4*s+6-(n+1+len(Ed))))
        t0=time.time(); r1=None; r2=None
        try: r1=decompose3(R,N,s,random.Random(7))[0]
        except Exception as e: r1='err '+str(e)[:40]
        try: r2=decompose_lowrank(R,N,s,random.Random(7))
        except Exception as e: r2='err '+str(e)[:40]
        print(name,'N',N,'s',s,'generic:',r1 is not None and not isinstance(r1,str),'lowrank:',(r2 is not None and not isinstance(r2,str) and (r2[0] is not None if isinstance(r2,tuple) else True)),'%.0fs'%(time.time()-t0),flush=True)
