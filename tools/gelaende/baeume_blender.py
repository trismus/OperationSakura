"""Baeume in Blender: 3 Fichten + 3 Laubbaeume als Varianten, verteilt per Geometry Nodes (Instance on Points).
Im Blender-Scripting-Tab oder per MCP ausfuehren. Erwartet baumpositionen.npy (Spalten: x, y, z, Hoehe, Nadelbaum 0/1, R, G, B).
Pfad PTS anpassen. Varianten liegen auf z=-1000 (ausgeblendet), Instanzen bekommen Hoehe/10 als Skalierung, Zufallsdrehung und -breite."""
import bpy, bmesh, math, random, numpy as np
from mathutils import Vector
PTS=r"C:\Users\admin\Documents\OperationSakura\Gelaende\baumpositionen.npy"
colN=bpy.data.collections.new("Baum_Varianten_Nadel"); colL=bpy.data.collections.new("Baum_Varianten_Laub")
bpy.context.scene.collection.children.link(colN); bpy.context.scene.collection.children.link(colL)
bark=bpy.data.materials.new("Rinde"); leaf=bpy.data.materials.new("Laub_Nadel")   # Nodes: siehe .blend
def finish(bm,name,col):
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(bark); me.materials.append(leaf)
    ob=bpy.data.objects.new(name,me); col.objects.link(ob); ob.location=(0,0,-1000); return ob
def cone_tier(bm,z0,z1,r,droop,rnd,n=14):
    top=bm.verts.new((0,0,z1)); ring=[]
    for k in range(n*2):
        a=k*math.pi/n+rnd.uniform(-0.12,0.12); rr=r*(1.0 if k%2==0 else 0.55)*rnd.uniform(0.85,1.1)
        ring.append(bm.verts.new((rr*math.cos(a),rr*math.sin(a),z0-(droop if k%2==0 else droop*0.2))))
    ctr=bm.verts.new((0,0,z0+0.15*(z1-z0)))
    for k in range(len(ring)):
        a,b=ring[k],ring[(k+1)%len(ring)]
        bm.faces.new((a,b,top)).material_index=1; bm.faces.new((b,a,ctr)).material_index=1
def trunk(bm,h,r0,r1,n=7):
    b=[bm.verts.new((r0*math.cos(k*2*math.pi/n),r0*math.sin(k*2*math.pi/n),0)) for k in range(n)]
    t=[bm.verts.new((r1*math.cos(k*2*math.pi/n),r1*math.sin(k*2*math.pi/n),h)) for k in range(n)]
    for k in range(n): bm.faces.new((b[k],b[(k+1)%n],t[(k+1)%n],t[k])).material_index=0
def spruce(seed):
    rnd=random.Random(seed); bm=bmesh.new(); H=10.0; trunk(bm,H*0.92,0.28,0.05)
    tiers=rnd.randint(11,15); zb=H*rnd.uniform(0.10,0.16)
    for i in range(tiers):
        t=i/(tiers-1); z0=zb+(H*0.90-zb)*t; hh=(H*0.90-zb)/tiers*rnd.uniform(2.0,2.6)
        r=(1.0-t)**0.9*H*0.19*rnd.uniform(0.9,1.12)+0.15; cone_tier(bm,z0,z0+hh,r,r*0.45,rnd)
    return finish(bm,f"Fichte_{seed}",colN)
def clump(bm,c,r,rnd):
    vs=bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r)["verts"]
    for v in vs:
        v.co=Vector((v.co.x*rnd.uniform(0.9,1.25),v.co.y*rnd.uniform(0.9,1.25),v.co.z*rnd.uniform(0.7,0.95)))+Vector(c)
        v.co+=Vector((rnd.uniform(-1,1),rnd.uniform(-1,1),rnd.uniform(-1,1)))*r*0.16
    for f in bm.faces:
        if all(v in vs for v in f.verts): f.material_index=1
def branch(bm,p0,p1,r0,r1,n=5):
    z=(p1-p0).normalized(); x=z.cross(Vector((0,0,1)))
    if x.length<1e-3: x=Vector((1,0,0))
    x.normalize(); y=z.cross(x)
    a=[bm.verts.new(p0+(x*math.cos(k*2*math.pi/n)+y*math.sin(k*2*math.pi/n))*r0) for k in range(n)]
    b=[bm.verts.new(p1+(x*math.cos(k*2*math.pi/n)+y*math.sin(k*2*math.pi/n))*r1) for k in range(n)]
    for k in range(n): bm.faces.new((a[k],a[(k+1)%n],b[(k+1)%n],b[k])).material_index=0
