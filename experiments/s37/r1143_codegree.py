"""Round 1143 (item 55): codegree statistic on structured (k-1)-partite backgrounds. Background: random subgraph of
the balanced complete (k-1)-partite graph on m vertices with density q; P adds one intra-part edge xy (which completes
k-cliques), N instead has a degree-preserving switch (no intra-part edge). Monotone statistic: max over edges of the
codegree (OR over edges of [edge AND codegree >= tau] is a poly-size monotone circuit). We report the intra-part edge's
codegree versus the maximum codegree over all inter-part edges, over several trials."""
import numpy as np, sys
rng = np.random.default_rng(1143)
def trial(m, k, q):
    parts = np.arange(m) % (k - 1); rng.shuffle(parts)
    U = rng.random((m, m)) < q; A = np.triu(U, 1); A = A | A.T
    A &= parts[:, None] != parts[None, :]
    A = A.astype(np.int32); C = A @ A  # codegrees
    inter = C[(A == 1)]
    # intra-part pair x, y (not an edge in background): codegree
    x = 0; same = np.where((parts == parts[x]) & (np.arange(m) != x))[0]; y = same[0]
    return C[x, y], inter.max(), inter.mean(), inter.std()
for (m, k, q) in [(300, 4, 0.5), (300, 6, 0.5), (600, 6, 0.5), (600, 10, 0.5), (1000, 10, 0.5), (1000, 20, 0.5), (1000, 40, 0.5)]:
    res = [trial(m, k, q) for _ in range(5)]
    wins = sum(1 for a, b, _, _ in res if a > b)
    intra = np.mean([r[0] for r in res]); mx = np.mean([r[1] for r in res]); mu = np.mean([r[2] for r in res]); sd = np.mean([r[3] for r in res])
    print(f"m={m} k={k} q={q}: intra codegree mean={intra:.1f}; inter codegree mean={mu:.1f} sd={sd:.1f} max={mx:.1f}; trials with intra > max inter: {wins}/5", flush=True)
