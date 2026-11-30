import json, time
exec(open('r92.py').read().split("\nif __name__=='__main__':")[0])
t0=time.time(); a=run_rep_b([3,5,9,17],'k0b'); print('case (b) with K1\' = K0:',{k:a[k] for k in ('cand','o0','o1','UNSAT','SAT','UNK')},'%.0fs'%(time.time()-t0))
