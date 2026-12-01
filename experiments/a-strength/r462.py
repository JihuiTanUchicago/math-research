# r462.py (round 462): combinatorial search for nonempty Y-group solutions B' of R075:
# B' subset T = cap_i (Z0 + c_i) \ {0}, Z0 = {0} u {-c_j}, with [c_i - c_j in B'] = [c_j - c_i in B'] for all i != j.
# Exhaustive over all k-subsets C of Z_p^* (the c_i), and over all subsets B' of T (T is small).
import sys
from itertools import combinations
p=int(sys.argv[1]); K=[int(k) for k in sys.argv[2].split(',')]
for k in K:
    found=0; maxT=0; ex=None
    for C in combinations(range(1,p),k):
        Z0={0}|{(-c)%p for c in C}
        T=set(range(1,p))
        for c in C: T&={(z+c)%p for z in Z0}
        maxT=max(maxT,len(T))
        T=sorted(T)
        for r in range(1,len(T)+1):
            for Bp in combinations(T,r):
                Bs=set(Bp); ok=True
                for i in C:
                    for j in C:
                        if i!=j and (((i-j)%p in Bs)!=((j-i)%p in Bs)): ok=False; break
                    if not ok: break
                if ok:
                    found+=1
                    if ex is None: ex=(C,Bp)
    print('p',p,'k',k,'nonempty solutions',found,'max |T|',maxT,'example',ex)
