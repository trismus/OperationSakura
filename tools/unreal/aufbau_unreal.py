"""Baut das Gelaende Oberwil-Lieli in Unreal Engine 5 auf (Output Log > Python, oder 'py <pfad>' in der Konsole).
NOCH NICHT IN UNREAL GETESTET: Jeder Schritt steht in try/except und meldet Fehler im Output Log.
Voraussetzungen: Der Landscape ist nach README_unreal.md schon importiert. Dann importiert das Skript:
  1. Materialien (M_Einfach, M_Folie, M_Baum und je eine Instanz pro Blender-Material)
  2. baukasten.fbx -> 30 Hausmodule, 10727 Modul-Instanzen aus haeuser_module.csv (Putz-/Dachfarbe pro Haus als Custom Data 0..5)
  3. schiessanlage.fbx und gebaeude_rest.fbx -> am Nullpunkt
  4. baeume_varianten.fbx -> 6 Meshes, 11465 Baeume als Instanced Static Mesh (Farbe pro Instanz als Custom Data)
  5. strassen.json -> je Linie ein Actor mit Spline (fuer Strassen-/Wegwerkzeuge, PCG oder Decals)
Pfade unten anpassen."""
import unreal, json, csv, os

ROOT = r"C:\Users\admin\Documents\OperationSakura\Gelaende"
BLENDER = os.path.join(ROOT, "unreal", "blender")             # FBX, haeuser.csv, materialien.json
DATEN = os.path.join(ROOT, "oberwil-lieli", "unreal")         # baeume.csv, strassen.json
SPIEL = "/Game/Sakura/Operation1"
AT = unreal.AssetToolsHelpers.get_asset_tools(); MEL = unreal.MaterialEditingLibrary
EAL = unreal.EditorAssetLibrary; ELL = unreal.EditorLevelLibrary
log = unreal.log; warn = unreal.log_warning


def schritt(name):
    def deko(f):
        def w(*a, **k):
            log(f"== {name}")
            try:
                return f(*a, **k)
            except Exception as e:
                unreal.log_error(f"Schritt '{name}' fehlgeschlagen: {e!r}")
        return w
    return deko


def importiere(fbx, ziel):
    ui = unreal.FbxImportUI(); ui.set_editor_property("import_mesh", True); ui.set_editor_property("import_materials", False)
    ui.set_editor_property("import_textures", False); ui.set_editor_property("import_as_skeletal", False)
    ui.static_mesh_import_data.set_editor_property("combine_meshes", False)
    ui.static_mesh_import_data.set_editor_property("generate_lightmap_u_vs", False)
    t = unreal.AssetImportTask(); t.set_editor_property("filename", fbx); t.set_editor_property("destination_path", ziel)
    t.set_editor_property("automated", True); t.set_editor_property("save", False); t.set_editor_property("options", ui)
    AT.import_asset_tasks([t]); pfade = list(t.get_editor_property("imported_object_paths"))
    log(f"{os.path.basename(fbx)}: {len(pfade)} Assets"); return pfade


def vec(p, name, wert, ziel):   # Material-Parameter anlegen
    n = MEL.create_material_expression(ziel, unreal.MaterialExpressionVectorParameter, -500, p)
    n.set_editor_property("parameter_name", name); n.set_editor_property("default_value", unreal.LinearColor(*wert, 1)); return n


def skal(p, name, wert, ziel):
    n = MEL.create_material_expression(ziel, unreal.MaterialExpressionScalarParameter, -500, p)
    n.set_editor_property("parameter_name", name); n.set_editor_property("default_value", wert); return n


MI = {}
# Blender-Basisfarben, die in der Materialliste nicht stimmen (Farbe kommt dort aus Texturen/Attributen)
UEBERSCHREIBEN = {"Kit_Putz": (1.0, 1.0, 1.0), "Kit_Dach": (1.0, 1.0, 1.0), "Rinde": (0.13, 0.08, 0.05), "Laub_Nadel": (1.0, 1.0, 1.0), "Gebaeude": (0.45, 0.40, 0.36)}


