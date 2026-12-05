import sys
exec(open('r947_branch.py').read().split("if __name__=='__main__':")[0])
for s in ["x0 x0 x0","x0 x1 x1","x0 x0 x0 ; -x0 -x0 -x0","x0 x0 x1 ; -x0 -x0 -x0 ; -x1 -x1 x0","x0 x1 x2 ; -x0 -x1 -x1 ; x2 x2 -x0"]:
    CL=parse(s); nv=1+max(v for c in CL for v,_ in c); cells=build(nv,len(CL)); H,dims=relabel(cells)
    t=sum(2*len([1 for c in CL for v,_ in c if v==x]) for x in range(nv))
    print(s,'| cells',len(H),'tight',tight(H),'t',t,'nu_ind',nuind(H),flush=True)
