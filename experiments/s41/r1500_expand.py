"""Round 1500: check of the small-q expansion of the one-step recursion margin at j = 1:
   F_1^e(t) = c^e(1,0) + c^e(1,1) t + c^e(1,2) t^2 + ..., predicted c^e(1,0) = c^e(1,1) = 0 and
   c^e(1,2) = |E(A)| - 1 - |E(B_e)| with B_e the Schur complement graph at pivot e; for girth >= 5 also
   |E(B_e)| = |E| - d_u - d_v + 1 + (d_u - 1)(d_v - 1), i.e. c^e(1,2) = 1 - (d_u - 2)(d_v - 2).
   Reads the coefficient dump of r1499_wcert.c (DUMP=file) and the graph list."""
import sys, io, contextlib
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import schur
dump=open(sys.argv[1]).read().split('\n'); graphs=[l for l in open(sys.argv[2]).read().split('\n') if l.strip()]
targets=[int(x) for x in sys.argv[3].split(',')]
i=0; gi=0
while i<len(dump):
    if not dump[i].startswith('GRAPH'): i+=1; continue
    N,R,ne=map(int,dump[i].split()[1:]); i+=1
    es=[tuple(map(int,x.split('-'))) for x in graphs[targets[gi]-1].split()]
    a=[0]*N
    for u,v in es: a[u]|=1<<v; a[v]|=1<<u
    deg=[bin(x).count('1') for x in a]; nE=len(es); ok=0; okg=0; vals={}
    for e in range(ne):
        _,u,v,key=dump[i].split(); u=int(u); v=int(v); i+=1
        c1=list(map(int,dump[i].split())); i+=R
        b,_=schur(a,u,v); EB=sum(bin(x).count('1') for x in b)//2
        pred=nE-1-EB; predg=1-(deg[u]-2)*(deg[v]-2)
        ok+= (c1[0]==0 and c1[1]==0 and c1[2]==pred); okg+= (pred==predg)
        vals[pred]=vals.get(pred,0)+1
    print("graph line %d: edges %d; pivots matching c(1,0)=c(1,1)=0, c(1,2)=|E|-1-|E(B)|: %d/%d; girth-5 formula matches: %d/%d; distribution of c(1,2) over pivots: %s"%(targets[gi],nE,ok,ne,okg,ne,dict(sorted(vals.items()))))
    gi+=1
