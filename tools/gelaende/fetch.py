import json, sys, urllib.request, concurrent.futures as cf, os
OUT = sys.argv[1]
BBOX = "8.37,47.325,8.41,47.352"
def items(coll):
    url = f"https://data.geo.admin.ch/api/stac/v0.9/collections/{coll}/items?bbox={BBOX}&limit=100"
    return json.load(urllib.request.urlopen(url, timeout=30))["features"]
want = {(2671,1242),(2671,1243),(2672,1242),(2672,1243),(2673,1242),(2673,1243)}
jobs = []
for coll, key in (("ch.swisstopo.swissalti3d","_0.5_2056"),("ch.swisstopo.swisssurface3d-raster","_0.5_2056")):
    best = {}
    for f in items(coll):
        parts = f["id"].split("_"); year = int(parts[1]); e,n = map(int, parts[2].split("-"))
        if (e,n) in want and (e,n) not in best or (e,n) in want and year > best[(e,n)][0]:
            best[(e,n)] = (year, f)
    for (e,n),(y,f) in best.items():
        for k,a in f["assets"].items():
            if key in k and k.endswith(".tif"):
                jobs.append((a["href"], os.path.join(OUT, k)))
def get(j):
    urllib.request.urlretrieve(*j); return j[1], os.path.getsize(j[1])
with cf.ThreadPoolExecutor(6) as ex:
    for r in ex.map(get, jobs): print(r)
