exec(open('r257.py').read().split("\nif __name__=='__main__'")[0])
import random
def ann(P):
    monos={}; enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
    ok,null,_=solve_aff([enc(pm(P,{m})) for m in qm],0); return null
def test(i,j,pairs):
    C=CR[i]+[{q<<7 for q in c} for c in CR[j]]; P=set()
    for a,b in pairs: P^=pm(C[a],C[b])
    return len(ann(P))
print('pair (3,3), pi = 01|23|45: dim Ann_2(P) =',test(3,3,[(0,1),(2,3),(4,5)]))
print('pair (3,3), pi = 03|14|25: dim Ann_2(P) =',test(3,3,[(0,3),(1,4),(2,5)]))
print('pair (0,0), pi = 03|14|25: dim Ann_2(P) =',test(0,0,[(0,3),(1,4),(2,5)]))
print('pair (0,3), pi = 01|23|45: dim Ann_2(P) =',test(0,3,[(0,1),(2,3),(4,5)]))
