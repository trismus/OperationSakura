"""Modulbaukasten Haeuser, Schritt 2 (Blender 5.x): baut die Module und setzt die Haeuser per Geometry Nodes zusammen.
Voraussetzung: haeuser_module.py ist gelaufen (haeuser_module.csv). Pfad CSV anpassen.
- Sammlung "Baukasten": 30 Module (Wand_*, Sockel, Sat_*, Walm_*, Flach_Platte, Attika, Kamin, Tunnel_*), versteckt.
- Objekt "Haeuser_Module" (Punkte) + Geometry Nodes "Haeuser_Baukasten": setzt pro Punkt das passende Modul.
  Attribute: modul_id, yaw (rad), scale, putz, dach (Farben pro Haus, per Attribut-Node im Material).
- Die alten Einzelobjekte Haus_Hxxx werden entfernt (die Komplexfaelle im Objekt "Buildings" bleiben).
Modulkoordinaten: x entlang der Wand, y nach aussen, z hoch. Raster 2 m, Geschoss 2,8 m, Dachneigung 32 Grad."""
import bpy, csv, math
import numpy as np

CSV = r"C:\Users\admin\Documents\OperationSakura\Gelaende\gebaeude\haeuser_module.csv"
STOREY, PITCH, T = 2.8, 0.625, 0.15
rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
names = sorted({r["modul"] for r in rows})


def lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


# ---------- Materialien
def mat(name, col, rough=0.8, metal=0.0, attr=None, bump=False, alpha=1.0, trans=0.0):
    m = bpy.data.materials.get(name)
    if m:
        bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal; b.inputs["Alpha"].default_value = alpha
    if trans:
        b.inputs["Transmission Weight"].default_value = trans
    if attr:
        a = nt.nodes.new("ShaderNodeAttribute"); a.attribute_type = "INSTANCER"; a.attribute_name = attr; src = a.outputs["Color"]
        if bump:
            nz = nt.nodes.new("ShaderNodeTexNoise"); tc = nt.nodes.new("ShaderNodeTexCoord"); nz.inputs["Scale"].default_value = 60; nz.inputs["Detail"].default_value = 6
            mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs["Factor"].default_value = 0.5
            bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.4
            nt.links.new(tc.outputs["Object"], nz.inputs["Vector"]); nt.links.new(a.outputs["Color"], mx.inputs[6]); nt.links.new(nz.outputs["Color"], mx.inputs[7])
            nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"]); src = mx.outputs[2]
        nt.links.new(src, b.inputs["Base Color"])
    else:
        b.inputs["Base Color"].default_value = (*[lin(c) for c in col], 1)
    return m


MATS = [mat("Kit_Putz", None, 0.9, attr="putz"), mat("Kit_Dach", None, 0.7, attr="dach", bump=True), mat("Kit_Fenster", (.03, .045, .06), 0.08),
        mat("Kit_Rahmen", (.10, .08, .07), 0.6), mat("Kit_Holz", (.30, .18, .09), 0.6), mat("Kit_Blech", (.45, .47, .48), 0.45, 0.6),
        mat("Kit_Sockel", (.45, .45, .43), 0.95), mat("Kit_Folie", (.75, .78, .75), 0.35, alpha=0.75, trans=0.6)]
PU, DA, FE, RA, HO, BL, SO, FO = range(8)


# ---------- Mesh-Baukasten
class M:
    def __init__(s):
        s.V = []; s.F = []; s.M = []

    def p(s, x, y, z):
        s.V.append((x, y, z)); return len(s.V) - 1

    def q(s, pts, m):
        s.F.append([s.p(*a) for a in pts]); s.M.append(m)

    def box(s, x0, x1, y0, y1, z0, z1, m):
        c = lambda x, y, z: (x, y, z)
        for f in (((x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)), ((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)),
                  ((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)), ((x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)),
                  ((x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)), ((x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1))):
            s.q(f, m)

    def slab(s, pts, mt=DA, mb=PU, edge=True):   # Dachplatte: Oberseite, Unterseite um T tiefer, optional Randstreifen
        s.q(pts, mt); s.q([(x, y, z - T) for x, y, z in pts[::-1]], mb)
        if edge:
            for i in range(4):
                a, b = pts[i], pts[(i + 1) % 4]; s.q([a, b, (b[0], b[1], b[2] - T), (a[0], a[1], a[2] - T)], mt)

    def build(s, name):
        me = bpy.data.meshes.new(name); me.from_pydata(s.V, [], s.F); me.update()
        for p, m in zip(me.polygons, s.M):
            p.material_index = m
        for m in MATS:
            me.materials.append(m)
        return me


