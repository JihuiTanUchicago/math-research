import sys
sys.argv=['x','3']
exec(open('pat.py').read().split("if __name__=='__main__':")[0])
import itertools
for d in (2,3):
    M=list(matchings(2*d)); a=b=c=e=0; seen=set(); ex=None
    for mb,mc in itertools.product(M,M):
        if any(x//2==y//2 for x,y in mb+mc): continue
        cells=support(d,mb,mc)
        if not linear_ok(cells) or not connected(cells): continue
        if tuple(cells) in seen: continue
        seen.add(tuple(cells))
        pim=has_pim(cells,d)
        s=pattern_sat(cells,d)
        if pim: a+=1; b+= bool(s)
        else:
            c+=1; e+=bool(s)
            if s and ex is None: ex=(cells,s)
    print(d,'PIM supports',a,'with pattern',b,'| noPIM (incl nontight)',c,'with pattern',e, ex)
