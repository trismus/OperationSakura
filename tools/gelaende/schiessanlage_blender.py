"""Schiessanlage Oberwil-Lieli (300 m) in Blender 5.x: Schützenhaus H100 mit Schiessplattform und
Scheibenanlage. Voraussetzung: haeuser_baukasten_blender.py ist gelaufen (Haus H100 steht dann als Module; die Front ist dort schon Wand_Voll).
Ist noch das alte Einzelobjekt Haus_H100 vorhanden (Vorgaenger haeuser_blender.py), werden dessen Fassadenfenster entfernt.

Schützenhaus H100: Vorderfront zur Scheibenanlage: Betonplatte, Vordach (Blech) auf 5 Stützen,
11 Schiessstände im Abstand 1,5 m mit Schiessöffnung, Fensterbank, Matte, Auflagebock, Trennwände,
Nummernschild und Nummern, Fahnenmast mit Schweizer Fahne.
Scheibenanlage (E 2672672.7 / N 1242755, aus dem Luftbild gemessen, 305 m vom Haus): Betonwand 17,6 m,
11 Scheiben (1 m, Spiegel), Holzrahmen, Nummern, zwei rote Warnfahnen. Wand/Scheiben stehen quer zur
Schussrichtung. Die alten Marker bleiben im Viewport, sind aber nicht gerendert.
Quelle der Masse: Luftbild (Scheibenreihe) und Schweizer 300-m-Norm (11 Scheiben, 1,5 m Abstand) als Annahme."""
import bpy, json, math, bmesh
from mathutils import Vector

CE, CN = 2672500.0, 1243000.0
JSON = r"C:\Users\admin\Documents\OperationSakura\Gelaende\gebaeude\gebaeude_inventar.json"
SCHEIBEN_E, SCHEIBEN_N = 2672672.7, 1242755.0
rows = json.load(open(JSON, encoding="utf-8"))
h100 = [r for r in rows if r["id"] == "H100"][0]
terr = bpy.data.objects["Terrain"]; col = bpy.data.collections["04_Schiessanlage"]


def gz(x, y):
    r, l, n, i = terr.ray_cast((x, y, 200), (0, 0, -1), distance=400); return l.z if r else 0.0


def lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def mat(name, rgb, rough=0.8, metal=0.0):
    m = bpy.data.materials.get(name)
    if m:
        bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*[lin(c) for c in rgb], 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    return m


BET = mat("Beton", (.55, .55, .52), .95); BLE = mat("Blech", (.40, .43, .45), .45, .7); HOL = mat("Holz_Schiess", (.40, .26, .13), .7)
MAT = mat("Schiessmatte", (.12, .32, .14), .95); WEI = mat("Scheibe_weiss", (.85, .85, .82), .9); SCH = mat("Scheibe_schwarz", (.03, .03, .03), .8)
ROT = mat("Flagge_rot", (.75, .03, .03), .8); FEN = bpy.data.materials["Fenster"]
slots = [BET, BLE, HOL, MAT, WEI, SCH, ROT, FEN]; iB, iBL, iH, iM, iW, iS, iR, iF = range(8)
for n in [o.name for o in bpy.data.objects if o.name.startswith(("Schiessstand_Anlage", "Scheibenstand_Anlage", "Lanenr_", "Scheibennr_"))]:
    bpy.data.objects.remove(bpy.data.objects[n], do_unlink=True)