def wall(extra):
    m = M(); m.box(-1, 1, -0.3, 0, 0, STOREY, PU); extra(m); return m


def fenster(m):
    m.box(-0.6, 0.6, 0, 0.08, 0.85, 0.92, PU); m.q([(-0.55, 0.01, 0.9), (0.55, 0.01, 0.9), (0.55, 0.01, 2.35), (-0.55, 0.01, 2.35)], RA)
    m.q([(-0.45, 0.016, 1.0), (0.45, 0.016, 1.0), (0.45, 0.016, 2.25), (-0.45, 0.016, 2.25)], FE)


def tuer(m):
    m.q([(-0.6, 0.01, 0), (0.6, 0.01, 0), (0.6, 0.01, 2.2), (-0.6, 0.01, 2.2)], RA); m.q([(-0.5, 0.016, 0), (0.5, 0.016, 0), (0.5, 0.016, 2.1), (-0.5, 0.016, 2.1)], HO)


def tor(m):
    m.q([(-0.95, 0.012, 0), (0.95, 0.012, 0), (0.95, 0.012, 2.2), (-0.95, 0.012, 2.2)], BL)


def roof_mitte(S):
    m = M(); w = S / 2 + 0.4; rise = S / 2 * PITCH; ze = -0.4 * PITCH
    m.slab([(-1, -w, ze), (1, -w, ze), (1, 0, rise), (-1, 0, rise)]); m.slab([(1, w, ze), (-1, w, ze), (-1, 0, rise), (1, 0, rise)]); return m


def giebel(S):
    m = M(); w = S / 2 + 0.4; s = S / 2; rise = s * PITCH; ze = -0.4 * PITCH
    tri = [(0, -s, 0), (0, s, 0), (0, 0, rise - 0.12)]; m.F.append([m.p(*a) for a in tri]); m.M.append(PU)
    tri = [(-0.3, s, 0), (-0.3, -s, 0), (-0.3, 0, rise - 0.12)]; m.F.append([m.p(*a) for a in tri]); m.M.append(PU)
    m.slab([(0, -w, ze), (0.4, -w, ze), (0.4, 0, rise), (0, 0, rise)]); m.slab([(0.4, w, ze), (0, w, ze), (0, 0, rise), (0.4, 0, rise)]); return m


def walm_ende(S):
    m = M(); s = S / 2; w = s + 0.4; h = s + 0.4; rise = s * PITCH; ze = -0.4 * PITCH
    R = (0, 0, rise); F1 = (0, -w, ze); F2 = (0, w, ze); E1 = (h, -w, ze); E2 = (h, w, ze)
    for tri in ((R, F1, E1), (R, E2, F2), (R, E1, E2)):
        m.q(list(tri), DA); m.q([(x, y, z - T) for x, y, z in tri[::-1]], PU)
        for i in range(3):
            a, b = tri[i], tri[(i + 1) % 3]
            if a[2] == ze and b[2] == ze:
                m.q([a, b, (b[0], b[1], b[2] - T), (a[0], a[1], a[2] - T)], DA)
    return m


def tunnel(segment):
    m = M(); N = 10; pts = [(5 * math.cos(math.pi * k / N), 3.5 * math.sin(math.pi * k / N)) for k in range(N + 1)]
    if segment:
        for k in range(N):
            (y0, z0), (y1, z1) = pts[k], pts[k + 1]; m.q([(-1.5, y0, z0), (1.5, y0, z0), (1.5, y1, z1), (-1.5, y1, z1)], FO)
    else:
        for k in range(N):
            (y0, z0), (y1, z1) = pts[k], pts[k + 1]; m.q([(0, 0, 0), (0, y0, z0), (0, y1, z1)], FO)
    return m


GEN = {"Wand_Voll": lambda: wall(lambda m: None), "Wand_Fenster": lambda: wall(fenster), "Wand_Tuer": lambda: wall(tuer), "Wand_Tor": lambda: wall(tor),
       "Sockel": lambda: (lambda m: (m.box(-1, 1, -0.3, 0.03, 0, 1, SO), m)[1])(M()),
       "Flach_Platte": lambda: (lambda m: (m.box(-1, 1, -1, 1, -T, 0, DA), m)[1])(M()),
       "Attika": lambda: (lambda m: (m.box(-1, 1, -0.3, 0, 0, 0.3, PU), m)[1])(M()),
       "Kamin": lambda: (lambda m: (m.box(-0.3, 0.3, -0.3, 0.3, 0, 1.9, PU), m.box(-0.38, 0.38, -0.38, 0.38, 1.9, 2.0, SO), m)[2])(M()),
       "Tunnel_Segment": lambda: tunnel(True), "Tunnel_Ende": lambda: tunnel(False)}
