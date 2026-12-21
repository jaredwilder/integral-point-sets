"""List every point of the plane at whole distance from a base triple of a heptagon, and record
which of the seven vertices each point is at whole distance from.

usage: python3 subsets.py H1   (all 35 base triples)
       python3 subsets.py H2   (four base triples; every six vertices contain at least one of them)

sift.c discards cells that cannot give an integer; everything after it is exact arithmetic.
"""
import collections
import itertools
import json
import subprocess
import sys
from fractions import Fraction as F
from math import isqrt

H1 = [[0, 22270, 22098, 16637, 9248, 8908, 8636], [22270, 0, 21488, 11397, 15138, 20698, 13746],
      [22098, 21488, 0, 10795, 14450, 13430, 20066], [16637, 11397, 10795, 0, 7395, 11135, 11049],
      [9248, 15138, 14450, 7395, 0, 5780, 5916], [8908, 20698, 13430, 11135, 5780, 0, 10744],
      [8636, 13746, 20066, 11049, 5916, 10744, 0]]
H2 = [[0, 66810, 66555, 66294, 49928, 41238, 40290], [66810, 0, 32385, 64464, 32258, 25908, 52020],
      [66555, 32385, 0, 34191, 16637, 33147, 33405], [66294, 64464, 34191, 0, 34322, 53244, 26724],
      [49928, 32258, 16637, 34322, 0, 20066, 20698], [41238, 25908, 33147, 53244, 20066, 0, 32232],
      [40290, 52020, 33405, 26724, 20698, 32232, 0]]

name = sys.argv[1]
D = {'H1': H1, 'H2': H2}[name]
TRIPLES = list(itertools.combinations(range(7), 3)) if name == 'H1' else [(2, 4, 5), (4, 5, 6), (2, 4, 6), (1, 5, 6)]
# every six vertices contain one of the triples
assert all(any(set(t) <= set(s) for t in TRIPLES) for s in itertools.combinations(range(7), 6))


def dist2(a, b):
    return (a[0] - b[0])**2 + 2002*(a[1] - b[1])**2


def place():
    d1, d2, d12 = D[0][1], D[0][2], D[1][2]
    u = d1*d1 + d2*d2 - d12*d12
    v = isqrt((4*d1*d1*d2*d2 - u*u)//2002)
    x2, z2 = F(u, 2*d1), F(v, 2*d1)
    pts = []
    for i in range(7):
        x = F(d1*d1 + D[0][i]**2 - D[1][i]**2, 2*d1)
        w = F(d2*d2 + D[0][i]**2 - D[2][i]**2, 2)
        pts.append((x, (w - x*x2)/(2002*z2)))
    return pts


P = place()
assert all(dist2(P[i], P[j]) == D[i][j]**2 for i in range(7) for j in range(7))


def whole(f):
    return f.denominator == 1 and isqrt(f.numerator)**2 == f.numerator


def base(t):
    return min(((o,) + tuple(x for x in t if x != o) for o in t), key=lambda s: D[s[0]][s[1]]*D[s[0]][s[2]])


def run(t):
    o, p, q = base(t)
    d1, d2, d12 = D[o][p], D[o][q], D[p][q]
    u = d1*d1 + d2*d2 - d12*d12
    K = 4*d1*d1*d2*d2 - u*u
    r = subprocess.run(['./sift', str(d1), str(d2), str(d12)], capture_output=True, text=True)
    cells = int(r.stderr.split()[1])
    assert cells == (2*d1 + 1)*(2*d2 + 1)
    O = P[o]
    e = (P[p][0] - O[0], P[p][1] - O[1])
    f = (P[q][0] - O[0], P[q][1] - O[1])
    det = e[0]*f[1] - e[1]*f[0]
    out = set()
    for line in r.stdout.split('\n'):
        if not line:
            continue
        k1, k2 = map(int, line.split())
        a, b = d1*d1 - k1*k1, 2*k1
        c, g = 2*d1*d1*(d2*d2 - k2*k2) - u*a, 2*d1*d1*2*k2 - u*b
        A2, H, A0 = K*(b*b - 4*d1*d1) + g*g, K*a*b + c*g, K*a*a + c*c
        if A2 == 0:
            if H == 0:
                assert A0 != 0, 'degenerate cell'
                continue
            roots = [F(-A0, 2*H)]
        else:
            disc = H*H - A2*A0
            if disc < 0:
                continue
            s = isqrt(disc)
            if s*s != disc:
                continue
            roots = [F(s - H, A2), F(-H - s, A2)]
        for T in roots:
            if T.denominator != 1 or T < 0 or T < k1 or T < k2:
                continue
            m1, m2 = F(a + b*T, 2), F(d2*d2 - k2*k2 + 2*k2*T, 2)
            X = (O[0] + (m1*f[1] - m2*e[1])/det, O[1] + (e[0]*m2 - f[0]*m1)/(2002*det))
            assert dist2(X, O) == T*T and dist2(X, P[p]) == (T - k1)**2 and dist2(X, P[q]) == (T - k2)**2
            out.add(X)
    return (o, p, q), cells, out


found, total, rows = collections.defaultdict(set), 0, []
for t in TRIPLES:
    b, cells, S = run(t)
    total += cells
    rows.append([list(b), cells, len(S)])
    for X in S:
        found[X].add(t)
    print(name, b, cells, len(S), flush=True)
hit = {X: tuple(i for i in range(7) if whole(dist2(X, P[i]))) for X in found}
missed = sum(1 for X, s in hit.items() for t in TRIPLES if set(t) <= set(s) and t not in found[X])
count = collections.Counter(len(s) for X, s in hit.items() if X not in P)
top = [[str(X[0]), str(X[1]), s, [isqrt(int(dist2(X, P[i]))) for i in s]] for X, s in hit.items() if X not in P and len(s) >= 5]
json.dump({'name': name, 'rows': rows, 'cells': total, 'missed': missed, 'vertices_found': sum(X in P for X in hit),
           'nonvertices_by_whole_distances': dict(sorted(count.items())), 'five_or_more': top}, open(name + '.json', 'w'), indent=1)
print(name, 'DONE cells', total, 'missed', missed, 'vertices', sum(X in P for X in hit), 'non-vertices', dict(sorted(count.items())), top[:10], flush=True)
