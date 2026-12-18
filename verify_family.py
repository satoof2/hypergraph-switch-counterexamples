"""Finite tests of the block construction in main.pdf (Python 3.9+)."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, prod


def rank(columns):
    """Sparse elimination over the rationals."""
    basis = {}
    for col in columns:
        v = {i: Fraction(x) for i, x in col.items() if x}
        while v:
            i = min(v)
            a = v[i]
            if i not in basis:
                basis[i] = {j: b/a for j, b in v.items()}
                break
            for j, b in basis[i].items():
                v[j] = v.get(j, 0) - a*b
                if not v[j]:
                    del v[j]
    return len(basis)


def build(r, m):
    k, R = r*m, 2**m
    # Keys (i,0),...,(i,3) denote C groups. Key (i,4) denotes U_i.
    z = {(0, j): 10+j for j in range(4)}
    sizes = {(0, j): R for j in range(4)}
    blocks = []
    for i in range(k):
        ell, rem = divmod(k-i-1, r)
        t, b = 2**ell, rem+1
        z[i, 4] = -1-i
        sizes[i, 4] = 4*t if b == r else t
        if b == r:
            x = y = (2*t, t)
            extra = [2*t]*(r-3)
        else:
            widths = [2*t]*(b-1) + [t]*(r-b)
            x, y = (widths[0],)*2, (widths[1],)*2
            extra = widths[2:]
        for j in range(4):
            z[i+1, j] = 2*z[i, j] - z[i, 4]
            sizes[i+1, j] = t
            cells = [(i+1, j), (i, j), (i, j), (i, 4)]
            blocks.append((cells, x, y, extra, 2**(k-i-1), (1,-1,-1,1)[j]))
    for i, t, sign in [(0, R, 1), (k, 1, -1)]:
        cells = [(i, j) for j in range(4)]
        blocks.append((cells, (t,t), (t,t), [t]*(r-3), t**r, sign))
    return z, sizes, blocks


def check(r, m):
    z, sizes, blocks = build(r, m)
    assert len(z) == len(set(z.values()))
    n = sum(sizes.values())
    delta, columns, volume = Counter(), [], 0
    for idx, (cells, x, y, extra, T, sign) in enumerate(blocks):
        n += sum(x) + sum(y) + sum(extra)
        assert len(extra) == r-3
        a, u, v, d = (z[g] for g in cells)
        assert a+d == u+v
        col = Counter()
        for p, q in product(range(2), repeat=2):
            # After matching part and block tags, test every possible Z group.
            hits = [g for g, w in z.items() if w + (0, a-v)[p] - (a, u)[q] == 0]
            g = cells[2*p+q]
            assert hits == [g]
            assert x[p]*y[q]*prod(extra)*sizes[g] == T
            c = 1 if p == q else -1
            col[g] += c
            # Every vertex in a group has the same degree in a full cell.
            groups = [(('z',g), sizes[g]), (('x',idx,p), x[p]), (('y',idx,q), y[q])]
            groups += [(('extra',idx,h), w) for h,w in enumerate(extra)]
            for label, width in groups:
                delta[label] += sign*c*(T//width)
        columns.append(col)
        volume += 2*T
    assert all(a == 0 for a in delta.values())
    assert rank(columns) == len(blocks)-1 and blocks[-1][-2] == 1
    assert volume == 10*2**(r*m)-6
    assert n == (6*r*r+16*r-12)*(2**m-1)+2*r+6
    assert 2*volume <= comb(n,r)
    return n, volume


def check_all_triples():
    """Check the complete zero set, including triples outside the three parts."""
    z, sizes, blocks = build(3, 1)
    weights = []

    def group(tag, count):
        start = len(weights)
        weights.extend([tag]*count)
        return range(start, start+count)

    colors = {g: group((-1,-1,0,w), sizes[g]) for g,w in z.items()}
    H, J = set(), set()
    for idx, (cells, x, y, _, T, sign) in enumerate(blocks, 1):
        a, u, v, _ = (z[g] for g in cells)
        X = [group((1,0,idx,s), w) for s,w in zip((0,a-v),x)]
        Y = [group((0,1,-idx,s), w) for s,w in zip((-a,-u),y)]
        for p, q in product(range(2), repeat=2):
            group_z = colors[cells[2*p+q]]
            cell = {tuple(sorted(e)) for e in product(X[p], Y[q], group_z)}
            assert len(cell) == T
            (H if (p == q) == (sign == 1) else J).update(cell)
    zero = {e for e in combinations(range(len(weights)),3)
            if all(sum(col) == 0 for col in zip(*(weights[v] for v in e)))}
    assert len(weights) == 102 and len(H) == len(J) == 74
    assert zero == H | J and H.isdisjoint(J)
    assert Counter(v for e in H for v in e) == Counter(v for e in J for v in e)
    print("102 vertices, 171700 triples, 148 zero-weight triples, 74 per side")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable the checks.")
    check_all_triples()
    for r in range(3, 9):
        print(f"r={r}  (vertices, switch size) for m=1..4:",
              [check(r, m) for m in range(1, 5)])