for S in (6, 8, 10, 12, 14, 16):
    GEN["Sat_Mitte_%d" % S] = (lambda S=S: roof_mitte(S)); GEN["Walm_Mitte_%d" % S] = (lambda S=S: roof_mitte(S))
    GEN["Sat_Giebel_%d" % S] = (lambda S=S: giebel(S)); GEN["Walm_Ende_%d" % S] = (lambda S=S: walm_ende(S))

# ---------- alte Haeuser entfernen, Baukasten bauen
for o in [o for o in bpy.data.objects if o.name.startswith(("Haus_H", "Baukasten_", "Haeuser_Module"))]:
    bpy.data.objects.remove(o, do_unlink=True)
if "Baukasten" in bpy.data.collections:
    bpy.data.collections.remove(bpy.data.collections["Baukasten"])
kit = bpy.data.collections.new("Baukasten"); bpy.context.scene.collection.children.link(kit)
fehl = [n for n in names if n not in GEN]
assert not fehl, "Module ohne Generator: %s" % fehl
for n in names:
    ob = bpy.data.objects.new("Baukasten_" + n, GEN[n]().build("Baukasten_" + n)); kit.objects.link(ob)

# ---------- Punkte + Geometry Nodes
A = rows; N = len(A); idx = {n: i for i, n in enumerate(names)}
me = bpy.data.meshes.new("Haeuser_Module"); me.from_pydata([(float(r["x"]), float(r["y"]), float(r["z"])) for r in A], [], [])
me.attributes.new("modul_id", "INT", "POINT").data.foreach_set("value", np.array([idx[r["modul"]] for r in A], np.int32))
me.attributes.new("yaw", "FLOAT", "POINT").data.foreach_set("value", np.radians([float(r["yaw_grad"]) for r in A]).astype(np.float32))
me.attributes.new("scale", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", np.array([[float(r["sx"]), float(r["sy"]), float(r["sz"])] for r in A], np.float32).ravel())
for nm, k in (("putz", "putz"), ("dach", "dach")):
    c = np.array([[float(r[k + "_r"]), float(r[k + "_g"]), float(r[k + "_b"]), 1.0] for r in A], np.float32).ravel()
    me.attributes.new(nm, "FLOAT_COLOR", "POINT").data.foreach_set("color", c)
pts = bpy.data.objects.new("Haeuser_Module", me); bpy.data.collections["02_Gebaeude"].objects.link(pts)


def sock(node, name):
    return next(s for s in node.inputs if s.name == name and s.enabled)


g = bpy.data.node_groups.get("Haeuser_Baukasten")
if g:
    bpy.data.node_groups.remove(g)
g = bpy.data.node_groups.new("Haeuser_Baukasten", "GeometryNodeTree")
g.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry"); g.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
n = g.nodes; l = g.links.new; gi = n.new("NodeGroupInput"); go = n.new("NodeGroupOutput")
ci = n.new("GeometryNodeCollectionInfo"); ci.inputs[0].default_value = kit; ci.inputs[1].default_value = True; ci.inputs[2].default_value = True; ci.transform_space = "RELATIVE"
iop = n.new("GeometryNodeInstanceOnPoints"); iop.inputs["Pick Instance"].default_value = True
l(gi.outputs[0], iop.inputs["Points"]); l(ci.outputs[0], iop.inputs["Instance"])


def named(dt, name):
    a = n.new("GeometryNodeInputNamedAttribute"); a.data_type = dt; a.inputs["Name"].default_value = name; return a.outputs["Attribute"]


l(named("INT", "modul_id"), iop.inputs["Instance Index"])
cr = n.new("ShaderNodeCombineXYZ"); l(named("FLOAT", "yaw"), cr.inputs["Z"]); l(cr.outputs[0], iop.inputs["Rotation"])
l(named("FLOAT_VECTOR", "scale"), iop.inputs["Scale"]); l(iop.outputs[0], go.inputs[0])
pts.modifiers.new("Haeuser", "NODES").node_group = g
for o in kit.objects:
    o.hide_set(True)
print(len(names), "Module,", N, "Instanzen, Modulreihenfolge:", names)
