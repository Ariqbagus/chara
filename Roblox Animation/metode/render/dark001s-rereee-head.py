import copy, json, os, struct
import numpy as np

BASE = os.path.expanduser("~/workspace/roblox-avatar-yt")
DARK = os.path.join(BASE, "dark001s/Dark001S-fixed.glb")
HAIR_SRC = os.path.join(BASE, "candidates/Rereeeajaaa2-fixed.glb")
OUT = os.path.join(BASE, "dark001s/Dark001S-rereee-head-no-tail.glb")

def parse(path):
    data = open(path, "rb").read()
    if data[:4] != b"glTF":
        raise ValueError(path)
    json_len = struct.unpack("<I", data[12:16])[0]
    gltf = json.loads(data[20:20 + json_len])
    off = 20 + json_len
    bin_len = struct.unpack("<I", data[off:off + 4])[0]
    buf = bytearray(data[off + 8:off + 8 + bin_len])
    return gltf, buf

def accessor_data(gltf, buf, index):
    acc = gltf["accessors"][index]
    view = gltf["bufferViews"][acc["bufferView"]]
    start = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
    dtype = {5126: np.float32, 5125: np.uint32, 5123: np.uint16, 5121: np.uint8}[acc["componentType"]]
    ncomp = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[acc["type"]]
    stride = view.get("byteStride")
    if stride and stride != np.dtype(dtype).itemsize * ncomp:
        raw = np.frombuffer(buf, dtype=np.uint8, count=stride * acc["count"], offset=start)
        raw = raw.reshape(acc["count"], stride)[:, :np.dtype(dtype).itemsize * ncomp]
        return np.frombuffer(raw.tobytes(), dtype=dtype).reshape(acc["count"], ncomp).copy()
    return np.frombuffer(buf, dtype=dtype, count=acc["count"] * ncomp, offset=start).reshape(acc["count"], ncomp).copy()

def image_bytes(gltf, buf, image_index):
    view = gltf["bufferViews"][gltf["images"][image_index]["bufferView"]]
    start = view.get("byteOffset", 0)
    return bytes(buf[start:start + view["byteLength"]])

gltf, buf = parse(DARK)
src, src_buf = parse(HAIR_SRC)

# Dark001S: prim 2+7 white hair (cat ears in prim 2), prim 4 sweater with
# tail as separate connected component, prim 8 head.
prims = gltf["meshes"][0]["primitives"]
sweater = prims[4]
pos = accessor_data(gltf, buf, sweater["attributes"]["POSITION"])
idx = accessor_data(gltf, buf, sweater["indices"]).ravel().reshape(-1, 3)

parent = list(range(len(pos)))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x
for a, b, c in idx:
    for x, y in ((a, b), (b, c)):
        x, y = find(int(x)), find(int(y))
        if x != y:
            parent[y] = x

tail_root = find(int(np.argmax(pos[:, 2])))
tail_verts = {i for i in range(len(pos)) if find(i) == tail_root}
keep_idx = np.array([tri for tri in idx if not any(int(v) in tail_verts for v in tri)], dtype=np.uint32)
print(f"tail: {len(tail_verts)} verts, removed {len(idx)-len(keep_idx)} tris, kept {len(keep_idx)}")
print("tail bbox", pos[list(tail_verts)].min(0), pos[list(tail_verts)].max(0))

def add_view(data, target=None):
    while len(buf) % 4:
        buf.append(0)
    off = len(buf)
    buf.extend(data)
    view = {"buffer": 0, "byteOffset": off, "byteLength": len(data)}
    if target:
        view["target"] = target
    gltf["bufferViews"].append(view)
    return len(gltf["bufferViews"]) - 1

def add_accessor(view, component_type, count, typ, mn=None, mx=None):
    acc = {"bufferView": view, "componentType": component_type, "count": count, "type": typ}
    if mn is not None:
        acc["min"] = [float(x) for x in mn]
        acc["max"] = [float(x) for x in mx]
    gltf["accessors"].append(acc)
    return len(gltf["accessors"]) - 1

