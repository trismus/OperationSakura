"""Gebäudeinventar Oberwil-Lieli: zerlegt die Gebäudemaske in Einzelhäuser und misst sie aus.
Eingabe: dem_0.5.npy, dsm_0.5.npy, ortho_5600.png (data/). Ausgabe: gebaeude_inventar.csv/.json/.geojson, Karte."""
import numpy as np, cv2, json, csv, math, os
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS=None
D="data"; OUT="gebaeude"; os.makedirs(OUT,exist_ok=True)
E0,N0,E1,N1=2671800,1242300,2673200,1243700; CE,CN=(E0+E1)/2,(N0+N1)/2; ZB=500.0; R=0.5
dem=np.load(f"{D}/dem_0.5.npy"); dsm=np.load(f"{D}/dsm_0.5.npy")
ortho=np.asarray(Image.open(f"{D}/ortho_5600.png").convert("RGB").reduce(2)).astype("float32")
ndsm=np.clip(dsm-dem,0,60); gy,gx=np.gradient(dsm,R); rough=ndi.uniform_filter(np.hypot(gx,gy),5)
exg=ndi.uniform_filter(2*ortho[...,1]-ortho[...,0]-ortho[...,2],5)
bld=(ndsm>2.5)&(rough<1.0)&(exg<18); bld=ndi.binary_opening(bld,iterations=2)
lab,n=ndi.label(bld); sz=ndi.sum(bld,lab,range(1,n+1)); keep=np.where(sz>=100)[0]+1
slope=np.degrees(np.arctan(np.hypot(*np.gradient(ndi.gaussian_filter(dsm,1.0),R))))
SL=(E0+672.0+0, 0)  # placeholder
SCHIESSSTAND=(2672405,1242907); SCHEIBEN=(2672670,1242762)
rows=[]; geo=[]
for k in keep:
    m=(lab==k); ys,xs=np.nonzero(m); area=m.sum()*R*R
    cnts,_=cv2.findContours(m.astype("uint8"),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    c=max(cnts,key=cv2.contourArea); (cx,cy),(w,h),ang=cv2.minAreaRect(c)
    box=cv2.boxPoints(((cx,cy),(w,h),ang)); e0=box[1]-box[0]; e1=box[2]-box[1]
    ev=e0 if np.hypot(*e0)>=np.hypot(*e1) else e1; L=float(np.hypot(*ev))*R; B=float(min(np.hypot(*e0),np.hypot(*e1)))*R
    uxi,uyi=ev/np.hypot(*ev)   # Firstrichtung im Bild (y nach unten)
    orient=math.degrees(math.atan2(-uyi,uxi))%180   # 0 = Ost, gegen Uhrzeigersinn (E/N)
    hull=cv2.convexHull(c); solid=cv2.contourArea(c)/max(cv2.contourArea(hull),1)
    appr=cv2.approxPolyDP(c,1.5,True)[:,0,:]
    E=E0+cx*R; N=N1-cy*R
    gz=float(np.median(dem[m]))
    er=ndi.binary_erosion(m,iterations=2); er=er if er.sum()>20 else m
    hh=(dsm[er]-gz)
    eave,ridge,mean=np.percentile(hh,8),np.percentile(hh,97),hh.mean()
    steep=float((slope[er]>12).mean())
    # Firstlänge: Anteil der Hauptachse, auf der das Dach im obersten Fünftel der Dachhöhe liegt
    th=eave+0.8*(ridge-eave); top=er&(dsm-gz>=th)
    ty,tx=np.nonzero(top)
    if len(tx)>5:
        ux,uy=uxi,uyi
        pr=(tx-cx)*ux+(ty-cy)*uy; ridge_len=(pr.max()-pr.min())*R
    else: ridge_len=0.0
    rl=ridge_len/max(L,0.1)
    if ridge-eave<1.2 or steep<0.25: roof="Flachdach"
    elif rl>0.75: roof="Satteldach"
    elif rl>0.3: roof="Walmdach"
    else: roof="Zeltdach/Komplex"
    col=ortho[m].mean(0).astype(int); col=tuple(int(v) for v in col)
    sat=(max(col)-min(col))/max(max(col),1); lum=sum(col)/3
    if L/max(B,0.1)>2.2 and 4<=B<=16 and ridge-eave<3.5 and (sat<0.22 or lum>150): kat="Gewaechshaus/Tunnel"; roof="Tunnel/Folie"
    elif area<40: kat="Kleinbau/Garage"
    elif area<=350 and solid>0.80: kat="Wohnhaus/Nebengebaeude"
    elif area<=350: kat="Wohnhaus (Anbau)"
    else: kat="Grossbau/Komplex"
    flag="teilen?" if (kat!="Gewaechshaus/Tunnel" and (area>300 or solid<0.80)) else ""
    d_st=math.hypot(E-SCHIESSSTAND[0],N-SCHIESSSTAND[1]); d_sc=math.hypot(E-SCHEIBEN[0],N-SCHEIBEN[1])
    rows.append(dict(E=round(E,1),N=round(N,1),x=round(E-CE,1),y=round(N-CN,1),boden_z=round(gz-ZB,2),
        flaeche_m2=round(area,1),laenge_m=round(L,1),breite_m=round(B,1),firstrichtung_grad=round(orient,0),
        traufe_m=round(float(eave),1),first_m=round(float(ridge),1),dach=roof,dachfarbe_rgb="%02x%02x%02x"%col,
        kategorie=kat,kompaktheit=round(solid,2),hinweis=flag,abstand_schiessstand_m=round(d_st),abstand_scheiben_m=round(d_sc),
        rechteck=[[round(E0+float(p[0])*R,2),round(N1-float(p[1])*R,2)] for p in box],ecken=[[round(E0+float(p[0])*R,1),round(N1-float(p[1])*R,1)] for p in appr]))
rows.sort(key=lambda r:(r["E"]//1,-r["N"]))
rows.sort(key=lambda r:(-r["N"],r["E"]))
for i,r in enumerate(rows,1): r["id"]="H%03d"%i
ords=["id"]+[k for k in rows[0] if k not in("id","ecken","rechteck")]
with open(f"{OUT}/gebaeude_inventar.csv","w",newline="",encoding="utf-8") as f:
    wr=csv.DictWriter(f,fieldnames=ords,delimiter=";",extrasaction="ignore"); wr.writeheader(); [wr.writerow(r) for r in rows]
json.dump(rows,open(f"{OUT}/gebaeude_inventar.json","w"),ensure_ascii=False,indent=1)
json.dump({"type":"FeatureCollection","crs":{"type":"name","properties":{"name":"EPSG:2056"}},"features":[
 {"type":"Feature","properties":{k:v for k,v in r.items() if k not in("ecken","rechteck")},"geometry":{"type":"Polygon","coordinates":[r["ecken"]+[r["ecken"][0]]]}} for r in rows]},
 open(f"{OUT}/gebaeude_inventar.geojson","w"))
# Karte
big=Image.open(f"{D}/ortho_5600.png").convert("RGB"); S=4
dr=ImageDraw.Draw(big)
try: fnt=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",34)
except: fnt=None
for r in rows:
    pts=[((e-E0)*S,(N1-nn)*S) for e,nn in r["ecken"]]
    dr.polygon(pts,outline=(255,40,40),width=5)
    dr.text((np.mean([p[0] for p in pts])+10,np.mean([p[1] for p in pts])-40),r["id"],fill=(255,255,0),font=fnt,stroke_width=3,stroke_fill=(0,0,0))
big.resize((2800,2800),Image.LANCZOS).save(f"{OUT}/gebaeude_karte.jpg",quality=88)
print(len(rows),"Gebäude")
import collections
print(collections.Counter(r["dach"] for r in rows)); print(collections.Counter(r["kategorie"] for r in rows)); print(sum(1 for r in rows if r["hinweis"]),"zu prüfen")
