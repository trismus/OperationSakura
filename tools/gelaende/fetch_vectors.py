"""Holt swissTLM3D Strassen/Wege und Gewaesser fuer den Ausschnitt (Identify-API von api3.geo.admin.ch).
Ausgabe: data/roads.json, data/water.json (Pfad ggf. anpassen). Die Waldschicht ist ueber diese API nicht abfragbar."""
import json, urllib.request, urllib.parse
E0,N0,E1,N1=2671800,1242300,2673200,1243700
def ident(layer, env):
    q=dict(geometryType="esriGeometryEnvelope", geometry=env, imageDisplay="1400,1400,96", mapExtent=env, tolerance=0,
           layers=f"all:{layer}", sr=2056, returnGeometry="true", geometryFormat="geojson", lang="de")
    u="https://api3.geo.admin.ch/rest/services/all/MapServer/identify?"+urllib.parse.urlencode(q)
    return json.load(urllib.request.urlopen(u,timeout=60))["results"]
for name,layer in (("roads","ch.swisstopo.swisstlm3d-strassen"),("water","ch.swisstopo.swisstlm3d-gewaessernetz")):
    d={}
    for e in (E0,E0+700):          # in Viertel aufteilen wegen Ergebnis-Limit
        for n in (N0,N0+700):
            for f in ident(layer,f"{e},{n},{e+700},{n+700}"): d[f["id"]]=f
    json.dump(list(d.values()),open(f"/home/claude/work/data/{name}.json","w")); print(name,len(d))
