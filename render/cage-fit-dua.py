#!/usr/bin/env python3
"""Cage auto-fit proof: same denim jacket, two different bodies.

Same method as cage-fit.py (triangle-frame cage deformation, reference cage
-> target body surface, normal offset = garment thickness preserved).
Only the TARGET CAGE changes: tall CHAYANUII vs chibi body (shorter, wider
torso, shorter thicker arms). Garment is refit from the reference cage each
time, never scaled from the other fit.
"""
import json, math, struct, statistics
import numpy as np

ROOT = __file__.rsplit('/render/', 1)[0]
DY = 1.1

def read_cage(name):
    b = open(f'{ROOT}/rig/denim-jacket/{name}.mesh', 'rb').read()
    cb, vs, fs, nv, nf = struct.unpack_from('<HBBII', b, 13)
    off = 13 + cb
    verts = [struct.unpack_from('<8f', b, off + i * vs) for i in range(nv)]
    foff = off + nv * vs
    faces = [struct.unpack_from('<3I', b, foff + i * fs) for i in range(nf)]
    return verts, faces

def superellipse(a, b, A, B, p=4.0):
    r = math.hypot(a, b)
    if r < 1e-9:
        return 0.0, 0.0
    ca, cb = a / r, b / r
    rt = 1.0 / ((abs(ca) / A) ** p + (abs(cb) / B) ** p) ** (1.0 / p)
    s = rt * r
    return ca * s, cb * s

# chibi body transform shared with render page: feet stay, height x0.58, width x1.22
def chibi_y(y): return -3.07 + (y + 3.07) * 0.58

BODIES = {
    'tall':  dict(torsoA=0.68, torsoB=0.48, torsoY0=-0.02, torsoYH=1.72,
                  armX=0.985, armY0=1.56, armLen=2.02, armA=0.42, armB=0.54,
                  torsoBox=(0.63, -0.68, 0.18)),
    'chibi': dict(torsoA=0.68*1.22, torsoB=0.48*1.12,
                  torsoY0=chibi_y(-0.02), torsoYH=1.72*0.58,
                  armX=0.985*1.22, armY0=chibi_y(1.56), armLen=2.02*0.58,
                  armA=0.42*1.22, armB=0.54*1.12,
                  torsoBox=(0.63*1.22, -0.25-0.43*1.12, -0.25+0.43*1.12)),
}

def make_targets(P):
    def target_torso(p):
        x, y, z = p[:3]
        xn, zn = x / 0.51, z / 0.35
        xo, zo = superellipse(xn, zn, P['torsoA'], P['torsoB'])
        yn = (y - 0.49) / 1.47
        return (xo, P['torsoY0'] + yn * P['torsoYH'], -0.25 + zo)
    def target_arm(p, side):
        S = (side * 0.58, 1.58, 0.06); W = (side * 1.46, 0.12, -0.06)
        d = [W[i] - S[i] for i in range(3)]
        dl = math.sqrt(sum(v * v for v in d)); d = [v / dl for v in d]
        rel = [p[i] - S[i] for i in range(3)]
        t = max(0.0, min(1.0, sum(rel[i] * d[i] for i in range(3)) / dl))
        axis = [S[i] + d[i] * dl * t for i in range(3)]
        r = [p[i] - axis[i] for i in range(3)]
        eo = [-d[1], d[0], 0.0]
        if eo[0] * side < 0: eo = [-eo[0], -eo[1], 0.0]
        el = math.hypot(eo[0], eo[1]); eo = [eo[0] / el, eo[1] / el, 0.0]
        ef = [d[1] * eo[2] - d[2] * eo[1], d[2] * eo[0] - d[0] * eo[2],
              d[0] * eo[1] - d[1] * eo[0]]
        if ef[2] > 0: ef = [-v for v in ef]
        a = sum(r[i] * eo[i] for i in range(3)) / 0.12
        b = sum(r[i] * ef[i] for i in range(3)) / 0.15
        rr = math.hypot(a, b)
        if rr > 1.1: a, b = a * 1.1 / rr, b * 1.1 / rr
        xo, zo = superellipse(a, b, P['armA'], P['armB'])
        return (side * P['armX'] + side * xo, P['armY0'] - t * P['armLen'], -0.25 - zo)
    return target_torso, target_arm

ref, ref_faces = read_cage('reference-cage')
g = json.load(open(f'{ROOT}/rig/denim-jacket/garment.json'))
pos = g['positions']; n = len(pos) // 3

