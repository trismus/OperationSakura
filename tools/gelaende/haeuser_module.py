"""Modulbaukasten Haeuser Oberwil-Lieli, Schritt 1 (ohne Blender): Inventar -> Typen -> Modulplatzierung.

Raster 2 m. Jedes Haus (hinweis == "") wird auf das Raster gelegt:
  Laenge  L' = 2*nL, Breite B' = 2*nB. Satteldach/Walmdach: Spannweite S = 2*nB in {6,8,...,16}.
  Geschosse: 2,8 m je Geschoss (1 bis 3), Sockel in 1-m-Stufen, wo das Gelaende abfaellt.
  Module (lokal: x entlang der Kante, y nach aussen, z hoch):
    Wand_Voll, Wand_Fenster, Wand_Tuer, Wand_Tor, Sockel (je 2 m breit),
    Sat_Mitte_S, Sat_Giebel_S, Walm_Mitte_S, Walm_Ende_S (S = 6..16),
    Flach_Platte, Attika, Kamin, Tunnel_Segment, Tunnel_Ende.
Ausgabe in Gelaende/oberwil-lieli/gebaeude/:
  haeuser_module.csv    eine Zeile pro Modul-Instanz (Weltkoordinaten Blender, Meter)
  haeuser_typen.csv     eine Zeile pro Haus: Typ, Raster, Abweichung zur echten Groesse
Koordinaten: Blender (m, Mitte = 0, Z = Hoehe - 500). Unreal: x*100, -y*100, z*100."""
import json, csv, math, os, random
import numpy as np
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Gelaende", "oberwil-lieli")
OUT = os.path.join(ROOT, "gebaeude")
CE, CN = 2672500.0, 1243000.0
LO, HI = 494.09, 615.20
BAY, STOREY, PITCH = 2.0, 2.8, 0.625           # Raster, Geschosshoehe, tan(32 Grad)
SPANS = (6, 8, 10, 12, 14, 16)
SCHEIBEN = (2672672.7 - CE, 1242755.0 - CN)      # Scheibenanlage (Blender-Meter), fuer das Schuetzenhaus H100
rows = [r for r in json.load(open(os.path.join(OUT, "gebaeude_inventar.json"), encoding="utf-8")) if r["hinweis"] == ""]
hm = np.asarray(Image.open(os.path.join(ROOT, "heightmap_2017_16bit.png"))).astype("float32"); HN = hm.shape[0]


def gz(x, y):
    j = int(np.clip((x + 700) / 1400 * (HN - 1) + 0.5, 0, HN - 1)); i = int(np.clip((700 - y) / 1400 * (HN - 1) + 0.5, 0, HN - 1))
    return LO + hm[i, j] / 65535 * (HI - LO) - 500


def lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


PUTZ = [(.82, .80, .74), (.88, .86, .80), (.75, .72, .66), (.85, .78, .62), (.70, .68, .65), (.92, .91, .88)]
mods = []; typen = []


def add(haus, modul, x, y, z, yaw, sx=1.0, sy=1.0, sz=1.0, **kw):
    mods.append(dict(haus=haus, modul=modul, x=round(x, 3), y=round(y, 3), z=round(z, 3), yaw_grad=round(yaw % 360, 2), sx=sx, sy=sy, sz=sz))


