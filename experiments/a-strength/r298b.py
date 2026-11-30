import sys
exec(open('r298.py').read().split("\nif __name__=='__main__'")[0])
t0=time.time(); S=json.load(open('r273_side4.json')); L=json.load(open('r275_list.json'))['list']
passset=collections.defaultdict(set)
for i,j,c in L: passset[(i,j)].add(c)
dims=collections.Counter(); exact=0; tested=0; bad=0; done=0
for (i,j) in sorted(passset):
    g=list(S[i]['k'])+[z<<10 for z in S[j]['k']]; C,tau=parts(convert(g)); ker=fo_kernel(C); dims[len(ker)]+=1
    if len(ker)>15 or time.time()-t0>300: continue
    mine=set(); 
    for m in range(1,1<<len(ker)):
        c=0
        for b in range(len(ker)):
            if m>>b&1: c^=ker[b]
        B=Bof(c)
        if rank8(B)==8:
            tested+=1
            if second_order(C,tau,B): mine.add(c)
    done+=1
    if mine==passset[(i,j)]: exact+=1
    else: bad+=1; print('MISMATCH',i,j,len(mine),len(passset[(i,j)]),flush=True)
print('kernel dims of the 45 pairs',sorted(dims.items()),'| pairs enumerated exhaustively',done,'| exact agreement of passing sets',exact,'| mismatches',bad,'| rank-8 B tested',tested,'t=%.0f'%(time.time()-t0))