def broadleaf(seed):
    rnd=random.Random(seed); bm=bmesh.new(); H=10.0; ht=H*rnd.uniform(0.36,0.46); trunk(bm,ht,0.34,0.20,8)
    nb=rnd.randint(3,5); R=H*rnd.uniform(0.27,0.33)
    for i in range(nb):
        a=i*2*math.pi/nb+rnd.uniform(-0.4,0.4)
        tip=Vector((math.cos(a)*R*0.55,math.sin(a)*R*0.55,ht+H*rnd.uniform(0.18,0.28))); branch(bm,Vector((0,0,ht*0.92)),tip,0.17,0.07)
        for j in range(rnd.randint(2,3)):
            clump(bm,tip+Vector((rnd.uniform(-1,1)*R*0.45,rnd.uniform(-1,1)*R*0.45,rnd.uniform(-0.1,0.7)*R*0.7)),R*rnd.uniform(0.42,0.6),rnd)
    clump(bm,(0,0,ht+H*0.30),R*0.62,rnd); clump(bm,(rnd.uniform(-1,1)*R*0.3,rnd.uniform(-1,1)*R*0.3,H*0.88),R*0.5,rnd)
    ob=finish(bm,f"Laubbaum_{seed}",colL)
    for p in ob.data.polygons: p.use_smooth=(p.material_index==1)
    return ob
for s in (1,2,3): spruce(s)
for s in (11,12,13): broadleaf(s)
# Punkte + Geometry Nodes (Instance on Points)
P=np.load(PTS)
def points(name,A):
    me=bpy.data.meshes.new(name); me.from_pydata(A[:,:3].tolist(),[],[])
    me.attributes.new("height",'FLOAT','POINT').data.foreach_set("value",A[:,3].astype(np.float32))
    me.attributes.new("tcol",'FLOAT_COLOR','POINT').data.foreach_set("color",np.concatenate([A[:,5:8],np.ones((len(A),1),np.float32)],1).ravel())
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob); return ob
def sock(node,name):
    return next(s for s in node.inputs if s.name==name and s.enabled)
def osock(node,name):
    return next(s for s in node.outputs if s.name==name and s.enabled)
def gn(ob,colname,seed):
    g=bpy.data.node_groups.new("Baum_Verteilung_"+colname,"GeometryNodeTree")
    g.interface.new_socket("Geometry",in_out="INPUT",socket_type="NodeSocketGeometry"); g.interface.new_socket("Geometry",in_out="OUTPUT",socket_type="NodeSocketGeometry")
    n=g.nodes; l=g.links.new; gi=n.new("NodeGroupInput"); go=n.new("NodeGroupOutput")
    ci=n.new("GeometryNodeCollectionInfo"); ci.inputs[0].default_value=bpy.data.collections[colname]; ci.inputs[1].default_value=True; ci.inputs[2].default_value=True; ci.transform_space='RELATIVE'
    iop=n.new("GeometryNodeInstanceOnPoints"); iop.inputs["Pick Instance"].default_value=True
    l(gi.outputs[0],iop.inputs["Points"]); l(ci.outputs[0],iop.inputs["Instance"]); idx=n.new("GeometryNodeInputIndex")
    def rnd(dt,lo,hi,sd):
        r=n.new("FunctionNodeRandomValue"); r.data_type=dt; sock(r,"Min").default_value=lo; sock(r,"Max").default_value=hi; sock(r,"Seed").default_value=sd; l(idx.outputs[0],sock(r,"ID")); return osock(r,"Value")
    l(rnd('INT',0,2,seed),iop.inputs["Instance Index"])
    cr=n.new("ShaderNodeCombineXYZ"); l(rnd('FLOAT',0.0,6.2832,seed+7),cr.inputs["Z"]); l(cr.outputs[0],iop.inputs["Rotation"])
    na=n.new("GeometryNodeInputNamedAttribute"); na.data_type='FLOAT'; na.inputs["Name"].default_value="height"
    sc=n.new("ShaderNodeMath"); sc.operation='DIVIDE'; sc.inputs[1].default_value=10.0; l(na.outputs["Attribute"],sc.inputs[0])
    wd=n.new("ShaderNodeMath"); wd.operation='MULTIPLY'; l(sc.outputs[0],wd.inputs[0]); l(rnd('FLOAT',0.85,1.2,seed+13),wd.inputs[1])
    cs=n.new("ShaderNodeCombineXYZ"); l(wd.outputs[0],cs.inputs["X"]); l(wd.outputs[0],cs.inputs["Y"]); l(sc.outputs[0],cs.inputs["Z"]); l(cs.outputs[0],iop.inputs["Scale"])
    l(iop.outputs[0],go.inputs[0]); ob.modifiers.new("Baeume","NODES").node_group=g
pn=points("Baeume_Nadel",P[P[:,4]>0.5]); pl=points("Baeume_Laub",P[P[:,4]<0.5])
gn(pn,"Baum_Varianten_Nadel",3); gn(pl,"Baum_Varianten_Laub",5)
for c in (colN,colL):
    for o in c.objects: o.hide_set(True)
