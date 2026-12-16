#!/usr/bin/env python3
"""Idea 2: ARAP (as-rigid-as-possible) shape preservation on the layer cage fit.

Input : rig/denim-jacket/garment-cagefit-rereee-layer.json (idea 1 result)
Method: local-global ARAP (Sorkine & Alexa) with cotangent weights, soft
        anchors to the cage-fitted positions, seam vertices welded (392 of
        952 used verts are coincident duplicates; targets are identical).
        The cage fit enlarges the jacket ~2x in area, so rest edges are
        first aligned by one global similarity scale (s=1.35); ARAP then
        resists local stretch/shear around that size instead of fighting
        the necessary global resize. Texture "melar" = anisotropic stretch
        + non-uniform area change, measured per triangle vs the rest mesh.
Output: rig/denim-jacket/garment-cagefit-rereee-arap.json + metrics printed.
"""
import json
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from collections import defaultdict

ROOT = __file__.rsplit('/render/', 1)[0]
SCALE = 1.35        # global similarity alignment of rest garment
import os
ANCHOR = float(os.environ.get('ANCHOR','0.5'))        # soft anchor weight to cage-fitted target
ITERS = 60

g = json.load(open(f'{ROOT}/rig/denim-jacket/garment.json'))
f = json.load(open(f'{ROOT}/rig/denim-jacket/garment-cagefit-rereee-layer.json'))
Xall = np.array(g['positions']).reshape(-1, 3); Xall[:, 1] += 1.1
Tall = np.array(f['positions']).reshape(-1, 3)
F = np.array(g['indices']).reshape(-1, 3)
bones = [b['name'] for b in g['bones']]
vb = [bones[g['skinIndex'][i * 4]] for i in range(len(Xall))]

# weld coincident seam verts among those used by triangles
used = sorted(set(F.ravel().tolist()))
groups = defaultdict(list)
for i in used:
    groups[tuple(np.round(Xall[i], 5))].append(i)
node_of, nodes = {}, []
for grp in groups.values():
    for i in grp:
        node_of[i] = len(nodes)
    nodes.append(grp)
n = len(nodes)
X = np.array([Xall[grp[0]] for grp in nodes]) * SCALE
T = np.array([Tall[grp].mean(0) for grp in nodes])
Fw = np.vectorize(node_of.get)(F)
print(f'verts used {len(used)} -> welded nodes {n}, tris {len(F)}')

# cotangent weights on welded topology
rows, cols, vals = [], [], []
for a, b, c in Fw:
    for i, j, k in [(a, b, c), (b, c, a), (c, a, b)]:
        u, v = X[i] - X[k], X[j] - X[k]
        cot = np.dot(u, v) / max(np.linalg.norm(np.cross(u, v)), 1e-12)
        rows += [i, j]; cols += [j, i]; vals += [0.5 * cot] * 2
W = sp.coo_matrix((vals, (rows, cols)), shape=(n, n)).tocsr()
W.data = np.clip(W.data, -1.0, 5.0)
L = sp.diags(np.asarray(W.sum(1)).ravel()) - W
Wc = W.tocoo()
di = np.array([i for i, j in zip(Wc.row, Wc.col) if i != j])
dj = np.array([j for i, j in zip(Wc.row, Wc.col) if i != j])
dw = np.array([w for i, j, w in zip(Wc.row, Wc.col, Wc.data) if i != j])
ei = di[di < dj]; ej = dj[di < dj]; ew = dw[di < dj]
rest_dir = X[di] - X[dj]          # directed rest edges
rest_e = X[ei] - X[ej]            # undirected rest edges


node_bone = [vb[grp[0]] for grp in nodes]


def arap(wa):
    # wa scalar, or (torso, arm) pair: arms anchored tighter so sleeves
    # do not shrink into the black original sleeve underneath
    if isinstance(wa, tuple):
        wv = np.array([wa[1] if ('Arm' in b or 'Hand' in b) else wa[0]
                       for b in node_bone])
    else:
        wv = np.full(n, float(wa))
    solve = spla.factorized((L + sp.diags(wv)).tocsc())
    P = T.copy()
    for _ in range(ITERS):
        pd = P[di] - P[dj]
        S = np.zeros((n, 3, 3))
        np.add.at(S, di, dw[:, None, None] * rest_dir[:, :, None] * pd[:, None, :])
        U, _, Vt = np.linalg.svd(S)
        R = np.einsum('nji,nkj->nik', Vt, U)          # Vt^T @ U^T per node
        det = np.linalg.det(R)
        Vt[det < 0, -1] *= -1
        R = np.einsum('nji,nkj->nik', Vt, U)
        bij = 0.5 * ew[:, None] * np.einsum('nij,nj->ni', R[ei] + R[ej], rest_e)
        b = wv[:, None] * T
        np.add.at(b, ei, bij); np.add.at(b, ej, -bij)
        Pn = np.column_stack([solve(b[:, k]) for k in range(3)])
        if np.abs(Pn - P).max() < 1e-7:
            P = Pn; break
        P = Pn
    return P


