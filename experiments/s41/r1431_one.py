# Round 1431: worst case of P[small] = sum_v p^(deg_H(v)) over pairs of clique terms T1, T2 inside K with
# |T1|, |T2| <= L2, |T1 cup T2| = L2 + 1 (exactly one vertex must stay uncovered), terms of size >= 3.
# deg_H(v) = |T_i| - 1 on T_i minus T_j and |T1 cup T2| - 1 ... (v in both: degree |T1| + |T2| - |T1 cap T2| - 1).
def worst(L2,p):
    best=(0,None)
    for a in range(3,L2+1):
        for b in range(3,L2+1):
            for c in range(0,min(a,b)+1):      # c = |T1 cap T2|
                if a+b-c!=L2+1: continue
                deg_both=a+b-c-1
                s=(a-c)*p**(a-1)+(b-c)*p**(b-1)+c*p**deg_both
                if s>best[0]: best=(s,(a,b,c))
    return best
print("L2 p worst P[small] (|T1|,|T2|,|cap|)  bound 3p^2 + (L2+1) p^((L2-1)/2)")
for L2 in (3,4,5,8,12,22,88,355):
    for p in (0.43,0.34,0.24,0.14):
        s,arg=worst(L2,p)
        print(L2,p,round(s,4),arg,round(3*p**2+(L2+1)*p**((L2-1)/2),4))
