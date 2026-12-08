# Round 1444: threshold literals of the slice construction under G(n,m) null and planted.
from mpmath import mp, mpf, binomial, log
mp.dps=30
for n in [10**3,10**6,10**12]:
    k=int(log(n)); M=binomial(n,2); p=mp.e**-2; m=int(p*M); K2=k*(k-1)//2
    on_null=1-mpf(m)/M                     # P[T_m(x_{-e})=1] = P[x_e=0] on the slice
    pe_out=mpf(m-K2)/(M-K2)                 # planted: edge outside E(K)
    shift=(pe_out-mpf(m)/M)/(mpf(m)/M)
    # certificate count of one threshold literal vs clique-certificate budget N*_k
    logcert=log(binomial(M-1,m))/log(n)
    logNstar=(log(binomial(n,k))+K2*log(p))/log(n)
    print(n,k,"P_null[lit on]=%.4f"%float(on_null),"rel.edge shift=%.2e"%float(shift),
          "log_n #certs=%.3e"%float(logcert),"log_n N*_k=%.2f"%float(logNstar))