def tri_singular(P):
    """Singular values of per-triangle deformation gradient vs ORIGINAL rest."""
    Xo = X / SCALE
    e1, e2 = Xo[Fw[:, 1]] - Xo[Fw[:, 0]], Xo[Fw[:, 2]] - Xo[Fw[:, 0]]
    u = e1 / np.linalg.norm(e1, axis=1, keepdims=True)
    nn = np.cross(e1, e2); nn /= np.linalg.norm(nn, axis=1, keepdims=True)
    v = np.cross(nn, u)
    Dm = np.stack([np.stack([(e1 * u).sum(1), (e2 * u).sum(1)], 1),
                   np.stack([(e1 * v).sum(1), (e2 * v).sum(1)], 1)], 1)  # (m,2,2)
    Ds = np.stack([P[Fw[:, 1]] - P[Fw[:, 0]], P[Fw[:, 2]] - P[Fw[:, 0]]], 2)  # (m,3,2)
    Fg = Ds @ np.linalg.inv(Dm)
    return np.linalg.svd(Fg, compute_uv=False)  # (m,2)


# triangle regions: arms / torso-front / torso-back (by bone + fitted z)
cent_z = T[Fw].mean(1)[:, 2]
tri_bone = [vb[F[t][0]] for t in range(len(F))]
region = np.array(['arms' if ('Arm' in b or 'Hand' in b)
                   else 'back' if z > 0.05 else 'front'
                   for b, z in zip(tri_bone, cent_z)])


def metrics(P, label):
    s = tri_singular(P)
    aniso = s[:, 0] / s[:, 1]
    area = s[:, 0] * s[:, 1]
    # log strain with global scale removed (uniform magnification != melar)
    ls = np.sqrt(np.log(s[:, 0] / SCALE) ** 2 + np.log(s[:, 1] / SCALE) ** 2)
    dev = np.linalg.norm(P - T, axis=1)
    out = {'label': label,
           'aniso_median': float(np.median(aniso)), 'aniso_p90': float(np.percentile(aniso, 90)),
           'logstrain_median': float(np.median(ls)), 'logstrain_p90': float(np.percentile(ls, 90)),
           'area_p10': float(np.percentile(area, 10)), 'area_median': float(np.median(area)),
           'area_p90': float(np.percentile(area, 90)),
           'dev_rms': float(np.sqrt((dev ** 2).mean())), 'dev_p90': float(np.percentile(dev, 90)),
           'dev_max': float(dev.max())}
    for reg in ['arms', 'back', 'front']:
        m = region == reg
        out[reg] = {'tris': int(m.sum()),
                    'aniso_median': float(np.median(aniso[m])),
                    'aniso_p90': float(np.percentile(aniso[m], 90)),
                    'logstrain_median': float(np.median(ls[m])),
                    'area_p10': float(np.percentile(area[m], 10)),
                    'area_p90': float(np.percentile(area[m], 90))}
    print(label, json.dumps({k: (round(v, 3) if isinstance(v, float) else v)
                             for k, v in out.items() if not isinstance(v, dict)}))
    for reg in ['arms', 'back', 'front']:
        print('  ', reg, {k: round(v, 3) if isinstance(v, float) else v
                          for k, v in out[reg].items()})
    return out


before = metrics(T, 'BEFORE cage-layer')
for wa in [0.5, 2.0, 5.0, (0.5, 5.0), (1.0, 5.0), (0.5, 10.0)]:
    metrics(arap(wa), f'ARAP wa={wa}')
P = arap((ANCHOR, 5.0))
after = metrics(P, f'CHOSEN wa={ANCHOR}')

# penetration: torso garment verts strictly inside body+top box (idea-1 check)
pos = Tall.copy()
for grp, p in zip(nodes, P):
    for i in grp:
        pos[i] = p
inside = tot = 0
for i in used:
    if vb[i] in ('UpperTorso', 'LowerTorso'):
        tot += 1
        x, y, z = pos[i]
        if abs(x) < 0.59 - 0.03 and -0.63 + 0.03 < z < 0.24 - 0.03:
            inside += 1
print(f'torso verts inside body box: {inside}/{tot} (before: see idea1 run)')

out = dict(f)
out['positions'] = pos.ravel().tolist()
out['cageFit'] = {'method': 'idea1 layer cage fit + ARAP local-global, cotan weights, '
                            f'seams welded, rest similarity scale 1.35, anchor torso={ANCHOR} arm=5.0',
                  'body': 'rereee-arap', 'dy': 1.1, 'weldedNodes': n}
json.dump(out, open(f'{ROOT}/rig/denim-jacket/garment-cagefit-rereee-arap.json', 'w'))
json.dump({'before': before, 'after': after, 'scale': SCALE, 'anchor': {'torso': ANCHOR, 'arm': 5.0},
           'torso_inside': [inside, tot]},
          open(f'{ROOT}/rig/denim-jacket/arap-metrics.json', 'w'), indent=1)
print('wrote rig/denim-jacket/garment-cagefit-rereee-arap.json + arap-metrics.json')
