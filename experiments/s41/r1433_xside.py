# Round 1433: X-side probability of an inside-K first discarded union, worst case |E(H)| = C(L2-2,2) + 3
# (clique of size L2 - 2 plus a disjoint triangle): log10 p^|E(H)| at threshold density, k = ln n, L2 = k/2.
from math import comb
for bits,k,lp in [(64,44,-0.839),(256,177,-0.855),(1024,710,-0.863)]:
    L2=k//2; e=comb(L2-2,2)+3
    print(bits,k,L2,e,round(e*lp,1))
