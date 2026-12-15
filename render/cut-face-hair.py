import struct, json, collections, os

CT = {5120:'b',5121:'B',5122:'h',5123:'H',5125:'I',5126:'f'}
NC = {'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}

# Face is a separate welded component whose UVs lie entirely inside the
# face-decal rectangle of the texture atlas (verified visually from texture).
JOBS = [
    ("cewek-hair/1-justabaddie_261-hair.glb",
     "cewek-hair/1-justabaddie_261-hair-fixed.glb",
     lambda u, v: u > 0.72 and v < 0.20),
    ("cewek-hair/7-Damia_bluewhite-hair.glb",
     "cewek-hair/7-Damia_bluewhite-hair-fixed.glb",
     lambda u, v: u < 0.37 and v > 0.66),
]

def load(path):
    d = open(path, 'rb').read(); off = 12; g = b = None
    while off < len(d):
        cl, ct = struct.unpack('<II', d[off:off+8])
        if ct == 0x4E4F534A: g = json.loads(d[off+8:off+8+cl])
        if ct == 0x004E4942: b = d[off+8:off+8+cl]
        off += 8 + cl
    return g, b

def acc(g, b, i):
    a = g['accessors'][i]; bv = g['bufferViews'][a['bufferView']]
    o = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
    n = NC[a['type']]; fmt = '<' + CT[a['componentType']] * n
    sz = struct.calcsize(fmt); stride = bv.get('byteStride', sz)
    return [struct.unpack_from(fmt, b, o + j*stride) for j in range(a['count'])]

for src, dst, in_face_rect in JOBS:
    g, b = load(src)
    p = g['meshes'][0]['primitives'][0]
    pos = acc(g, b, p['attributes']['POSITION'])
    uv = acc(g, b, p['attributes']['TEXCOORD_0'])
    idx = [x[0] for x in acc(g, b, p['indices'])]
    tris = [idx[i:i+3] for i in range(0, len(idx), 3)]

    # Welded connected components (by rounded position).
    parent = list(range(len(tris)))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(a, c):
        a, c = find(a), find(c)
        if a != c: parent[a] = c
    seen = {}
    for ti, t in enumerate(tris):
        for vi in t:
            k = tuple(round(x, 4) for x in pos[vi])
            if k in seen: union(ti, seen[k])
            else: seen[k] = ti
    comp = collections.defaultdict(list)
    for ti in range(len(tris)): comp[find(ti)].append(ti)

    # Remove components whose every UV lies in the face rectangle.
    removed = []
    for c in comp.values():
        if all(in_face_rect(uv[i][0], uv[i][1]) for ti in c for i in tris[ti]):
            removed.extend(c)
    removed_set = set(removed)
    kept = [t for ti, t in enumerate(tris) if ti not in removed_set]
    print(src, 'tris', len(tris), 'removed', len(removed), 'kept', len(kept))
    assert removed, 'no face component found'

    # Rebuild GLB: same JSON/binary, indices accessor replaced with kept tris.
    # Append new index data at end of binary chunk, add bufferView+accessor.
    new_idx = [i for t in kept for i in t]
    fmt = '<%dI' % len(new_idx)
    idx_bytes = struct.pack(fmt, *new_idx)
    bin_out = bytearray(b)
    while len(bin_out) % 4: bin_out.append(0)
    bv_index = len(g['bufferViews'])
    g['bufferViews'].append({'buffer': 0, 'byteOffset': len(bin_out),
                              'byteLength': len(idx_bytes), 'target': 34963})
    bin_out += idx_bytes
    acc_index = len(g['accessors'])
    g['accessors'].append({'bufferView': bv_index, 'componentType': 5125,
                            'count': len(new_idx), 'type': 'SCALAR',
                            'min': [min(new_idx)], 'max': [max(new_idx)]})
    p['indices'] = acc_index
    g['buffers'][0]['byteLength'] = len(bin_out)
    js = json.dumps(g, separators=(',', ':')).encode()
    while len(js) % 4: js += b' '
    total = 12 + 8 + len(js) + 8 + len(bin_out)
    with open(dst, 'wb') as f:
        f.write(struct.pack('<III', 0x46546C67, 2, total))
        f.write(struct.pack('<II', len(js), 0x4E4F534A)); f.write(js)
        f.write(struct.pack('<II', len(bin_out), 0x004E4942)); f.write(bin_out)
    print(' ->', dst, os.path.getsize(dst))
