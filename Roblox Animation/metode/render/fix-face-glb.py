# Bake Rereeeajaaa2 face decal over white into the GLB itself.
# Original face texture (image 6, Tex1) is a transparent decal: saturated pink
# RGB with very low alpha (median 11/255 on pink). Renderers that ignore alpha
# show solid pink "panda" eyes. Compositing over white (as Roblox displays it)
# and storing an opaque RGB texture makes every renderer show soft gradient
# eyes/blush with no custom code.
import struct, json, io, sys
from PIL import Image

SRC = "/home/hatch/workspace/roblox-avatar-yt/candidates/3-blackhair-widepants-Rereeeajaaa2.glb"
DST = "/home/hatch/workspace/roblox-avatar-yt/candidates/Rereeeajaaa2-fixed.glb"
FACE_IMAGE = 6   # Tex1, used by material 7 (Player1Mtl, primitive 7 = head)
FACE_MATERIAL = 7

d = open(SRC, 'rb').read()
off = 12; gltf = None; binchunk = None
while off < len(d):
    cl, ct = struct.unpack('<II', d[off:off+8])
    if ct == 0x4E4F534A: gltf = json.loads(d[off+8:off+8+cl])
    if ct == 0x004E4942: binchunk = d[off+8:off+8+cl]
    off += 8 + cl

# extract bufferView payloads in order
payloads = []
for bv in gltf['bufferViews']:
    o = bv.get('byteOffset', 0)
    payloads.append(bytearray(binchunk[o:o+bv['byteLength']]))

# composite face texture over white -> opaque RGB
face = Image.open(io.BytesIO(bytes(payloads[gltf['images'][FACE_IMAGE]['bufferView']]))).convert('RGBA')
bg = Image.new('RGBA', face.size, (255, 255, 255, 255))
baked = Image.alpha_composite(bg, face).convert('RGB')
buf = io.BytesIO(); baked.save(buf, 'PNG', optimize=True)
payloads[gltf['images'][FACE_IMAGE]['bufferView']] = bytearray(buf.getvalue())
gltf['images'][FACE_IMAGE]['name'] = 'Rereeeajaaa2_Tex1_baked_opaque.png'

# explicit opaque material; baseColor texture is sRGB by glTF spec
mat = gltf['materials'][FACE_MATERIAL]
mat['alphaMode'] = 'OPAQUE'
mat.pop('alphaCutoff', None)
mat['pbrMetallicRoughness']['metallicFactor'] = 0.0
mat['pbrMetallicRoughness']['roughnessFactor'] = 0.9
mat['pbrMetallicRoughness']['baseColorFactor'] = [1, 1, 1, 1]

# rebuild binary chunk with 4-byte alignment, updating offsets
out = bytearray()
for i, p in enumerate(payloads):
    while len(out) % 4: out.append(0)
    gltf['bufferViews'][i]['byteOffset'] = len(out)
    gltf['bufferViews'][i]['byteLength'] = len(p)
    out += p
while len(out) % 4: out.append(0)
gltf['buffers'][0]['byteLength'] = len(out)

js = json.dumps(gltf, separators=(',', ':')).encode()
while len(js) % 4: js += b' '
total = 12 + 8 + len(js) + 8 + len(out)
with open(DST, 'wb') as f:
    f.write(struct.pack('<III', 0x46546C67, 2, total))
    f.write(struct.pack('<II', len(js), 0x4E4F534A)); f.write(js)
    f.write(struct.pack('<II', len(out), 0x004E4942)); f.write(out)
print(DST, total, 'bytes; baked face PNG', len(buf.getvalue()), 'bytes (was', 197855, ')')
