"""Baut aus dem Gebäudeinventar (gebaeude_inventar.json) detaillierte Häuser in Blender 5.x.
Pro Haus (Feld hinweis == ""): Wände, Satteldach/Walmdach/Flachdach, Kamin, Fenster, Tür,
Dachfarbe aus dem Luftbild (Objektfarbe). Gewächshäuser als Tunnel mit Folie.
Danach werden die alten Höhenraster-Klötze an diesen Stellen aus dem Objekt "Buildings" gelöscht.
Komplexe Gebäude (hinweis = "teilen?") bleiben vorerst als Klötze stehen.
Aufruf im Blender-Skripteditor; JSON-Pfad anpassen."""
import bpy, json, math, random, bmesh
import numpy as np
from mathutils import Vector

JSON = r"C:\Users\admin\Documents\OperationSakura\Gelaende\gebaeude\gebaeude_inventar.json"
CE, CN = 2672500.0, 1243000.0
DACH_DUNKEL = 0.56          # Luftbild-Mittelwert ist zu hell
rows = json.load(open(JSON, encoding="utf-8"))
terr = bpy.data.objects["Terrain"]


def gz(x, y):
    r, loc, n, i = terr.ray_cast((x, y, 200), (0, 0, -1), distance=400)
    return loc.z if r else None


def lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def mat(name, col, rough=0.8, spec=0.3, objcol=False):
    m = bpy.data.materials.get(name)
    if m:
        bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes["Principled BSDF"]
    bs.inputs["Roughness"].default_value = rough
    if "Specular IOR Level" in bs.inputs:
        bs.inputs["Specular IOR Level"].default_value = spec
    if objcol:   # Dachfarbe aus Objektfarbe mal Rauschen, mit Bump
        oi = nt.nodes.new("ShaderNodeObjectInfo"); tc = nt.nodes.new("ShaderNodeTexCoord"); nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 60; nz.inputs["Detail"].default_value = 6
        mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs["Factor"].default_value = 0.5
        bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.4
        nt.links.new(tc.outputs["Object"], nz.inputs["Vector"]); nt.links.new(oi.outputs["Color"], mx.inputs[6]); nt.links.new(nz.outputs["Color"], mx.inputs[7])
        nt.links.new(mx.outputs[2], bs.inputs["Base Color"]); nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], bs.inputs["Normal"])
    else:
        bs.inputs["Base Color"].default_value = (*col, 1)
    return m


putz = [mat("Putz_%d" % i, tuple(lin(v) for v in c), 0.9) for i, c in enumerate(
    [(.82, .80, .74), (.88, .86, .80), (.75, .72, .66), (.85, .78, .62), (.70, .68, .65), (.92, .91, .88)])]
dach = mat("Dach_Haus", (0.3, 0.15, 0.1), 0.7, 0.4, objcol=True)
fens = mat("Fenster", (0.03, 0.045, 0.06), 0.08, 0.8)
holz = mat("Tuer_Holz", (0.12, 0.07, 0.04), 0.6)
folie = mat("Folie_Gewaechshaus", (0.75, 0.78, 0.75), 0.35, 0.5)
fb = folie.node_tree.nodes["Principled BSDF"]; fb.inputs["Transmission Weight"].default_value = 0.6; fb.inputs["Alpha"].default_value = 0.75

col = bpy.data.collections["02_Gebaeude"]
for o in [o for o in bpy.data.objects if o.name.startswith("Haus_")]:
    bpy.data.objects.remove(o, do_unlink=True)
