"""Independent check of the eight-colour construction for 3-dynamic colourings of planar graphs.

For each test graph and cut: build the two auxiliary graphs of Lemma 2, test that they are planar,
four-colour each by backtracking from disjoint palettes, and test that the result is proper and
3-dynamic. Part 1: every planar graph on at most 7 vertices (networkx graph atlas) and every
maximum cut. Part 2: random planar graphs on 8..40 vertices with a locally maximal cut and random
choices of the sets S_v. A control run with palettes of three colours per side must fail somewhere.
"""
import random
import sys
from itertools import combinations

import networkx as nx


def four_colour(h, colours):
    order = sorted(h.nodes, key=lambda v: -h.degree(v))
    col = {}

    def bt(i):
        if i == len(order):
            return True
        v = order[i]
        used = {col[u] for u in h[v] if u in col}
        for c in colours:
            if c not in used:
                col[v] = c
                if bt(i + 1):
                    return True
                del col[v]
        return False

    return col if bt(0) else None


def construct(g, side, rng, k):
    opp = {v: sorted(u for u in g[v] if side[u] != side[v]) for v in g}
    S = {v: (rng.sample(opp[v], min(3, len(opp[v]))) if rng else opp[v][:3]) for v in g}
    aux = {}
    for lab in (0, 1):
        h = nx.Graph()
        h.add_nodes_from(v for v in g if side[v] == lab)
        h.add_edges_from((a, b) for a, b in g.edges if side[a] == lab and side[b] == lab)
        for y in g:
            if side[y] != lab:
                h.add_edges_from(combinations(S[y], 2))
        aux[lab] = h
    planar = all(nx.check_planarity(aux[l])[0] for l in (0, 1))
    c = {}
    for lab in (0, 1):
        pal = list(range(lab * k, lab * k + k))
        cc = four_colour(aux[lab], pal)
        if cc is None:
            return planar, None
        c.update(cc)
    return planar, c


def is_3dyn(g, c):
    for a, b in g.edges:
        if c[a] == c[b]:
            return False
    return all(len({c[u] for u in g[v]}) >= min(3, g.degree(v)) for v in g)


def cut_size(g, side):
    return sum(1 for a, b in g.edges if side[a] != side[b])


def local_max_cut(g, rng):
    side = {v: rng.randrange(2) for v in g}
    moved = True
    while moved:
        moved = False
        for v in g:
            b = sum(1 for u in g[v] if side[u] != side[v])
            if g.degree(v) - 2 * b > 0:
                side[v] ^= 1
                moved = True
    return side


def main(k=4):
    rng = random.Random(20261211)
    n_graphs = n_cuts = bad_planar = bad_col = 0
    for g in nx.graph_atlas_g()[1:]:
        if not nx.check_planarity(g)[0]:
            continue
        n_graphs += 1
        nodes = list(g)
        best, cuts = -1, []
        for mask in range(1 << (len(nodes) - 1)):
            side = {v: (mask >> i) & 1 for i, v in enumerate(nodes)}
            s = cut_size(g, side)
            if s > best:
                best, cuts = s, [side]
            elif s == best:
                cuts.append(side)
        for side in cuts:
            n_cuts += 1
            planar, c = construct(g, side, None, k)
            bad_planar += not planar
            bad_col += (c is None) or (not is_3dyn(g, c))
    print(f"atlas: planar graphs {n_graphs}, maximum cuts (up to swap) {n_cuts}, "
          f"nonplanar auxiliary {bad_planar}, failed colourings {bad_col}")
    m_ok = m_bad = mp = 0
    for t in range(400):
        n = rng.randrange(8, 41)
        g = nx.Graph()
        g.add_nodes_from(range(n))
        pairs = list(combinations(range(n), 2))
        rng.shuffle(pairs)
        for a, b in pairs:
            g.add_edge(a, b)
            if not nx.check_planarity(g)[0]:
                g.remove_edge(a, b)
        for _ in range(3):
            side = local_max_cut(g, rng)
            planar, c = construct(g, side, rng, k)
            mp += not planar
            if c is not None and is_3dyn(g, c):
                m_ok += 1
            else:
                m_bad += 1
    print(f"random maximal planar graphs 8..40 vertices: runs {m_ok + m_bad}, nonplanar auxiliary {mp}, failed {m_bad}")
    return bad_planar + bad_col + mp + m_bad


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--control":
        fails = main(k=3)
        print("CONTROL (3 colours per side) failures:", fails, "-> control", "OK" if fails > 0 else "DID NOT FAIL")
        sys.exit(0 if fails > 0 else 1)
    fails = main()
    print("RESULT", "PASS" if fails == 0 else f"FAIL {fails}")
    sys.exit(0 if fails == 0 else 1)
