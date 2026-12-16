import copy,json,os,struct
import numpy as np
BASE=os.path.expanduser("~/workspace/roblox-avatar-yt/Roblox Animation")
OUTDIR=f"{BASE}/avatar/cewek/fit-head-hair"
bodies={
 "rereee":(f"{BASE}/avatar/cewek/candidates/Rereeeajaaa2-fixed.glb",[5,6,7],7), # keep prim6 neck
 "valent57":(f"{BASE}/avatar/cewek/verara-pilihan/57-Valent1neAngel/Valent1neAngel-fixed.glb",[2,3,4,5],5),
}
heads={
 "03-moon":f"{BASE}/kepala-dan-rambut/cewek/katalog-head-hair/03-moon-clips/03-moon-clips-fixed.glb",
 "10-wavy":f"{BASE}/kepala-dan-rambut/cewek/katalog-head-hair/10-wavy-half-up-pigtails/10-wavy-half-up-pigtails-fixed.glb",
}
def parse(p):
 d=open(p,'rb').read(); jl=struct.unpack("<I",d[12:16])[0]; g=json.loads(d[20:20+jl]); off=20+jl; bl=struct.unpack("<I",d[off:off+4])[0]; return g,bytearray(d[off+8:off+8+bl])
def acc(g,b,i):
 a=g["accessors"][i]; v=g["bufferViews"][a["bufferView"]]; s=v.get("byteOffset",0)+a.get("byteOffset",0)
 dt={5126:np.float32,5125:np.uint32,5123:np.uint16,5121:np.uint8}[a["componentType"]]; nc={"SCALAR":1,"VEC2":2,"VEC3":3,"VEC4":4}[a["type"]]
 stride=v.get("byteStride")
 if stride and stride!=np.dtype(dt).itemsize*nc:
  raw=np.frombuffer(b,dtype=np.uint8,count=stride*a["count"],offset=s).reshape(a["count"],stride)[:,:np.dtype(dt).itemsize*nc]
  return np.frombuffer(raw.tobytes(),dtype=dt).reshape(a["count"],nc).copy()
 return np.frombuffer(b,dtype=dt,count=a["count"]*nc,offset=s).reshape(a["count"],nc).copy()
def img(g,b,i):
 v=g["bufferViews"][g["images"][i]["bufferView"]]; s=v.get("byteOffset",0); return bytes(b[s:s+v["byteLength"]])

for bname,(bpath,remove,headprim) in bodies.items():
 for hname,hpath in heads.items():
  g,buf=parse(bpath); src,sbuf=parse(hpath)
  prims=g["meshes"][0]["primitives"]
  oldhead=acc(g,buf,prims[headprim]["attributes"]["POSITION"]).astype(float)
  oldc=(oldhead.min(0)+oldhead.max(0))/2
  g["meshes"][0]["primitives"]=[p for i,p in enumerate(prims) if i not in remove]
  def add_view(data,target=None):
   while len(buf)%4: buf.append(0)
   off=len(buf); buf.extend(data); view={"buffer":0,"byteOffset":off,"byteLength":len(data)}
   if target: view["target"]=target
   g["bufferViews"].append(view); return len(g["bufferViews"])-1
  def add_acc(view,ct,count,typ,mn=None,mx=None):
   a={"bufferView":view,"componentType":ct,"count":count,"type":typ}
   if mn is not None: a["min"]=[float(x) for x in mn]; a["max"]=[float(x) for x in mx]
   g["accessors"].append(a); return len(g["accessors"])-1
  prim=src["meshes"][0]["primitives"][0]
  pos=acc(src,sbuf,prim["attributes"]["POSITION"]).astype(float)
  norm=acc(src,sbuf,prim["attributes"]["NORMAL"]).astype(float)
  uv=acc(src,sbuf,prim["attributes"]["TEXCOORD_0"]).astype(np.float32)
  idx=acc(src,sbuf,prim["indices"]).astype(np.uint32)
  # rotate -90 Y: (x,y,z)->(-z,y,x); face -X -> -Z
  pos=np.column_stack([-pos[:,2],pos[:,1],pos[:,0]])
  norm=np.column_stack([-norm[:,2],norm[:,1],norm[:,0]])
  # scale so rotated width (orig z) =1.82 Rereee hair class
  scale=2.45/(pos[:,0].max()-pos[:,0].min())
  c=(pos.min(0)+pos.max(0))/2
  pos=(pos-c)*scale+oldc+np.array([0,-0.72,0])
  print(bname,hname,"scale",round(scale,3),"oldhead c",np.round(oldc,2),"new bbox min",np.round(pos.min(0),2),"max",np.round(pos.max(0),2),"size",np.round(pos.max(0)-pos.min(0),2))
  pa=add_acc(add_view(pos.astype("<f4").tobytes(),34962),5126,len(pos),"VEC3",pos.min(0),pos.max(0))
  na=add_acc(add_view(norm.astype("<f4").tobytes(),34962),5126,len(norm),"VEC3")
  ua=add_acc(add_view(uv.astype("<f4").tobytes(),34962),5126,len(uv),"VEC2")
  ia=add_acc(add_view(idx.astype("<u4").tobytes(),34963),5125,idx.size,"SCALAR")
  mat=copy.deepcopy(src["materials"][prim["material"]])
  tex=src["textures"][mat["pbrMetallicRoughness"]["baseColorTexture"]["index"]]
  im=img(src,sbuf,tex["source"])
  g.setdefault("images",[]).append({"bufferView":add_view(im),"mimeType":"image/png","name":hname})
  g.setdefault("textures",[]).append({"source":len(g["images"])-1,"sampler":0})
  mat["name"]=hname; mat["pbrMetallicRoughness"]["baseColorTexture"]={"index":len(g["textures"])-1}
  g["materials"].append(mat)
  g["meshes"].append({"name":hname,"primitives":[{"attributes":{"POSITION":pa,"NORMAL":na,"TEXCOORD_0":ua},"indices":ia,"material":len(g["materials"])-1}]})
  g["nodes"].append({"mesh":len(g["meshes"])-1,"name":hname})
  g["scenes"][0]["nodes"].append(len(g["nodes"])-1)
  g["buffers"][0]["byteLength"]=len(buf)
  js=json.dumps(g).encode(); js+=b" "*((4-len(js)%4)%4); bb=bytes(buf); bb+=b"\x00"*((4-len(bb)%4)%4)
  total=12+8+len(js)+8+len(bb); out=f"{OUTDIR}/{bname}-{hname}.glb"
  with open(out,"wb") as f:
   f.write(struct.pack("<4sII",b"glTF",2,total)); f.write(struct.pack("<I4s",len(js),b"JSON")); f.write(js); f.write(struct.pack("<I4s",len(bb),b"BIN\x00")); f.write(bb)
  print(out,total)
