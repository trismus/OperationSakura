"""Bereitet die Gelaendedaten Oberwil-Lieli fuer Unreal Engine 5 vor (laeuft ohne Blender).
Erzeugt in Gelaende/oberwil-lieli/unreal/:
  landscape/heightmap_1009.r16      16 Bit Rohdaten (little endian) fuer 'Import from File'
  landscape/schicht_*.png           8 Bit Gewichtskarten (1009 px): Gras, Stoppel, Acker, Wald, Strasse
  landscape/landscape_parameter.json  Scale/Location fuer den Landscape-Actor
  baeume.csv                        11465 Baeume in Unreal-Koordinaten (cm)
  strassen.json                     Strassen und Baeche als Polylinien (cm, mit Hoehe)
  haeuser_module.csv                10727 Hausmodule in Unreal-Koordinaten (aus gebaeude/haeuser_module.csv, Skript haeuser_module.py)
Koordinaten: Blender (1 Einheit = 1 m, X Ost, Y Nord, Z = Hoehe - 500 m) -> Unreal (cm, Y gespiegelt):
  x_ue = x*100, y_ue = -y*100, z_ue = z*100."""
import numpy as np, json, csv, os, random
from PIL import Image
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","Gelaende","oberwil-lieli")
OUT=os.path.join(ROOT,"unreal"); os.makedirs(OUT+"/landscape",exist_ok=True)
LO,HI=494.09,615.20           # Hoehenmodell: 0 = 494.09 m, 65535 = 615.20 m (ue-Rohwert)
SIZE=1400.0; N=1009           # 1400 m Kantenlaenge, 1009 Stuetzpunkte
# --- Landscape
h=np.asarray(Image.open(f"{ROOT}/heightmap_1009_16bit.png")).astype("<u2")
h.tofile(f"{OUT}/landscape/heightmap_1009.r16")
quads=N-1; sxy=SIZE/quads*100.0
zs=(HI-LO)*100*128/65535.0                     # UE: Hoehe = (Wert-32768)/128 * ZScale
z_v0=(LO-500)*100.0                            # Welt-Z des Rohwerts 0 (Blender-Nullpunkt = 500 m)
loc_z=z_v0+256.0*zs
json.dump({"hinweis":"Landscape > Manage > New > Import from File","heightmap":"heightmap_1009.r16 (16 Bit, little endian) oder die PNG",
  "resolution":"1009 x 1009","quads_pro_section":63,"sections_pro_component":"1x1","components":"16 x 16",
  "scale":{"x":round(sxy,4),"y":round(sxy,4),"z":round(zs,4)},"location_cm":{"x":-SIZE/2*100,"y":-SIZE/2*100,"z":round(loc_z,2)},
  "gelaende_mitte_lv95":{"E":2672500,"N":1243000},"hoehe_m_ue_meer":{"roh_0":LO,"roh_65535":HI},
  "ausrichtung":"Pixel 0,0 = Nordwest-Ecke = Unreal (-70000, -70000); Norden zeigt nach -Y"},
  open(f"{OUT}/landscape/landscape_parameter.json","w"),indent=1,ensure_ascii=False)
def save(a,name): Image.fromarray(np.clip(a,0,255).astype("uint8"),"L").resize((N,N),Image.BILINEAR).save(f"{OUT}/landscape/schicht_{name}.png")
gsp=np.asarray(Image.open(f"{ROOT}/landcover_gsp_2048.png").convert("RGB")); wald=np.asarray(Image.open(f"{ROOT}/landcover_wald_2048.png").convert("L"))
mk=np.asarray(Image.open(f"{ROOT}/maske_gebaeude_wald_strassen_1009.png").convert("RGB"))
save(gsp[...,0],"gras"); save(gsp[...,1],"stoppel"); save(gsp[...,2],"acker"); save(wald,"wald")
Image.fromarray(mk[...,2],"L").save(f"{OUT}/landscape/schicht_strasse.png")
# --- Baeume
P=np.load(f"{ROOT}/baumpositionen.npy"); rnd=random.Random(42)
with open(f"{OUT}/baeume.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["art","variante","x_cm","y_cm","z_cm","yaw_grad","scale_xy","scale_z","r_lin","g_lin","b_lin"])
    for x,y,z,hh,con,r,g,b in P:
        s=hh/10.0; w.writerow(["nadel" if con>0.5 else "laub",rnd.randrange(3),round(x*100,1),round(-y*100,1),round(z*100,1),
                              round(rnd.uniform(0,360),1),round(s*rnd.uniform(0.85,1.2),3),round(s,3),round(r,4),round(g,4),round(b,4)])
# --- Strassen / Baeche
hm=np.asarray(Image.open(f"{ROOT}/heightmap_2017_16bit.png")).astype("float32"); H=hm.shape[0]
def zat(x,y):   # x,y Blender-Meter (Mitte = 0)
    j=int(np.clip((x+700)/1400*(H-1)+0.5,0,H-1)); i=int(np.clip((700-y)/1400*(H-1)+0.5,0,H-1)); return LO+hm[i,j]/65535*(HI-LO)-500
g=json.load(open(f"{ROOT}/swisstlm3d_strassen_gewaesser.geojson.json")); res=[]
for typ in ("roads","water"):
    for ft in g[typ]:
        gm=ft["geometry"]; c=gm["coordinates"]
        lines=c if gm["type"]=="MultiLineString" else [poly[0] for poly in c] if gm["type"]=="MultiPolygon" else [c]   # Polygone: Aussenring
        for ln in lines:
            pts=[[round((e-2672500)*100,1),round(-(n-1243000)*100,1),round(float(zat(e-2672500,n-1243000))*100+5,1)] for e,n in ln]
            res.append({"typ":typ,"id":ft["featureId"],"objektart":ft["properties"].get("objektart"),"belagsart":ft["properties"].get("belagsart"),"punkte_cm":pts})
json.dump(res,open(f"{OUT}/strassen.json","w"))
# --- Hausmodule (Modulbaukasten): Blender-Meter -> Unreal-cm, Yaw gespiegelt
mod=list(csv.DictReader(open(f"{ROOT}/gebaeude/haeuser_module.csv",encoding="utf-8")))
with open(f"{OUT}/haeuser_module.csv","w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["haus","modul","x_cm","y_cm","z_cm","yaw_grad","sx","sy","sz","putz_r","putz_g","putz_b","dach_r","dach_g","dach_b"])
    for r in mod:
        w.writerow([r["haus"],r["modul"],round(float(r["x"])*100,1),round(-float(r["y"])*100,1),round(float(r["z"])*100,1),round(-float(r["yaw_grad"])%360,2),
                    r["sx"],r["sy"],r["sz"],r["putz_r"],r["putz_g"],r["putz_b"],r["dach_r"],r["dach_g"],r["dach_b"]])
print("Module",len(mod))
print("Landscape",json.load(open(f"{OUT}/landscape/landscape_parameter.json"))["scale"],"| Baeume",len(P),"| Linien",len(res))