@schritt("Materialien")
def materialien():
    pm = f"{SPIEL}/Materialien"; EAL.make_directory(pm)

    def basis(name, translucent=False, baum=False, cd=0):
        m = AT.create_asset(name, pm, unreal.Material, unreal.MaterialFactoryNew())
        farbe = vec(0, "Farbe", (0.5, 0.5, 0.5), m)
        if baum:   # Farbe pro Instanz: Custom Data 0..2 (nur wenn der Node in dieser UE-Version existiert)
            try:
                cdn = MEL.create_material_expression(m, unreal.MaterialExpressionPerInstanceCustomData3Vector, -800, 0)
                try:
                    cdn.set_editor_property("data_index", cd)
                except Exception as e2:
                    warn(f"data_index nicht setzbar: {e2!r}")
                mul = MEL.create_material_expression(m, unreal.MaterialExpressionMultiply, -250, 0)
                MEL.connect_material_expressions(farbe, "", mul, "A"); MEL.connect_material_expressions(cdn, "", mul, "B")
                MEL.connect_material_property(mul, "", unreal.MaterialProperty.MP_BASE_COLOR)
            except Exception as e:
                warn(f"Custom Data Node fehlt ({e!r}): Baumfarbe nur als Parameter"); MEL.connect_material_property(farbe, "", unreal.MaterialProperty.MP_BASE_COLOR)
        else:
            MEL.connect_material_property(farbe, "", unreal.MaterialProperty.MP_BASE_COLOR)
        MEL.connect_material_property(skal(200, "Rauheit", 0.8, m), "", unreal.MaterialProperty.MP_ROUGHNESS)
        MEL.connect_material_property(skal(300, "Metall", 0.0, m), "", unreal.MaterialProperty.MP_METALLIC)
        if translucent:
            m.set_editor_property("blend_mode", unreal.BlendMode.BLEND_TRANSLUCENT)
            MEL.connect_material_property(skal(400, "Deckkraft", 0.5, m), "", unreal.MaterialProperty.MP_OPACITY)
        MEL.recompile_material(m); return m
    einfach, folie, baum = basis("M_Einfach"), basis("M_Folie", translucent=True), basis("M_Baum", baum=True)
    putz_m, dach_m = basis("M_HausPutz", baum=True, cd=0), basis("M_HausDach", baum=True, cd=3)   # Farbe pro Haus aus Custom Data 0..2 bzw. 3..5
    for name, d in json.load(open(os.path.join(BLENDER, "materialien.json"), encoding="utf-8")).items():
        eltern = (folie if name.startswith(("Folie", "Kit_Folie")) else baum if name in ("Laub_Nadel", "Baumkrone") else putz_m if name == "Kit_Putz"
                  else dach_m if name == "Kit_Dach" else einfach)
        mi = AT.create_asset("MI_" + name, pm, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
        mi.set_editor_property("parent", eltern)
        if name in UEBERSCHREIBEN:
            d["farbe_lin"] = list(UEBERSCHREIBEN[name])
        if "farbe_lin" in d:
            MEL.set_material_instance_vector_parameter_value(mi, "Farbe", unreal.LinearColor(*d["farbe_lin"], 1))
            MEL.set_material_instance_scalar_parameter_value(mi, "Rauheit", d["rauheit"]); MEL.set_material_instance_scalar_parameter_value(mi, "Metall", d["metall"])
            if eltern is folie:
                MEL.set_material_instance_scalar_parameter_value(mi, "Deckkraft", d["deckkraft"])
        MI[name] = mi
    log(f"{len(MI)} Material-Instanzen")


def zuweisen(mesh, dach_rgb=None):
    for i, slot in enumerate(mesh.get_editor_property("static_materials")):
        n = str(slot.get_editor_property("material_slot_name"))
        if n.startswith("Dach_Haus") and dach_rgb:
            mi = AT.create_asset(f"MI_Dach_{mesh.get_name()}", f"{SPIEL}/Materialien/Dach", unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
            mi.set_editor_property("parent", unreal.load_asset(f"{SPIEL}/Materialien/M_Einfach"))
            MEL.set_material_instance_vector_parameter_value(mi, "Farbe", unreal.LinearColor(*dach_rgb, 1))
            MEL.set_material_instance_scalar_parameter_value(mi, "Rauheit", 0.75); mesh.set_material(i, mi)
        else:
            m = MI.get(n) or next((v for k, v in MI.items() if n.startswith(k)), None)
            if m:
                mesh.set_material(i, m)
            else:
                warn(f"Kein Material fuer Slot '{n}' in {mesh.get_name()}")


def mesh_laden(ordner, name):
    return unreal.load_asset(f"{ordner}/{name}")


@schritt("Haeuser (Modulbaukasten)")
def haeuser():
    ziel = f"{SPIEL}/Baukasten"; importiere(os.path.join(BLENDER, "baukasten.fbx"), ziel); meshes = {}
    zeilen = list(csv.DictReader(open(os.path.join(DATEN, "haeuser_module.csv"), encoding="utf-8")))
    for name in sorted({r["modul"] for r in zeilen}):
        m = mesh_laden(ziel, name)
        if m:
            zuweisen(m); meshes[name] = m
        else:
            warn("Modul fehlt: " + name)
    nach = {}
    for r in zeilen:
        nach.setdefault(r["modul"], []).append(r)
    for name, lst in nach.items():
        if name not in meshes:
            continue
        akt = ELL.spawn_actor_from_class(unreal.Actor, unreal.Vector(0, 0, 0)); akt.set_actor_label("Haeuser_" + name); akt.set_folder_path("Gelaende/Haeuser")
        c = akt.add_component_by_class(unreal.InstancedStaticMeshComponent, False, unreal.Transform(), False)
        c.set_static_mesh(meshes[name]); c.set_editor_property("num_custom_data_floats", 6)
        tf = [unreal.Transform(unreal.Vector(float(r["x_cm"]), float(r["y_cm"]), float(r["z_cm"])), unreal.Rotator(0, 0, float(r["yaw_grad"])),
                               unreal.Vector(float(r["sx"]), float(r["sy"]), float(r["sz"]))) for r in lst]
        idx = c.add_instances(tf, True, True)
        for i, r in zip(idx, lst):
            for k, key in enumerate(("putz_r", "putz_g", "putz_b", "dach_r", "dach_g", "dach_b")):
                c.set_custom_data_value(i, k, float(r[key]), False)
    log(f"{len(zeilen)} Modul-Instanzen aus {len(nach)} Modultypen")


@schritt("Schiessanlage und Gebaeudereste")
def sonstiges():
    for fbx, ordner, folder in (("schiessanlage.fbx", "Schiessanlage", "Gelaende/Schiessanlage"), ("gebaeude_rest.fbx", "Gebaeude_Rest", "Gelaende/Gebaeude_Rest")):
        ziel = f"{SPIEL}/{ordner}"
        for p in importiere(os.path.join(BLENDER, fbx), ziel):
            m = unreal.load_asset(p)
            if isinstance(m, unreal.StaticMesh):
                zuweisen(m); a = ELL.spawn_actor_from_object(m, unreal.Vector(0, 0, 0)); a.set_actor_label(m.get_name()); a.set_folder_path(folder)


@schritt("Baeume")
def baeume():
    ziel = f"{SPIEL}/Baeume"; importiere(os.path.join(BLENDER, "baeume_varianten.fbx"), ziel)
    var = {"nadel": ["Fichte_1", "Fichte_2", "Fichte_3"], "laub": ["Laubbaum_11", "Laubbaum_12", "Laubbaum_13"]}
    meshes = {}
    for art, namen in var.items():
        meshes[art] = [mesh_laden(ziel, n) for n in namen]
        for m in meshes[art]:
            if m:
                zuweisen(m)
    zeilen = list(csv.DictReader(open(os.path.join(DATEN, "baeume.csv"))))
    for art in ("nadel", "laub"):
        for v in range(3):
            sel = [r for r in zeilen if r["art"] == art and int(r["variante"]) == v]; m = meshes[art][v]
            if not sel or not m:
                continue
            akt = ELL.spawn_actor_from_class(unreal.Actor, unreal.Vector(0, 0, 0)); akt.set_actor_label(f"Baeume_{art}_{v}"); akt.set_folder_path("Gelaende/Baeume")
            c = akt.add_component_by_class(unreal.InstancedStaticMeshComponent, False, unreal.Transform(), False)
            c.set_static_mesh(m); c.set_editor_property("num_custom_data_floats", 3)
            tf = [unreal.Transform(unreal.Vector(float(r["x_cm"]), float(r["y_cm"]), float(r["z_cm"])), unreal.Rotator(0, 0, -float(r["yaw_grad"])),
                                   unreal.Vector(float(r["scale_xy"]), float(r["scale_xy"]), float(r["scale_z"]))) for r in sel]
            idx = c.add_instances(tf, True, True)
            for i, r in zip(idx, sel):
                for k, key in enumerate(("r_lin", "g_lin", "b_lin")):
                    c.set_custom_data_value(i, k, float(r[key]), False)
            log(f"{art} Variante {v}: {len(sel)} Instanzen")


@schritt("Strassen und Baeche")
def strassen():
    n = 0
    for l in json.load(open(os.path.join(DATEN, "strassen.json"))):
        akt = ELL.spawn_actor_from_class(unreal.Actor, unreal.Vector(0, 0, 0)); akt.set_actor_label(f"{l['typ']}_{l['id']}_{n}"); akt.set_folder_path("Gelaende/" + ("Strassen" if l["typ"] == "roads" else "Gewaesser"))
        sp = akt.add_component_by_class(unreal.SplineComponent, False, unreal.Transform(), False)
        sp.set_spline_points([unreal.Vector(*p) for p in l["punkte_cm"]], unreal.SplineCoordinateSpace.WORLD, True); n += 1
    log(f"{n} Splines")


materialien(); haeuser(); sonstiges(); baeume(); strassen()
log("Fertig. Level speichern (Strg+S) und Ergebnis mit README_unreal.md pruefen.")
