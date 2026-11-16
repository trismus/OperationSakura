"""Exportiert die Szene Oberwil-Lieli aus Blender 5.x fuer Unreal Engine 5.
Im Blender-Skripteditor ausfuehren (Szene ist geoeffnet). Schreibt nach AUS:
  baukasten.fbx          30 Hausmodule (Wand_*, Sockel, Sat_*, Walm_*, Flach_Platte, Attika, Kamin, Tunnel_*), Ursprung = Modulursprung
  (Modulplatzierung: Gelaende/oberwil-lieli/unreal/haeuser_module.csv, erzeugt von daten_fuer_unreal.py)
  schiessanlage.fbx      Schiessplattform, Scheibenanlage, Nummern (Weltkoordinaten, am Nullpunkt platzieren)
  gebaeude_rest.fbx      uebrige alte Gebaeudekloetze (Komplexfaelle), Weltkoordinaten
  baeume_varianten.fbx   6 Baumvarianten (Fichte_1..3, Laubbaum_11..13), Ursprung am Stammfuss
  materialien.json       Farbe, Rauheit, Metall, Deckkraft aller verwendeten Materialien
Koordinaten: Blender (m, X Ost, Y Nord, Z = Hoehe - 500) -> Unreal (cm): x*100, -y*100, z*100.
FBX-Achsen: Forward -Y, Up Z, Skalierung 'FBX All' (1 Einheit = 1 m -> 100 cm)."""
import bpy, json, csv, os
from mathutils import Vector, Matrix

AUS = r"C:\Users\admin\Documents\OperationSakura\Gelaende\unreal\blender"
os.makedirs(AUS, exist_ok=True)
dg = bpy.context.evaluated_depsgraph_get()
tmp = bpy.data.collections.new("_export_tmp"); bpy.context.scene.collection.children.link(tmp)
temp_objs = []; umbenannt = []


def fbx(name, objs):
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.export_scene.fbx(filepath=os.path.join(AUS, name), use_selection=True, object_types={'MESH'},
                             axis_forward='-Y', axis_up='Z', apply_scale_options='FBX_SCALE_ALL', global_scale=1.0,
                             apply_unit_scale=True, bake_space_transform=True, mesh_smooth_type='FACE', add_leaf_bones=False)
    print(name, len(objs), "Objekte,", round(os.path.getsize(os.path.join(AUS, name)) / 1e6, 2), "MB")


def kopie(ob, name, mesh=None, nullpunkt=None):
    if ob is not None and name in bpy.data.objects:   # Original kurz umbenennen, damit die Kopie den Namen ohne .001 bekommt
        o0 = bpy.data.objects[name]; o0.name = name + "__orig"; umbenannt.append(o0)
    me = mesh or ob.data.copy()
    if nullpunkt is not None:
        me.transform(Matrix.Translation(-nullpunkt))
    c = bpy.data.objects.new(name, me); tmp.objects.link(c); temp_objs.append(c); return c


mats = {}


def merke(ob):
    for s in ob.material_slots:
        m = s.material
        if m and m.name not in mats and m.use_nodes:
            b = m.node_tree.nodes.get("Principled BSDF")
            if b:
                mats[m.name] = {"farbe_lin": [round(v, 4) for v in b.inputs["Base Color"].default_value[:3]],
                                "rauheit": round(b.inputs["Roughness"].default_value, 3), "metall": round(b.inputs["Metallic"].default_value, 3),
                                "deckkraft": round(b.inputs["Alpha"].default_value, 3)}
            else:
                mats[m.name] = {}


# ---- Baukasten-Module (ersetzen die frueheren 130 Einzelhaeuser)
bk = []
for ob in sorted(bpy.data.collections["Baukasten"].objects, key=lambda o: o.name):
    nm = ob.name.replace("Baukasten_", ""); bk.append(kopie(ob, nm)); merke(ob)
fbx("baukasten.fbx", bk)

# ---- Schiessanlage (Text -> Mesh, Weltkoordinaten)
teile = []
for nm in ("Schiessstand_Anlage", "Scheibenstand_Anlage"):
    o = bpy.data.objects[nm]; teile.append(kopie(o, "SA_" + nm)); merke(o)
txt = [o for o in bpy.data.objects if o.name.startswith(("Lanenr_", "Scheibennr_"))]
bm_all = bpy.data.meshes.new("Schiessanlage_Nummern")
import bmesh
bm = bmesh.new(); mats_t = []
for o in txt:
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world)
    if o.material_slots and o.material_slots[0].material and o.material_slots[0].material not in mats_t:
        mats_t.append(o.material_slots[0].material)
    bm.from_mesh(me); bpy.data.meshes.remove(me)
bm.to_mesh(bm_all); bm.free()
for m in mats_t:
    bm_all.materials.append(m)
if txt:
    merke(txt[0])
teile.append(kopie(None, "SA_Nummern", mesh=bm_all))
fbx("schiessanlage.fbx", teile)

# ---- uebrige Gebaeudekloetze
rest = bpy.data.objects["Buildings"]; merke(rest); fbx("gebaeude_rest.fbx", [rest])

# ---- Baumvarianten (Ursprung am Stammfuss)
bobjs = []
for cn in ("Baum_Varianten_Nadel", "Baum_Varianten_Laub"):
    for o in bpy.data.collections[cn].objects:
        c = kopie(o, o.name); bobjs.append(c); merke(o)   # Mesh liegt lokal, Ursprung = Stammfuss
fbx("baeume_varianten.fbx", bobjs)
json.dump(mats, open(os.path.join(AUS, "materialien.json"), "w"), indent=1, ensure_ascii=False)

# ---- aufraeumen
for c in temp_objs:
    bpy.data.objects.remove(c, do_unlink=True)
bpy.data.collections.remove(tmp)
for o in umbenannt:
    o.name = o.name.replace("__orig", "")
print("Materialien:", len(mats), "| fertig:", AUS)