stat = {"gebaut": 0, "fenster": 0}
refined = []
for r in rows:
    if r["hinweis"]:
        continue
    rng = random.Random(r["id"])
    rc = [(e - CE, n - CN) for e, n in r["rechteck"]]
    cx = sum(p[0] for p in rc) / 4; cy = sum(p[1] for p in rc) / 4
    th = math.radians(r["firstrichtung_grad"]); u = (math.cos(th), math.sin(th)); v = (-u[1], u[0])
    L, B = r["laenge_m"], r["breite_m"]
    cs = [(cx + u[0] * a * L / 2 + v[0] * b * B / 2, cy + u[1] * a * L / 2 + v[1] * b * B / 2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    gzs = [gz(x, y) for x, y in cs]; gzs = [g if g is not None else r["boden_z"] for g in gzs]
    gm = r["boden_z"]; zmin = min(gzs) - 0.3
    first = gm + r["first_m"]; eave = gm + max(r["traufe_m"], 2.0)
    kat = r["kategorie"]; rt = r["dach"]
    V = []; F = []; M = []

    def P(x, y, z):
        V.append((x, y, z)); return len(V) - 1

    def Q(ids, m):
        F.append(ids); M.append(m)

    def Pl(a, b, z):
        return P(cx + u[0] * a + v[0] * b, cy + u[1] * a + v[1] * b, z)
    mp, MR, MW, MD, MF = 0, 1, 2, 3, 4
    if kat == "Gewaechshaus/Tunnel":
        h = max(min(r["first_m"], 4.0), 2.2); N = 8; base = min(gzs) - 0.1
        ring = [(math.cos(math.pi * k / N) * B / 2, base + math.sin(math.pi * k / N) * h) for k in range(N + 1)]
        ia = [Pl(-L / 2, b, z) for b, z in ring]; ib = [Pl(L / 2, b, z) for b, z in ring]
        for k in range(N):
            Q([ia[k], ib[k], ib[k + 1], ia[k + 1]], MF)
        Q(ia, MF); Q(ib[::-1], MF)
        objmat = [folie] * 5
    else:
        pitched = rt in ("Satteldach", "Walmdach", "Zeltdach/Komplex")
        hw = B / 2
        if pitched:
            rise = min(max(first - eave, 0.6), hw * 0.75); zt = first - rise
        else:
            zt = eave
        zt = max(zt, zmin + 2.2)
        top = zt + (0.25 if not pitched else 0)
        bot = [P(*cs[i], gzs[i] - 0.3) for i in range(4)]
        tp = [P(*cs[i], top) for i in range(4)]
        for i in range(4):
            j = (i + 1) % 4; Q([bot[i], bot[j], tp[j], tp[i]], mp)
        oh = 0.35
        if not pitched:
            Q([Pl(-L / 2, -hw, zt), Pl(L / 2, -hw, zt), Pl(L / 2, hw, zt), Pl(-L / 2, hw, zt)], MR)
        else:
            sl = rise / hw; zr = zt + rise
            if rt == "Satteldach":
                a0 = -L / 2 - oh * 0.6; a1 = L / 2 + oh * 0.6; bo = hw + oh; ze = zt - oh * sl
                Q([Pl(a0, -bo, ze), Pl(a1, -bo, ze), Pl(a1, 0, zr), Pl(a0, 0, zr)], MR)
                Q([Pl(a1, bo, ze), Pl(a0, bo, ze), Pl(a0, 0, zr), Pl(a1, 0, zr)], MR)
                Q([Pl(-L / 2, -hw, zt), Pl(-L / 2, hw, zt), Pl(-L / 2, 0, zr)], mp)
                Q([Pl(L / 2, hw, zt), Pl(L / 2, -hw, zt), Pl(L / 2, 0, zr)], mp)
            else:
                rl = max((L - B) / 2, 0.0) if rt == "Walmdach" else max((L - B) / 2 * 0.3, 0.0)
                bo = hw + oh; ao = L / 2 + oh; ze = zt - oh * sl
                c4 = [Pl(-ao, -bo, ze), Pl(ao, -bo, ze), Pl(ao, bo, ze), Pl(-ao, bo, ze)]
                if rl < 0.2:
                    pk = Pl(0, 0, zr)
                    for i in range(4):
                        Q([c4[i], c4[(i + 1) % 4], pk], MR)
                else:
                    r0 = Pl(-rl, 0, zr); r1 = Pl(rl, 0, zr)
                    Q([c4[0], c4[1], r1, r0], MR); Q([c4[1], c4[2], r1], MR); Q([c4[2], c4[3], r0, r1], MR); Q([c4[3], c4[0], r0], MR)
            if r["flaeche_m2"] > 60 and rt != "Zeltdach/Komplex":   # Kamin
                ca = rng.uniform(-L * 0.3, L * 0.3); zb = zr - 0.3; zc = zr + 0.9
                sq = ((-.3, -.3), (.3, -.3), (.3, .3), (-.3, .3))
                cc = [Pl(ca + aa, bb, zb) for aa, bb in sq]; cd = [Pl(ca + aa, bb, zc) for aa, bb in sq]
                for i in range(4):
                    Q([cc[i], cc[(i + 1) % 4], cd[(i + 1) % 4], cd[i]], mp)
                Q(cd, mp)
        door_wall = rng.randrange(4) if r["flaeche_m2"] > 35 else -1
        for i in range(4):   # Fenster und Tür
            j = (i + 1) % 4; p0 = Vector((*cs[i], 0)); p1 = Vector((*cs[j], 0)); d = p1 - p0; ln = d.length
            if ln < 3:
                continue
            dn = d / ln; nrm = Vector((dn.y, -dn.x, 0)); n_w = int((ln - 1.2) // 2.4)
            fl = max(1, int(round((zt - zmin) / 2.8)))
            for jx in range(max(n_w, 0)):
                t = (jx + 0.5) / n_w; pc = p0 + dn * (ln * t); gl = gzs[i] * (1 - t) + gzs[j] * t
                for f in range(fl):
                    zs = gl + 0.35 + f * 2.8 + 0.9
                    if f == 0 and door_wall == i and jx == n_w // 2:
                        a = pc - dn * 0.55 + nrm * 0.03; b = pc + dn * 0.55 + nrm * 0.03; z0 = gl + 0.3; z1 = gl + 2.3
                        if z1 < zt - 0.2:
                            Q([P(a.x, a.y, z0), P(b.x, b.y, z0), P(b.x, b.y, z1), P(a.x, a.y, z1)], MD); continue
                    if zs + 1.3 > zt - 0.25:
                        continue
                    a = pc - dn * 0.5 + nrm * 0.03; b = pc + dn * 0.5 + nrm * 0.03
                    Q([P(a.x, a.y, zs), P(b.x, b.y, zs), P(b.x, b.y, zs + 1.3), P(a.x, a.y, zs + 1.3)], MW); stat["fenster"] += 1
        objmat = [putz[rng.randrange(6)], dach, fens, holz, folie]
    me = bpy.data.meshes.new("Haus_" + r["id"]); me.from_pydata(V, [], F); me.update()
    for p, mm in zip(me.polygons, M):
        p.material_index = mm
    for m_ in objmat[:5]:
        me.materials.append(m_)
    ob = bpy.data.objects.new("Haus_" + r["id"], me); col.objects.link(ob)
    hx = r["dachfarbe_rgb"]; rgb = [int(hx[k:k + 2], 16) / 255 for k in (0, 2, 4)]
    ob.color = (lin(rgb[0]) * DACH_DUNKEL, lin(rgb[1]) * DACH_DUNKEL, lin(rgb[2]) * DACH_DUNKEL, 1)
    ob["id"] = r["id"]; ob["kategorie"] = kat; ob["dach"] = rt; ob["flaeche_m2"] = r["flaeche_m2"]
    refined.append((cx, cy, u, v, L, B)); stat["gebaut"] += 1

# alte Höhenraster-Klötze an diesen Stellen entfernen
bo = bpy.data.objects["Buildings"]; me = bo.data; bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table()
fc = np.array([(f.calc_center_median().x, f.calc_center_median().y) for f in bm.faces])
kill = np.zeros(len(fc), bool)
for cx, cy, u, v, L, B in refined:
    dx = fc[:, 0] - cx; dy = fc[:, 1] - cy
    kill |= (np.abs(dx * u[0] + dy * u[1]) < L / 2 + 1.2) & (np.abs(dx * v[0] + dy * v[1]) < B / 2 + 1.2)
bmesh.ops.delete(bm, geom=[f for f, k in zip(bm.faces, kill) if k], context="FACES")
bm.to_mesh(me); bm.free()
print(stat, "alte Faces entfernt:", int(kill.sum()), "übrig:", len(me.polygons))
