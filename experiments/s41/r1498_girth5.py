import random, itertools
def girth5_graph(n,D,seed):
    random.seed(seed); adj={i:set() for i in range(n)}
    pairs=list(itertools.combinations(range(n),2)); random.shuffle(pairs)
    for u,v in pairs:
        if len(adj[u])>=D or len(adj[v])>=D: continue
        # distance between u and v must be >= 4 to avoid cycles of length <= 4
        dist={u:0}; fr=[u]
        for d in range(3):
            nf=[]
            for x in fr:
                for y in adj[x]:
                    if y not in dist: dist[y]=d+1; nf.append(y)
            fr=nf
        if v in dist: continue
        adj[u].add(v); adj[v].add(u)
    return adj