for name, P in BODIES.items():
    target_torso, target_arm = make_targets(P)
    cage, cage_index = [], {}
    for vi, p in enumerate(ref):
        if p[7] >= -2.0:
            continue
        u = p[6]
        if 3.0 <= u <= 4.0: tgt = target_torso(p)
        elif u < 3.0: tgt = target_arm(p, +1)
        else: tgt = target_arm(p, -1)
        cage_index[vi] = len(cage)
        cage.append((p[:3], tgt))
    R = np.array([c[0] for c in cage]); T = np.array([c[1] for c in cage])
    tris = [(cage_index[a], cage_index[b], cage_index[c])
            for a, b, c in ref_faces
            if a in cage_index and b in cage_index and c in cage_index]
    A = R[[t[0] for t in tris]]; B = R[[t[1] for t in tris]]; C = R[[t[2] for t in tris]]
    AB = B - A; AC = C - A
    cage_u = [None] * len(cage)
    for vi, ci in cage_index.items(): cage_u[ci] = ref[vi][6]
    def tri_region(t):
        us = [cage_u[k] for k in t]
        if all(3.0 <= u <= 4.0 for u in us): return 'torso'
        if sum(us) / 3 < 3.0: return 'right'
        if sum(us) / 3 > 4.0: return 'left'
        return 'torso'
    regions = {}
    for ti, t in enumerate(tris): regions.setdefault(tri_region(t), []).append(ti)
    def closest_tri(p, region='torso'):
        sel = np.array(regions[region])
        AA, BB, CC = A[sel], B[sel], C[sel]
        ABs, ACs = AB[sel], AC[sel]
        AP = p - AA
        d1 = (ABs * AP).sum(1); d2 = (ACs * AP).sum(1)
        BP = p - BB; d3 = (ABs * BP).sum(1); d4 = (ACs * BP).sum(1)
        CP = p - CC; d5 = (ABs * CP).sum(1); d6 = (ACs * CP).sum(1)
        vc = d1 * d4 - d3 * d2; vb = d5 * d2 - d1 * d6; va = d3 * d6 - d5 * d4
        denom = 1.0 / (va + vb + vc)
        v = np.clip(vb * denom, 0, 1); w = np.clip(vc * denom, 0, 1 - v)
        q = AA + ABs * v[:, None] + ACs * w[:, None]
        dist = ((q - p) ** 2).sum(1)
        i = int(np.argmin(dist))
        return int(sel[i]), q[i], float(np.sqrt(dist[i]))
    fitted = [0.0] * (n * 3); near_d = []
    for i in range(n):
        p = np.array([pos[i*3], pos[i*3+1] + DY, pos[i*3+2]])
        bone = g['bones'][g['skinIndex'][i*4]]['name']
        region = 'right' if bone.startswith('Right') else 'left' if bone.startswith('Left') else 'torso'
        ti, q, dist = closest_tri(p, region)
        a, b, c = tris[ti]
        def frame(Pts):
            e1 = Pts[1] - Pts[0]; e1 = e1 / np.linalg.norm(e1)
            nn = np.cross(Pts[1] - Pts[0], Pts[2] - Pts[0]); nn = nn / np.linalg.norm(nn)
            e2 = np.cross(nn, e1)
            return e1, e2, nn
        e1, e2, nn = frame(R[[a, b, c]])
        f1, f2, fn = frame(T[[a, b, c]])
        if np.dot(fn, nn) < 0: fn = -fn; f2 = -f2
        off = p - q
        M = np.column_stack([R[b] - R[a], R[c] - R[a]])
        bary = np.linalg.lstsq(M, q - R[a], rcond=None)[0]
        qt = T[a] + (T[b] - T[a]) * bary[0] + (T[c] - T[a]) * bary[1]
        area_r = np.linalg.norm(np.cross(R[b]-R[a], R[c]-R[a]))
        area_t = np.linalg.norm(np.cross(T[b]-T[a], T[c]-T[a]))
        ts = math.sqrt(area_t / max(area_r, 1e-9))
        qq = qt + f1 * (off @ e1) * ts + f2 * (off @ e2) * ts + fn * (off @ nn)
        fitted[i*3:i*3+3] = qq.tolist()
        near_d.append(dist)
    xs, ys, zs = fitted[0::3], fitted[1::3], fitted[2::3]
    # penetration check: torso-region garment verts strictly inside torso box
    bx, bz0, bz1 = P['torsoBox']
    inside = 0; torso_n = 0
    for i in range(n):
        bone = g['bones'][g['skinIndex'][i*4]]['name']
        if bone in ('UpperTorso', 'LowerTorso'):
            torso_n += 1
            x, y, z = fitted[i*3:i*3+3]
            if abs(x) < bx - 0.03 and bz0 + 0.03 < z < bz1 - 0.03:
                inside += 1
    print(name, 'cageVerts', len(cage), 'tris', len(tris),
          'x', round(min(xs),2), round(max(xs),2),
          'y', round(min(ys),2), round(max(ys),2),
          'z', round(min(zs),2), round(max(zs),2),
          'garment-cage dist median', round(statistics.median(near_d),3),
          'torso verts inside body box', f'{inside}/{torso_n}')
    out = dict(g); out['positions'] = fitted
    out['cageFit'] = {'method': 'reference cage -> target body surface, triangle-frame cage deformation',
                      'body': name, 'dy': DY, 'cageVerts': len(cage)}
    json.dump(out, open(f'{ROOT}/rig/denim-jacket/garment-cagefit-{name}.json', 'w'))
    print('wrote', f'rig/denim-jacket/garment-cagefit-{name}.json')
