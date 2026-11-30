import sys
exec(open('r87.py').read().split("\nif __name__=='__main__':")[0])
def with_edge(T,n): return T|{(1<<n)|(1<<(n+1))|(1<<(n+2))}, n+3
tests=[('triangle+K2 s=1',with_edge(*graph_tensor(3,C(3))),1,40),('triangle+K2 s=2',with_edge(*graph_tensor(3,C(3))),2,40),
       ('C4+K2 s=3',with_edge(*graph_tensor(4,C(4))),3,60),('C4+K2 s=2',with_edge(*graph_tensor(4,C(4))),2,120)]
for name,(T,n),s,tl in tests:
    r=solve(T,n,s,tl,name.replace(' ','_').replace('=','').replace('+','p'))
    print('%-18s %-16s verified=%s vars %d clauses %d %.1fs  %s'%(name,r[0],r[1],r[2],r[3],r[4],r[5]),flush=True)
