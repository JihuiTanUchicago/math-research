"""Target-valid transports of the rank-ten three-slot shared cubic obstruction."""
from incidence import coordinate_maps
from mixed_joint import emit, slots


def supports(lam,target):
    index = {slot:i for i,slot in enumerate(slots)}
    # Keep y,z and scale w by lambda/3 so the row-zero target term survives.
    remap = lambda v: v if v<16 else 16+(v-16)*5*lam%7
    base = [(0,(5,10,12)),(0,(5,12,18)),(1,(5,12,17))]
    found = set()
    for m in coordinate_maps(lam):
        image = [(m[r],tuple(sorted(m[remap(v)] for v in q))) for r,q in base]
        if sum((r,*q) in target for r,q in image)%2 != 1:
            raise ValueError("transport failed odd-target check")
        found.add(tuple(sorted(index[r,sum(1<<v for v in q)] for r,q in image)))
    return sorted(found)


def assertions(lam,target,rho,names,index,zeros):
    rows = [{sum(1<<v for v in q[1:]) for q in target if q[0]==r} for r in range(2)]
    return [emit(cert,rows,rho,names,index,zeros) for cert in supports(lam,target)]
