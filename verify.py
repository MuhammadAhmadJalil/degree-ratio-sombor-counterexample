#!/usr/bin/env python3
"""Exact rational checks of the analytical disproof; standard library only."""
import argparse
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path

FILE = Path(__file__).with_name('tree.json')
N = 2501


def construction():
    edges = [(0, i) for i in range(1, 101)]
    nxt = 101
    for b in range(1, 101):
        for _ in range(3):
            p = b
            for _ in range(8):
                edges.append((p, nxt))
                p = nxt
                nxt += 1
    assert nxt == N
    return {'order': N, 'root': 0, 'edges': [list(e) for e in edges]}


def verify(graph):
    assert graph == construction(), 'Unexpected labeled construction'
    n = graph['order']
    edges = graph['edges']
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        assert v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
    assert len(edges) == n - 1
    seen, stack = {0}, [0]
    while stack:
        u = stack.pop()
        for v in adj[u] - seen:
            seen.add(v)
            stack.append(v)
    assert len(seen) == n  # connected and n-1 edges implies tree
    degrees = [len(neighbors) for neighbors in adj]
    assert Counter(degrees) == {100: 1, 4: 100, 2: 2100, 1: 300}
    types = Counter(tuple(sorted((degrees[u], degrees[v]), reverse=True)) for u,v in edges)
    expected = {(100, 4): 100, (4, 2): 300, (2, 2): 1800, (2, 1): 300}
    assert types == expected
    bounds = {(100, 4): F(26), (4, 2): F(21, 10), (2, 2): F(3, 2), (2, 1): F(21, 10)}
    for (a,b), upper in bounds.items():
        assert upper > 0 and F(a,b)**2 + F(b,a)**2 < upper**2
    drso_upper = sum(types[t] * bounds[t] for t in types)
    q_lower = F(degrees[0])  # Rayleigh quotient at root coordinate
    assert drso_upper == 6560 and q_lower == 100
    threshold = F(1,75)
    lower = q_lower / drso_upper
    assert lower == F(5,328) > threshold

    # Universal spider proof: q <= k+2 by incidence matrix row sums;
    # DRSO >= k^2/2 + (n-1-k)*sqrt(2).
    assert F(7,5)**2 < 2
    a = F(382,5)
    constant = F(3350) - a*a/2
    assert constant == F(10788,25) > 0
    margins = []
    for k in range(2,n):
        index_lower = F(k*k,2) + F(7,5)*(n-1-k)
        margin = index_lower - 75*(k+2)
        assert margin == (F(k)-a)**2/2 + constant > 0
        margins.append((margin,k))
    margin,k = min(margins)
    print(f'Vertices: {n}; edges: {len(edges)}; connected tree: yes')
    print('Degree counts:', dict(sorted(Counter(degrees).items())))
    print('Edge types:', dict(sorted(types.items())))
    print(f'Counterexample: q >= {q_lower}, DRSO < {drso_upper}')
    print(f'Counterexample ratio > {lower} > {threshold}')
    print(f'Universal quadratic constant: {constant}')
    print(f'Center degrees checked: {len(margins)} (2 through {n-1})')
    print(f'Minimum rational spider margin: {margin} (k={k})')
    print(f'Every spider ratio < {threshold}')
    print('All exact checks passed.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-tree', action='store_true', help='regenerate tree.json')
    args = parser.parse_args()
    if args.write_tree:
        FILE.write_text(json.dumps(construction(), separators=(',', ':')) + '\n', encoding='utf-8')
    verify(json.loads(FILE.read_text(encoding='utf-8')))


if __name__ == '__main__':
    main()