class Mb:
    """Mesh-Baukasten in einem lokalen Rahmen: a = seitlich (u), b = nach aussen (n), z = Höhe."""
    def __init__(s, ox, oy, ux, uy, nx, ny):
        s.o = (ox, oy); s.u = (ux, uy); s.n = (nx, ny); s.V = []; s.F = []; s.M = []

    def p(s, a, b, z):
        s.V.append((s.o[0] + s.u[0] * a + s.n[0] * b, s.o[1] + s.u[1] * a + s.n[1] * b, z)); return len(s.V) - 1

    def q(s, ids, m):
        s.F.append(ids); s.M.append(m)

    def box(s, a0, a1, b0, b1, z0, z1, m):
        c = [s.p(a, b, z) for z in (z0, z1) for a, b in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))]
        for f in ((0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
            s.q([c[i] for i in f], m)

    def slab(s, a0, a1, b0, b1, zb0, zb1, t, m):
        top = [s.p(a0, b0, zb0), s.p(a1, b0, zb0), s.p(a1, b1, zb1), s.p(a0, b1, zb1)]
        bot = [s.p(a0, b0, zb0 - t), s.p(a1, b0, zb0 - t), s.p(a1, b1, zb1 - t), s.p(a0, b1, zb1 - t)]
        s.q(top, m); s.q(bot[::-1], m)
        for i in range(4):
            j = (i + 1) % 4; s.q([top[i], top[j], bot[j], bot[i]], m)

    def quad(s, a0, a1, b, z0, z1, m):
        s.q([s.p(a0, b, z0), s.p(a1, b, z0), s.p(a1, b, z1), s.p(a0, b, z1)], m)

    def disc(s, a, b, z, r, m, n=20):
        c = s.p(a, b, z); ring = [s.p(a + r * math.cos(2 * math.pi * k / n), b, z + r * math.sin(2 * math.pi * k / n)) for k in range(n)]
        for k in range(n):
            s.q([c, ring[k], ring[(k + 1) % n]], m)

    def mast(s, a, b, z0, z1):
        m0 = [s.p(a + 0.06 * math.cos(2 * math.pi * k / 6), b + 0.06 * math.sin(2 * math.pi * k / 6), z0) for k in range(6)]
        m1 = [s.p(a + 0.04 * math.cos(2 * math.pi * k / 6), b + 0.04 * math.sin(2 * math.pi * k / 6), z1) for k in range(6)]
        for k in range(6):
            s.q([m0[k], m0[(k + 1) % 6], m1[(k + 1) % 6], m1[k]], iBL)

    def mesh(s, name):
        me = bpy.data.meshes.new(name); me.from_pydata(s.V, [], s.F); me.update()
        for p, m in zip(me.polygons, s.M):
            p.material_index = m
        for m in slots:
            me.materials.append(m)
        ob = bpy.data.objects.new(name, me); col.objects.link(ob); return ob


def text(name, txt, fr, a, b, z, size, m):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = txt; cu.size = size; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.extrude = 0.004
    ob = bpy.data.objects.new(name, cu); col.objects.link(ob)
    nx, ny = fr.n; phi = math.atan2(nx, -ny)
    ob.location = (fr.o[0] + fr.u[0] * a + nx * b, fr.o[1] + fr.u[1] * a + ny * b, z); ob.rotation_euler = (math.pi / 2, 0, phi); cu.materials.append(m)


# ---- Schützenhaus H100
rc = [(e - CE, n - CN) for e, n in h100["rechteck"]]; cx = sum(p[0] for p in rc) / 4; cy = sum(p[1] for p in rc) / 4
th = math.radians(h100["firstrichtung_grad"]); u = Vector((math.cos(th), math.sin(th))); v = Vector((-u.y, u.x))
L, B = h100["laenge_m"], h100["breite_m"]
S0 = Vector((SCHEIBEN_E - CE, SCHEIBEN_N - CN)); d = (S0 - Vector((cx, cy))).normalized()
n = v if v.dot(d) > 0 else -v
O = Vector((cx, cy)) + n * (B / 2)
zs = [gz(*(O + u * a + n * b)) for a in (-9, 0, 9) for b in (0.3, 3.5)]; zg = max(zs); zlow = min(zs) - 0.4; zp = zg + 0.2
S = Mb(O.x, O.y, u.x, u.y, n.x, n.y)
S.box(-9.8, 9.8, 0, 3.5, zlow, zp, iB)                                    # Betonplatte
zc = zp + 3.1; S.slab(-10.2, 10.2, -0.05, 4.0, zc + 0.55, zc - 0.1, 0.12, iBL)   # Vordach
for a in (-9.6, -4.8, 0, 4.8, 9.6):
    S.box(a - 0.08, a + 0.08, 3.7, 3.86, zp, zc - 0.1, iBL)               # Stützen
for i in range(11):
    a = (i - 5) * 1.5
    S.quad(a - 0.55, a + 0.55, 0.03, zp + 0.95, zp + 1.75, iF)            # Schiessöffnung
    S.box(a - 0.65, a + 0.65, 0, 0.25, zp + 0.88, zp + 0.95, iH)          # Fensterbank
    S.box(a - 0.45, a + 0.45, 0.9, 2.7, zp, zp + 0.02, iM)                # Matte
    S.box(a - 0.28, a + 0.28, 0.25, 0.65, zp, zp + 0.80, iH)              # Auflagebock
    S.box(a - 0.25, a + 0.25, 0.03, 0.045, zp + 2.05, zp + 2.55, iW)      # Nummernschild
for i in range(12):
    a = (i - 5.5) * 1.5; S.box(a - 0.025, a + 0.025, 0.05, 2.7, zp, zp + 1.2, iH)   # Trennwände
fa, fb = 11.4, 2.5; S.mast(fa, fb, zp, zp + 7.0)                          # Fahne
S.quad(fa - 1.6, fa - 0.06, fb, zp + 5.4, zp + 7.0, iR)
for off in (0.01, -0.01):
    S.quad(fa - 1.15, fa - 0.5, fb + off, zp + 6.0, zp + 6.4, iW); S.quad(fa - 0.95, fa - 0.7, fb + off, zp + 5.7, zp + 6.7, iW)
S.mesh("Schiessstand_Anlage")
for i in range(11):
    text("Lanenr_%d" % (i + 1), str(i + 1), S, (i - 5) * 1.5, 0.06, zp + 2.3, 0.30, SCH)
if "Haus_H100" in bpy.data.objects:
    hm = bpy.data.objects["Haus_H100"].data; bm = bmesh.new(); bm.from_mesh(hm); bm.faces.ensure_lookup_table(); dead = []
    for f in bm.faces:   # alte Fassadenfenster an der Front entfernen
        c = f.calc_center_median()
        if f.material_index in (2, 3) and (Vector((c.x, c.y)) - Vector((cx, cy))).dot(n) > B / 2 - 0.2:
            dead.append(f)
    bmesh.ops.delete(bm, geom=dead, context="FACES"); bm.to_mesh(hm); bm.free()

# ---- Scheibenanlage
m = -d; p = Vector((-d.y, d.x)); T = Mb(S0.x, S0.y, p.x, p.y, m.x, m.y)
gs = [gz(*(S0 + p * ((i - 5) * 1.5) + m * 0.2)) for i in range(11)]; zw = max(gs) + 1.3
for i in range(11):
    a = (i - 5) * 1.5; a0 = a - 0.75 - (0.55 if i == 0 else 0); a1 = a + 0.75 + (0.55 if i == 10 else 0)
    T.box(a0, a1, 0, 0.45, gs[i] - 0.5, zw, iB)                              # Betonwand
    T.box(a - 0.55, a - 0.47, 0.1, 0.18, zw, zw + 1.5, iH); T.box(a + 0.47, a + 0.55, 0.1, 0.18, zw, zw + 1.5, iH)   # Rahmen
    T.box(a - 0.5, a + 0.5, 0.12, 0.16, zw + 0.4, zw + 1.4, iW)              # Scheibe 1 m
    T.disc(a, 0.165, zw + 0.9, 0.30, iS); T.disc(a, 0.17, zw + 0.9, 0.13, iW)  # Spiegel
    T.box(a - 0.28, a + 0.28, -0.01, 0.005, zw - 0.9, zw - 0.35, iW)         # Nummernschild
for sgn in (-1, 1):   # Warnfahnen
    fa = sgn * 9.6; T.mast(fa, 0.8, gz(*(S0 + p * fa + m * 0.8)) - 0.3, zw + 4.0)
    T.quad(fa - 0.05, fa + 1.0 if sgn > 0 else fa - 1.0, 0.8, zw + 3.0, zw + 3.9, iR)
T.mesh("Scheibenstand_Anlage")
for i in range(11):
    text("Scheibennr_%d" % (i + 1), str(i + 1), T, (i - 5) * 1.5, -0.02, zw - 0.62, 0.28, SCH)
for nm, pos in (("Schiessstand_Linie", O + n * 3.5), ("Scheibenstand", S0)):   # Marker verschieben, nicht rendern
    o = bpy.data.objects[nm]; o.location = (pos.x, pos.y, gz(pos.x, pos.y) + 6); o.hide_render = True
