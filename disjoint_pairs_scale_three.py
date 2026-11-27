# Scale three: for nonparallel disjoint edge pairs, the common vertices of their generating
# simplices N1[v]uN1[w] vary in at most three coordinates (so the pair's intersection lies in a coordinate 3-face).
import sys
for n in (4, 5, 6):
    edges = [(v, v ^ (1 << i), i) for v in range(1 << n) for i in range(n) if not v >> i & 1]
    def gen(v, w):
        return {v, w} | {v ^ (1 << j) for j in range(n)} | {w ^ (1 << j) for j in range(n)}
    G = {(v, w): gen(v, w) for v, w, _ in edges}
    worst, pairs = 0, 0
    for a in range(len(edges)):
        v, w, i = edges[a]
        for b in range(a + 1, len(edges)):
            x, y, j = edges[b]
            if i == j or {v, w} & {x, y}:
                continue
            S = G[(v, w)] & G[(x, y)]
            pairs += 1
            if S:
                o = 0
                for s in S:
                    o |= s ^ min(S)
                worst = max(worst, bin(o).count("1"))
    print(n, "nonparallel disjoint pairs", pairs, "max varying coords of intersection", worst)
    sys.stdout.flush()
