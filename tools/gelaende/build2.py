import numpy as np, bpy, bmesh, math, os, json, sys
from scipy import ndimage as ndi
from PIL import Image, ImageDraw
D="/home/claude/work/data"; OUT="/home/claude/work/out2"; os.makedirs(OUT,exist_ok=True)
E0,N0,E1,N1=2671800,1242300,2673200,1243700; CE,CN=(E0+E1)/2,(N0+N1)/2; ZB=500.0
dem=np.load(f"{D}/dem_0.5.npy"); dsm=np.load(f"{D}/dsm_0.5.npy")
ortho=np.asarray(Image.open(f"{D}/ortho_5600.png").convert("RGB").reduce(2)).astype("float32")  # 0.5 m, 2800^2
def zat(x,y):
    i=np.clip(((700-y)/0.5).astype(int),0,2799); j=np.clip(((x+700)/0.5).astype(int),0,2799); return dem[i,j]-ZB
# ---------- classification
ndsm=np.clip(dsm-dem,0,60); gy,gx=np.gradient(dsm,0.5); rough=ndi.uniform_filter(np.hypot(gx,gy),5)
exg=ndi.uniform_filter(2*ortho[...,1]-ortho[...,0]-ortho[...,2],5)
bld=(ndsm>2.5)&(rough<1.0)&(exg<18); bld=ndi.binary_opening(bld,iterations=2)
lab,n=ndi.label(bld); sz=ndi.sum(bld,lab,range(1,n+1)); bld=np.isin(lab,np.where(sz>=100)[0]+1)
veg=(ndsm>2.0)&~ndi.binary_dilation(bld,iterations=2)
# ---------- helpers
def planar_uv(x,y): return np.stack([(x+700)/1400,(y+700)/1400],-1)
def mk(name,verts,faces,uv=None,smooth=False):
    me=bpy.data.meshes.new(name); me.from_pydata(np.asarray(verts).tolist(),[],[list(map(int,f)) for f in faces]); me.update()
    if uv is not None:
        l=me.uv_layers.new(name="UV"); fl=np.array([i for f in faces for i in f]); l.data.foreach_set("uv",uv[fl].ravel())
    if smooth:
        for p in me.polygons: p.use_smooth=True
    ob=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(ob); return ob
bpy.ops.wm.read_factory_settings(use_empty=True)
# ---------- terrain 2 m
step=4; Z=dem[::step,::step]-ZB; h,w=Z.shape
X,Y=np.meshgrid(np.arange(w)*step*0.5-700,700-np.arange(h)*step*0.5)
V=np.stack([X.ravel(),Y.ravel(),Z.ravel()],-1); idx=np.arange(h*w).reshape(h,w)
F=np.stack([idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]],-1).reshape(-1,4)
terr=mk("Terrain",V,F,planar_uv(V[:,0],V[:,1]),True)
# ---------- buildings (smooth roof grid)
s=2; Bm=bld[::s,::s]; Bd=dsm[::s,::s]; Bg=dem[::s,::s]; bh,bw=Bm.shape
wgt=ndi.gaussian_filter(Bm.astype(float),1.0); roofs=ndi.gaussian_filter(np.where(Bm,Bd,0),1.0)/np.maximum(wgt,1e-3); roofs=np.where(Bm,roofs,Bd)
verts=[];faces=[];vid={}
def gv(i,j):
    if (i,j) in vid: return vid[(i,j)]
    ci=[(a,b) for a in (i-1,i) for b in (j-1,j) if 0<=a<bh and 0<=b<bw and Bm[a,b]]
    verts.append((j*s*0.5-700,700-i*s*0.5,np.mean([roofs[a,b] for a,b in ci])-ZB)); vid[(i,j)]=len(verts)-1; return vid[(i,j)]