for r in rows:
    hid = r["id"]; rng = random.Random(hid)
    rc = [(e - CE, n - CN) for e, n in r["rechteck"]]; cx = sum(p[0] for p in rc) / 4; cy = sum(p[1] for p in rc) / 4
    th = r["firstrichtung_grad"]; t = math.radians(th); u = np.array([math.cos(t), math.sin(t)]); v = np.array([-u[1], u[0]])
    L, B = r["laenge_m"], r["breite_m"]; kat = r["kategorie"]; dach = r["dach"]
    putz = [lin(c) for c in PUTZ[rng.randrange(6)]]; hx = r["dachfarbe_rgb"]; dc = [lin(int(hx[k:k + 2], 16) / 255) * 0.56 for k in (0, 2, 4)]
    C = np.array([cx, cy])
    if kat.startswith("Gewaechs"):                  # Tunnel aus 3-m-Segmenten
        n = max(1, round(L / 3.0)); Lp = 3.0 * n; h = min(max(r["first_m"], 2.2), 4.5)
        sy_, sz_ = B / 10.0, h / 3.5
        for k in range(n):
            p = C + u * (-Lp / 2 + 1.5 + 3 * k); add(hid, "Tunnel_Segment", p[0], p[1], gz(*p) - 0.1, th, 1, sy_, sz_)
        for sg in (1, -1):
            p = C + u * sg * Lp / 2; add(hid, "Tunnel_Ende", p[0], p[1], gz(*p) - 0.1, th if sg > 0 else th + 180, 1, sy_, sz_)
        typen.append([hid, "Tunnel", n, "-", 1, round(Lp, 1), round(B, 1), round(abs(Lp / L - 1) * 100), round(abs(B / B - 1) * 100), len([m for m in mods if m["haus"] == hid]), ""]); continue
    klein = kat.startswith("Klein") or r["flaeche_m2"] < 40
    roof = "Flach" if (klein or dach == "Flachdach") else ("Sat" if dach == "Satteldach" else "Walm")
    nL = max(2, round(L / BAY)); nB = max(2, round(B / BAY))
    if roof != "Flach":
        S = min(max(nB * 2, SPANS[0]), SPANS[-1]); nB = S // 2; nL = max(nL, nB)
    else:
        S = 0
    Hx, Hy = float(nL), float(nB); front = None
    if hid == "H100":                              # Schuetzenhaus: Front zur Scheibenanlage buendig mit der Schiessplattform
        d = np.array(SCHEIBEN) - C; d /= np.linalg.norm(d); front = v if v.dot(d) > 0 else -v; C = C - front * (Hy - B / 2)
    # Gelaende unter dem Grundriss
    ring = [C + u * a + v * b for a in (-Hx, 0, Hx) for b in (-Hy, 0, Hy)]; gs = [gz(*p) for p in ring]; zf = max(gs) + 0.2
    rise = (S / 2) * PITCH if roof != "Flach" else 0.0
    eave = (r["first_m"] - rise) if roof != "Flach" else r["first_m"]
    ns = 1 if klein else int(min(max(round(eave / STOREY), 1), 3)); ze = zf + ns * STOREY
    # Waende: 4 Kanten, aussen = Normale n_out, Winkel yaw = Winkel(n_out) - 90
    door_edge = rng.choice([+1, -1]); door_k = nL // 2
    edges = [(+1, "L"), (-1, "L"), (+1, "E"), (-1, "E")]
    for sg, kind in edges:
        if kind == "L":
            nout = v * sg; yaw = th if sg > 0 else th + 180; cnt = nL; half = Hy; tang = u
        else:
            nout = u * sg; yaw = th - 90 if sg > 0 else th + 90; cnt = nB; half = Hx; tang = v
        for k in range(cnt):
            off = -cnt + 1 + 2 * k; p = C + tang * off + nout * half
            corner = k in (0, cnt - 1)
            for i in range(ns):
                m = "Wand_Fenster" if (not corner and cnt >= 3) else "Wand_Voll"
                if klein: m = "Wand_Voll"
                if i == 0 and kind == "L" and sg == door_edge and k == door_k and not klein: m = "Wand_Tuer"
                if i == 0 and klein and kind == "E" and sg == 1 and k == cnt // 2 and r["flaeche_m2"] >= 18: m = "Wand_Tor"
                if front is not None and sg > 0 and kind == "L" and np.allclose(nout, front): m = "Wand_Voll"
                if front is not None and sg < 0 and kind == "L" and np.allclose(nout, front): m = "Wand_Voll"
                add(hid, m, p[0], p[1], zf + i * STOREY, yaw)
            g = gz(*p); kk = int(min(max(math.ceil(zf - g + 0.1), 0), 4))
            for j in range(kk):
                add(hid, "Sockel", p[0], p[1], zf - (j + 1) * 1.0, yaw)
    # Dach
    if roof == "Sat":
        for k in range(nL):
            p = C + u * (-nL + 1 + 2 * k); add(hid, f"Sat_Mitte_{S}", p[0], p[1], ze, th)
        for sg in (1, -1):
            p = C + u * sg * Hx; add(hid, f"Sat_Giebel_{S}", p[0], p[1], ze, th if sg > 0 else th + 180)
    elif roof == "Walm":
        s_ = S // 2; mid = nL - s_
        for k in range(max(mid, 0)):
            p = C + u * (-mid + 1 + 2 * k); add(hid, f"Walm_Mitte_{S}", p[0], p[1], ze, th)
        for sg in (1, -1):
            p = C + u * sg * mid; add(hid, f"Walm_Ende_{S}", p[0], p[1], ze, th if sg > 0 else th + 180)
    else:
        for a in range(nL):
            for b in range(nB):
                p = C + u * (-nL + 1 + 2 * a) + v * (-nB + 1 + 2 * b); add(hid, "Flach_Platte", p[0], p[1], ze, th)
        for sg, kind in edges:
            cnt = nL if kind == "L" else nB; half = Hy if kind == "L" else Hx; tang = u if kind == "L" else v; nout = (v if kind == "L" else u) * sg
            yaw = (th if sg > 0 else th + 180) if kind == "L" else (th - 90 if sg > 0 else th + 90)
            for k in range(cnt):
                p = C + tang * (-cnt + 1 + 2 * k) + nout * half; add(hid, "Attika", p[0], p[1], ze, yaw)
    if roof != "Flach" and r["flaeche_m2"] > 60:
        mid = (nL if roof == "Sat" else nL - S // 2)
        if mid >= 2:
            p = C + u * (rng.randrange(-mid // 2, mid // 2 + 1) * 1.0); add(hid, "Kamin", p[0], p[1], ze + rise - 0.5, th)
    for m in mods[-0:]:
        pass
    typen.append([hid, {"Sat": "Satteldach", "Walm": "Walmdach", "Flach": "Flachdach"}[roof] + ("-Klein" if klein else ""), nL, nB, ns, nL * 2, nB * 2,
                  round(abs(nL * 2 / L - 1) * 100), round(abs(nB * 2 / B - 1) * 100), 0, "front" if front is not None else ""])
    # Farben pro Haus (alle Module des Hauses gleich)
cols = {r["id"]: None for r in rows}
for r in rows:
    rng = random.Random(r["id"]); pc = [lin(c) for c in PUTZ[rng.randrange(6)]]; hx = r["dachfarbe_rgb"]
    cols[r["id"]] = pc + [lin(int(hx[k:k + 2], 16) / 255) * 0.56 for k in (0, 2, 4)]
with open(os.path.join(OUT, "haeuser_module.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["haus", "modul", "x", "y", "z", "yaw_grad", "sx", "sy", "sz", "putz_r", "putz_g", "putz_b", "dach_r", "dach_g", "dach_b"])
    for m in mods:
        w.writerow([m["haus"], m["modul"], m["x"], m["y"], m["z"], m["yaw_grad"], m["sx"], round(m["sy"], 4), round(m["sz"], 4)] + [round(c, 4) for c in cols[m["haus"]]])
cnt = {}
for m in mods: cnt[m["haus"]] = cnt.get(m["haus"], 0) + 1
for t_ in typen: t_[9] = cnt.get(t_[0], 0)
with open(os.path.join(OUT, "haeuser_typen.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["haus", "typ", "n_laenge", "n_breite", "geschosse", "laenge_raster_m", "breite_raster_m", "abw_laenge_pct", "abw_breite_pct", "module", "hinweis"]); w.writerows(typen)
used = sorted({m["modul"] for m in mods})
print(len(rows), "Haeuser,", len(mods), "Module,", len(used), "verschiedene Modultypen")
dl = [t_[7] for t_ in typen if t_[1] != "Tunnel"]; db = [t_[8] for t_ in typen if t_[1] != "Tunnel"]
print("Abweichung Laenge: mittel %.0f%% max %.0f%%, Breite: mittel %.0f%% max %.0f%%" % (np.mean(dl), max(dl), np.mean(db), max(db)))
print(used)
