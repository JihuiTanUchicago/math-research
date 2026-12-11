# Audit run 150 (R805, R806; MILESTONE_B Sections 633, 634). Independent of r1765_c4table.py, r1766_cycles.py.
# Independent directed cycle v_0 -> ... -> v_(L-1) -> v_0: B(v_i, v_i) = v_i, B(v_i, v_(i+1)) = v_i, 0 for
# non-neighbours (L >= 4). Elements of span(C) are bitmasks. For L = 4 .. 10: rank of M_w on span(C) for every w,
# the formula of R806 (iii), the three vectors named in the proof of R806 (iii), and the row sum on C.
import itertools
def rank(vs):
    piv={}; r=0
    for v in vs:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
for L in range(4,11):
    def Bb(i,j):
        if i==j: return 1<<i
        if (i+1)%L==j: return 1<<i
        if (j+1)%L==i: return 1<<j
        return 0
    def B(x,y):
        v=0
        for i in range(L):
            if x>>i&1:
                for j in range(L):
                    if y>>j&1: v^=Bb(i,j)
        return v
    low=0; minrank=L; bad_formula=0; proofvec_fail=[]; hist={}
    for w in range(1,1<<L):
        I=[i for i in range(L) if w>>i&1]
        imgs=[B(w,1<<j) for j in range(L)]
        for j in range(L):
            f=0
            if ((j in I)+((j+1)%L in I))%2: f^=1<<j
            if (j-1)%L in I: f^=1<<((j-1)%L)
            if f!=imgs[j]: bad_formula+=1
        r=rank(imgs)
        if len(I)>=2:
            hist[(len(I),r)]=hist.get((len(I),r),0)+1
            minrank=min(minrank,r)
            if r<=2: low+=1
            # the proof's choice: a maximal cyclic run of length >= 2 (if any), vectors at j = i_s - 1, i_t, i_t + 1
            if len(I)<L:
                runs=[]
                for s in I:
                    if (s-1)%L not in I:
                        t=s
                        while (t+1)%L in I: t=(t+1)%L
                        runs.append((s,t))
                long=[(s,t) for s,t in runs if s!=t]
                if long:
                    ok=any(rank([imgs[(s-1)%L],imgs[t],imgs[(t+1)%L]])==3 for s,t in long)
                    if not ok: proofvec_fail.append(len(I))
                else:
                    i,k=I[0],I[1]
                    if rank([imgs[i],imgs[k],imgs[(i-1)%L]])!=3: proofvec_fail.append(-len(I))
    colsum=[sum(B(1<<i,1<<j)==1<<i for i in range(L))%2 for j in range(L)]
    print("L=%d: formula failures %d; points with |I| >= 2 and rank <= 2: %d; minimal rank %d; rank for |I| = L-1: %s; points where the three vectors of the proof are dependent: %d (sizes |I|: %s); row sum on C: %s"%(
        L,bad_formula,low,minrank,sorted(set(r for (n,r) in hist if n==L-1)),len(proofvec_fail),sorted(set(proofvec_fail)),colsum))
    if L==4:
        nm='abce'
        for w in range(1,16):
            I=[i for i in range(4) if w>>i&1]
            if len(I)>=2:
                arcs=[nm[i] for i in range(4) if B(1<<i,w)==1<<i]
                print("   %-8s arcs from %-6s rank %d"%('+'.join(nm[i] for i in I),','.join(arcs) or '-',rank([B(w,1<<j) for j in range(4)])))