gg=lambda i,j: Bg[min(max(i,0),bh-1),min(max(j,0),bw-1)]-ZB-0.4
for i,j in zip(*np.nonzero(Bm)):
    faces.append([gv(i+1,j),gv(i+1,j+1),gv(i,j+1),gv(i,j)])
    for di,dj,c0,c1 in ((-1,0,(i,j+1),(i,j)),(1,0,(i+1,j),(i+1,j+1)),(0,-1,(i,j),(i+1,j)),(0,1,(i+1,j+1),(i,j+1))):
        ni,nj=i+di,j+dj
        if 0<=ni<bh and 0<=nj<bw and Bm[ni,nj]: continue
        r0=gv(*c0); r1=gv(*c1); k=len(verts)
        verts.append((verts[r0][0],verts[r0][1],gg(*c0))); verts.append((verts[r1][0],verts[r1][1],gg(*c1))); faces.append([k,k+1,r1,r0])
bv=np.array(verts); bl=mk("Buildings",bv,faces,planar_uv(bv[:,0],bv[:,1]))
# ---------- trees: conifer (3 stacked cones+trunk) / deciduous (blob+trunk)
sm=ndi.gaussian_filter(np.where(veg,ndsm,0),1.3)
mx=(sm==ndi.maximum_filter(sm,size=5))&(sm>2.5)&veg; ti,tj=np.nonzero(mx)
rng=np.random.default_rng(11); tv=[];tf=[];tcol=[]
def ring(cx,cy,z,r,k,a0): return [(cx+r*math.cos(a0+m*2*math.pi/k),cy+r*math.sin(a0+m*2*math.pi/k),z) for m in range(k)]
def add_cone(cx,cy,zb,zt,r,k,a0,col):
    b=len(tv); tv.extend(ring(cx,cy,zb,r,k,a0)); tv.append((cx,cy,zt)); tv.append((cx,cy,zb))
    for m in range(k): tf.append([b+m,b+(m+1)%k,b+k]); tf.append([b+(m+1)%k,b+m,b+k+1])
    tcol.extend([col]*(k+2))
def add_prism(cx,cy,zb,zt,r,col):
    b=len(tv); tv.extend(ring(cx,cy,zb,r,4,0.4)); tv.extend(ring(cx,cy,zt,r*0.7,4,0.4))
    for m in range(4): tf.append([b+m,b+(m+1)%4,b+4+(m+1)%4,b+4+m])
    tcol.extend([col]*8)
ncon=ndec=0
for i,j in zip(ti,tj):
    x=j*0.5-700; y=700-i*0.5; g=dem[i,j]-ZB; hh=float(ndsm[i,j])
    c=ortho[max(i-2,0):i+3,max(j-2,0):j+3].reshape(-1,3).mean(0)/255.0
    lum=c.mean(); conifer=(lum<0.27) or (hh>22 and lum<0.31)
    tint=rng.uniform(0.85,1.15); col=tuple(np.clip((c*tint)**2.2*np.array([0.50,0.62,0.45]),0,1))+(1,)
    a0=rng.uniform(0,6.28); trunk=(0.05,0.03,0.02,1)
    if conifer:
        ncon+=1; r=np.clip(hh*0.17,1.4,3.2)*rng.uniform(.9,1.1)
        add_prism(x,y,g,g+hh*0.3,0.18,trunk)
        for (f0,f1,rf) in ((0.18,0.55,1.0),(0.42,0.78,0.78),(0.62,1.0,0.52)):
            add_cone(x,y,g+hh*f0,g+hh*f1,r*rf,8,a0+f0,col)
    else:
        ndec+=1; r=np.clip(hh*0.24,1.8,4.8)*rng.uniform(.9,1.15)
        add_prism(x,y,g,g+hh*0.55,0.22,trunk)
        zc=g+hh*0.68
        b=len(tv); tv.extend(ring(x,y,zc-hh*0.20,r*0.75,7,a0)); tv.extend(ring(x,y,zc,r,7,a0+0.4)); tv.extend(ring(x,y,zc+hh*0.16,r*0.7,7,a0)); tv.append((x,y,zc+hh*0.30)); tv.append((x,y,zc-hh*0.30))
        for m in range(7):
            m2=(m+1)%7
            tf.append([b+m,b+m2,b+7+m2,b+7+m]); tf.append([b+7+m,b+7+m2,b+14+m2,b+14+m]); tf.append([b+14+m,b+14+m2,b+21]); tf.append([b+m2,b+m,b+22])
        tcol.extend([col]*23)
