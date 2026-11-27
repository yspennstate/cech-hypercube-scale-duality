"""Integral chains for N(Q4,4), indexed by ordered cube vertices."""
from collections import Counter, deque
from functools import lru_cache
from itertools import combinations


def boundary(face):
    sign = 1
    bits = face
    while bits:
        bit = bits & -bits
        yield face ^ bit, sign
        sign = -sign
        bits ^= bit


def facets():
    return [sum(1 << x for x in range(16) if bin(x ^ c).count("1") <= 2)
            for c in range(16)]


def det(matrix):
    # Fraction-free elimination, with row pivoting.
    a = [row[:] for row in matrix]
    previous, sign = 1, 1
    for i in range(len(a) - 1):
        j = next((j for j in range(i, len(a)) if a[j][i]), None)
        if j is None:
            return 0
        if j != i:
            a[i], a[j] = a[j], a[i]
            sign = -sign
        for j in range(i+1, len(a)):
            for k in range(i+1, len(a)):
                numerator = a[i][i]*a[j][k] - a[j][i]*a[i][k]
                assert numerator % previous == 0
                a[j][k] = numerator // previous
        previous = a[i][i]
    return sign * a[-1][-1]


def main():
    all_faces = set()
    for generator in facets():
        face = generator
        while face:
            all_faces.add(face)
            face = (face - 1) & generator
    remaining = all_faces.copy()
    up, upper = {}, set()
    for v in range(16):
        bit = 1 << v
        lower = [f for f in remaining if not f & bit and (f | bit) in remaining]
        for f in lower:
            g = f | bit
            up[f] = g
            upper.add(g)
            remaining.remove(f)
            remaining.remove(g)
    print("Nonempty faces:", len(all_faces))
    print("Critical cells (dimension, count):", sorted(Counter(bin(f).count("1")-1 for f in remaining).items()))

    def outgoing(face):
        for facet, _ in boundary(face):
            if facet and up.get(facet) != face:
                yield facet
        if face in up:
            yield up[face]

    indegree = dict.fromkeys(all_faces, 0)
    for face in all_faces:
        for neighbor in outgoing(face):
            indegree[neighbor] += 1
    ready = deque(face for face, degree in indegree.items() if degree == 0)
    visited = 0
    while ready:
        face = ready.popleft()
        visited += 1
        for neighbor in outgoing(face):
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                ready.append(neighbor)
    assert visited == len(all_faces)
    assert Counter(bin(f).count("1")-1 for f in remaining) == {0:1,4:1,6:10}
    print("Faces in topological ordering of the directed matching:",visited)

    critical = sorted(f for f in remaining if bin(f).count("1") == 7)
    assert len(critical) == 10
    @lru_cache(None)
    def projection(f):
        if f in upper:
            return (0,) * len(critical)
        if f in remaining:
            return tuple(int(c == f) for c in critical)
        g = up[f]
        terms = dict(boundary(g))
        pivot = terms.pop(f)
        out = [0] * len(critical)
        for other, incidence in terms.items():
            for j, value in enumerate(projection(other)):
                out[j] -= pivot * incidence * value
        return tuple(out)

    # Cover all 6-cells, including those outside the cycles subsequently used.
    for f in all_faces:
        if bin(f).count("1") == 7:
            projection(f)
    for f in all_faces:
        if bin(f).count("1") == 8:
            assert not any(sum(s*projection(t)[j] for t,s in boundary(f))
                           for j in range(10))

    rows = []
    masks = []
    for sites in combinations(range(16), 8):
        f = sum(1 << v for v in sites)
        if f not in all_faces and all(t in all_faces for t,_ in boundary(f)):
            rows.append([sum(s*projection(t)[j] for t,s in boundary(f)) for j in range(10)])
            masks.append(f)
    print("Eight-vertex minimal nonfaces:", len(masks))
    # Greedy independent rows modulo two; verify their integer determinant.
    pivots = {}
    chosen = []
    for i, row in enumerate(rows):
        m = sum((x % 2) << j for j,x in enumerate(row))
        while m:
            bit = m.bit_length() - 1
            if bit not in pivots:
                pivots[bit] = m
                chosen.append(i)
                break
            m ^= pivots[bit]
    print("Rank of embedded boundary-sphere cycles modulo two:", len(chosen))
    assert len(masks) == len(chosen) == 10
    value = det([rows[i] for i in chosen])
    assert abs(value) == 1
    print("Selected support masks:", [masks[i] for i in chosen])
    print("Integral determinant:", value)
    print("Rows:", [rows[i] for i in chosen])


if __name__ == "__main__":
    main()