sweater["indices"] = add_accessor(add_view(keep_idx.astype("<u4").tobytes(), 34963), 5125, keep_idx.size, "SCALAR")
# Dark001S: prim 2+7 white hair, prim 6 pink glasses, prim 8 head/face.
# All four go; prim 5 (small white neck accessory) stays with the outfit.
gltf["meshes"][0]["primitives"] = [p for i, p in enumerate(prims) if i not in (2, 6, 7, 8)]
print("primitives kept:", len(gltf["meshes"][0]["primitives"]), "of", len(prims))

# Rereeeajaaa2-fixed: prim 7 head (face texture baked opaque), prim 5 hair.
# Both avatars face -Z, so no rotation. Align head centres, scale by head
# width ratio, so the Rereee head bottom lands on Dark's neck line.
dark_head = accessor_data(gltf, buf, prims[8]["attributes"]["POSITION"]).astype(np.float64)
src_head = accessor_data(src, src_buf, src["meshes"][0]["primitives"][7]["attributes"]["POSITION"]).astype(np.float64)
dark_c = (dark_head.min(0) + dark_head.max(0)) / 2
src_c = (src_head.min(0) + src_head.max(0)) / 2
scale = float((dark_head.max(0)-dark_head.min(0))[0] / (src_head.max(0)-src_head.min(0))[0])
print("dark head centre", dark_c, "src head centre", src_c, "scale", scale)
print("dark head bbox", dark_head.min(0), dark_head.max(0))

for prim_index, name in ((7, "head-rereee"), (5, "hair-rereee")):
    prim = src["meshes"][0]["primitives"][prim_index]
    pos = accessor_data(src, src_buf, prim["attributes"]["POSITION"]).astype(np.float64)
    norm = accessor_data(src, src_buf, prim["attributes"]["NORMAL"]).astype(np.float64)
    uv = accessor_data(src, src_buf, prim["attributes"]["TEXCOORD_0"]).astype(np.float32)
    idx = accessor_data(src, src_buf, prim["indices"]).astype(np.uint32)
    pos = (pos - src_c) * scale + dark_c
    print(name, "bbox min", pos.min(0), "max", pos.max(0), "verts", len(pos))

    pos_acc = add_accessor(add_view(pos.astype("<f4").tobytes(), 34962), 5126, len(pos), "VEC3", pos.min(0), pos.max(0))
    norm_acc = add_accessor(add_view(norm.astype("<f4").tobytes(), 34962), 5126, len(norm), "VEC3")
    uv_acc = add_accessor(add_view(uv.astype("<f4").tobytes(), 34962), 5126, len(uv), "VEC2")
    idx_acc = add_accessor(add_view(idx.astype("<u4").tobytes(), 34963), 5125, idx.size, "SCALAR")

    mat = copy.deepcopy(src["materials"][prim["material"]])
    tex = src["textures"][mat["pbrMetallicRoughness"]["baseColorTexture"]["index"]]
    img = image_bytes(src, src_buf, tex["source"])
    gltf.setdefault("images", []).append({"bufferView": add_view(img), "mimeType": "image/png", "name": name})
    gltf.setdefault("textures", []).append({"source": len(gltf["images"]) - 1, "sampler": 0})
    mat["name"] = name
    mat["pbrMetallicRoughness"]["baseColorTexture"] = {"index": len(gltf["textures"]) - 1}
    gltf["materials"].append(mat)

    gltf["meshes"].append({
        "name": name,
        "primitives": [{
            "attributes": {"POSITION": pos_acc, "NORMAL": norm_acc, "TEXCOORD_0": uv_acc},
            "indices": idx_acc,
            "material": len(gltf["materials"]) - 1,
        }],
    })
    gltf["nodes"].append({"mesh": len(gltf["meshes"]) - 1, "name": name})
    gltf["scenes"][0]["nodes"].append(len(gltf["nodes"]) - 1)

gltf["buffers"][0]["byteLength"] = len(buf)

js = json.dumps(gltf).encode()
js += b" " * ((4 - len(js) % 4) % 4)
bb = bytes(buf)
bb += b"\x00" * ((4 - len(bb) % 4) % 4)
total = 12 + 8 + len(js) + 8 + len(bb)
with open(OUT, "wb") as f:
    f.write(struct.pack("<4sII", b"glTF", 2, total))
    f.write(struct.pack("<I4s", len(js), b"JSON"))
    f.write(js)
    f.write(struct.pack("<I4s", len(bb), b"BIN\x00"))
    f.write(bb)
print(OUT, total)