print("trees conifer",ncon,"deciduous",ndec)
tv=np.array(tv); tr=mk("Trees",tv,tf,None,False)
ca=tr.data.color_attributes.new(name="Col",type="FLOAT_COLOR",domain="POINT"); ca.data.foreach_set("color",np.array(tcol,dtype=np.float32).ravel())
# ---------- roads & water ribbons
WID={9:5.5,10:4.2,11:3.2,15:2.6,16:1.6}
def drape(coords,width,lift):
    pts=np.array(coords)[:,:2]; 
    # densify to <=3 m
    dense=[pts[0]]
    for a,b in zip(pts[:-1],pts[1:]):
        L=np.hypot(*(b-a)); k=max(1,int(L/3)); dense.extend([a+(b-a)*t/k for t in range(1,k+1)])
    P=np.array(dense)-[CE,CN]; 
    if len(P)<2: return None
    T=np.gradient(P,axis=0); T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-6); Nn=np.stack([-T[:,1],T[:,0]],1)
    Lp=P+Nn*width/2; Rp=P-Nn*width/2
    return np.stack([Lp[:,0],Lp[:,1],zat(Lp[:,0],Lp[:,1])+lift],1),np.stack([Rp[:,0],Rp[:,1],zat(Rp[:,0],Rp[:,1])+lift],1)
def ribbons(feats,name,filt,lift):
    vs=[];fs=[]
    for f in feats:
        p=f["properties"]; 
        if not filt(p): continue
        g=f["geometry"]; lines=g["coordinates"] if g["type"]=="MultiLineString" else [g["coordinates"]]
        for ln in lines:
            r=drape(ln,WID.get(p["objektart"],2.5),lift)
            if r is None: continue
            L,R=r; k=len(vs)
            for a,b in zip(L,R): vs.extend([a,b])
            for m in range(len(L)-1): fs.append([k+2*m,k+2*m+1,k+2*m+3,k+2*m+2])
    if not fs: return None
    vs=np.array(vs); return mk(name,vs,fs,None,True)
roads=json.load(open(f"{D}/roads.json")); water=json.load(open(f"{D}/water.json"))
road_hard=ribbons(roads,"Strassen_Hartbelag",lambda p:p["belagsart"]==100,0.06)
road_nat=ribbons(roads,"Wege_Naturbelag",lambda p:p["belagsart"]!=100,0.05)
wv=[];wf=[]
for f in water:
    g=f["geometry"]
    if g["type"]=="MultiPolygon":
        for poly in g["coordinates"]:
            ring_=np.array(poly[0])[:,:2]-[CE,CN]
            if len(ring_)<4 or np.abs(ring_).max()>705: continue
            k=len(wv); z=zat(ring_[:,0],ring_[:,1]).min()+0.15
            wv.extend([(x,y,z) for x,y in ring_[:-1]]); wf.append(list(range(k,len(wv))))
water_ob=mk("Gewaesser",wv,wf,None,True) if wf else None
# ---------- materials
img=bpy.data.images.load(f"{D}/ortho_4096.jpg")
def nodes(m): m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); return nt
def new_mat(name):
    m=bpy.data.materials.new(name); nt=nodes(m); out=nt.nodes.new("ShaderNodeOutputMaterial"); b=nt.nodes.new("ShaderNodeBsdfPrincipled"); nt.links.new(b.outputs[0],out.inputs[0]); return m,nt,b
def ortho_tex(nt):
    t=nt.nodes.new("ShaderNodeTexImage"); t.image=img; t.interpolation="Cubic"; return t
# ground: ortho + fine noise detail + mild contrast
m,nt,b=new_mat("Boden"); t=ortho_tex(nt)
tc=nt.nodes.new("ShaderNodeTexCoord"); mp=nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(1,1,1)
nz=nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=0.9; nz.inputs["Detail"].default_value=10
nz2=nt.nodes.new("ShaderNodeTexNoise"); nz2.inputs["Scale"].default_value=18; nz2.inputs["Detail"].default_value=6
mixd=nt.nodes.new("ShaderNodeMix"); mixd.data_type="RGBA"; mixd.blend_type="OVERLAY"; mixd.inputs[0].default_value=0.28
nt.links.new(tc.outputs["Object"],nz.inputs["Vector"]); nt.links.new(tc.outputs["Object"],nz2.inputs["Vector"])
nt.links.new(nz2.outputs["Color"],mixd.inputs[7]); nt.links.new(t.outputs[0],mixd.inputs[6])
bc=nt.nodes.new("ShaderNodeBrightContrast"); bc.inputs["Contrast"].default_value=0.25; bc.inputs["Bright"].default_value=-0.05
nt.links.new(mixd.outputs[2],bc.inputs["Color"]); nt.links.new(bc.outputs[0],b.inputs["Base Color"])
bump=nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value=0.35; bump.inputs["Distance"].default_value=0.05
nt.links.new(nz2.outputs["Fac"],bump.inputs["Height"]); nt.links.new(bump.outputs[0],b.inputs["Normal"]); b.inputs["Roughness"].default_value=0.92
terr.data.materials.append(m)
# buildings: roof from ortho, walls plaster by normal
m,nt,b=new_mat("Gebaeude"); t=ortho_tex(nt); geo=nt.nodes.new("ShaderNodeNewGeometry")
sep=nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(geo.outputs["Normal"],sep.inputs[0])
ramp=nt.nodes.new("ShaderNodeMath"); ramp.operation="GREATER_THAN"; ramp.inputs[1].default_value=0.35; nt.links.new(sep.outputs["Z"],ramp.inputs[0])
mx_=nt.nodes.new("ShaderNodeMix"); mx_.data_type="RGBA"; mx_.inputs[6].default_value=(0.82,0.78,0.70,1)
nt.links.new(ramp.outputs[0],mx_.inputs[0]); nt.links.new(t.outputs[0],mx_.inputs[7]); nt.links.new(mx_.outputs[2],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=0.8
bl.data.materials.append(m)
# trees: vertex colour + leaf noise
m,nt,b=new_mat("Baumkronen"); at=nt.nodes.new("ShaderNodeAttribute"); at.attribute_name="Col"
tc=nt.nodes.new("ShaderNodeTexCoord"); nz=nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=6; nz.inputs["Detail"].default_value=8
nt.links.new(tc.outputs["Object"],nz.inputs["Vector"])
mix=nt.nodes.new("ShaderNodeMix"); mix.data_type="RGBA"; mix.blend_type="MULTIPLY"; mix.inputs[0].default_value=0.4
nt.links.new(at.outputs["Color"],mix.inputs[6]); nt.links.new(nz.outputs["Color"],mix.inputs[7]); nt.links.new(mix.outputs[2],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=0.9
tr.data.materials.append(m)
def solid(name,col,rough,ob,metal=0):
    m,nt,b=new_mat(name); b.inputs["Base Color"].default_value=col; b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal; ob.data.materials.append(m); return m
if road_hard: solid("Asphalt",(0.09,0.09,0.095,1),0.75,road_hard)
if road_nat: solid("Kies",(0.16,0.13,0.10,1),0.95,road_nat)
if water_ob: solid("Wasser",(0.05,0.12,0.14,1),0.05,water_ob)
# ---------- world, sun, atmosphere
world=bpy.data.worlds.new("Himmel"); bpy.context.scene.world=world; world.use_nodes=True; nt=world.node_tree
sky=nt.nodes.new("ShaderNodeTexSky"); sky.sky_type="MULTIPLE_SCATTERING"; sky.sun_elevation=math.radians(26); sky.sun_rotation=math.radians(215); sky.sun_size=math.radians(1.2); sky.air_density=1.3
nt.links.new(sky.outputs[0],nt.nodes["Background"].inputs[0]); nt.nodes["Background"].inputs[1].default_value=0.9
vol=nt.nodes.new("ShaderNodeVolumeScatter"); vol.inputs["Density"].default_value=0.00045; vol.inputs["Anisotropy"].default_value=0.4
# Weltvolumen deaktiviert (fuehrte zu schwarzem Bild)
sc=bpy.context.scene; sc.render.engine="CYCLES"; sc.cycles.samples=64; sc.cycles.device="CPU"; sc.cycles.use_denoising=True
sc.render.resolution_x=1920; sc.render.resolution_y=1080
sc.view_settings.view_transform="AgX"; sc.view_settings.look="AgX - Medium High Contrast"; sc.view_settings.exposure=-1.2
# ---------- range markers + cameras
def loc(e,n): x=e-CE; y=n-CN; return x,y,float(zat(np.array([x]),np.array([y]))[0])
mk_col={"Schiessstand_Linie":(1,.1,.1,1),"Scheibenstand":(1,.8,0,1)}
for nm,(e,n) in (("Schiessstand_Linie",(2672405,1242907)),("Scheibenstand",(2672670,1242762))):
    x,y,z=loc(e,n); bpy.ops.mesh.primitive_cylinder_add(radius=0.5,depth=12,location=(x,y,z+6)); o=bpy.context.object; o.name=nm; solid(nm,mk_col[nm],0.5,o)
def cam(name,pos,target,lens):
    c=bpy.data.cameras.new(name); c.lens=lens; c.clip_end=6000; c.dof.use_dof=False
    o=bpy.data.objects.new(name,c); sc.collection.objects.link(o); o.location=pos
    d=np.array(target)-np.array(pos); o.rotation_euler=(math.pi/2+math.atan2(d[2],math.hypot(d[0],d[1])),0,math.atan2(-d[0],d[1])); return o
x,y,z=loc(2672405,1242907)
c1=cam("Kamera_Uebersicht",(-430,-770,300),(60,60,0),32)
c2=cam("Kamera_Schiesslinie",(x+14,y-6,z+1.8),(x+260,y-150,z+4),22)
c3=cam("Kamera_Waldrand",(x+250,y-130,z+1.7),(x-60,y+70,z+8),26)
sc.camera=c1
bpy.ops.wm.save_as_mainfile(filepath=f"{OUT}/oberwil_lieli_gelaende_v2.blend",compress=True)
print("saved")
# ---------- game masks (for UE5): buildings / forest / roads, 1009 px
S=1009; sc_=S/1400
msk=np.zeros((S,S,3),np.uint8)
msk[...,0]=np.asarray(Image.fromarray((bld*255).astype("uint8")).resize((S,S),Image.NEAREST))
msk[...,1]=np.asarray(Image.fromarray((veg*255).astype("uint8")).resize((S,S),Image.NEAREST))
im=Image.fromarray(msk); dr=ImageDraw.Draw(im)
for f in roads:
    g=f["geometry"]; lines=g["coordinates"] if g["type"]=="MultiLineString" else [g["coordinates"]]
    for ln in lines:
        pts=[((e-E0)*sc_,(N1-n)*sc_) for e,n,*_ in ln]; dr.line(pts,fill=(0,0,255),width=max(2,int(WID.get(f["properties"]["objektart"],2.5)*sc_)))
im.save(f"{OUT}/maske_gebaeude_wald_strassen_1009.png")
json.dump({"roads":roads,"water":water},open(f"{OUT}/swisstlm3d_strassen_gewaesser.geojson.json","w"))
