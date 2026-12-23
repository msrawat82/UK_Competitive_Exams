"""Build assets/content/uk_map.json – simplified district outlines of Uttarakhand.

Source: DataMeet maps, Census 2011 districts (CC BY 2.5 India):
  https://raw.githubusercontent.com/datameet/maps/master/website/docs/data/geojson/dists11.geojson
Usage:
  python3 -I tool/build_map.py <dists11.geojson> assets/content/uk_map.json 0.003
Keeps the 13 Uttarakhand districts, simplifies each outline (Douglas–Peucker),
projects to x = lon·cos 30°, y = −lat and scales to 0–1.
"""
import json
import math
import sys

src, out = sys.argv[1], sys.argv[2]
IDS = {"Almora": "almora", "Bageshwar": "bageshwar", "Chamoli": "chamoli", "Champawat": "champawat", "Dehradun": "dehradun",
       "Garhwal": "pauri", "Hardwar": "haridwar", "Nainital": "nainital", "Pithoragarh": "pithoragarh",
       "Rudraprayag": "rudraprayag", "Tehri Garhwal": "tehri", "Udham Singh Nagar": "usnagar", "Uttarkashi": "uttarkashi"}
TOL = float(sys.argv[3]) if len(sys.argv) > 3 else 0.004
# A name goes at its district's area centre, except where that falls on a border
# (curved districts): there it is placed by hand, well inside the district.
LABELS = {"dehradun": [0.099, 0.3844]}

def dp(pts, tol):
    if len(pts) < 3:
        return pts
    a, b = pts[0], pts[-1]
    dx, dy = b[0]-a[0], b[1]-a[1]
    L = math.hypot(dx, dy) or 1e-12
    best, idx = -1, 0
    for i in range(1, len(pts)-1):
        p = pts[i]
        d = abs(dy*p[0] - dx*p[1] + b[0]*a[1] - b[1]*a[0]) / L
        if d > best:
            best, idx = d, i
    if best > tol:
        return dp(pts[:idx+1], tol)[:-1] + dp(pts[idx:], tol)
    return [a, b]

d = json.load(open(src))
lat0 = 30.0
kx = math.cos(math.radians(lat0))
rings = {}
for f in [f for f in d["features"] if f["properties"]["ST_NM"] == "Uttarakhand"]:
    ring = f["geometry"]["coordinates"][0]
    pts = [(lon*kx, -lat) for lon, lat in ring]
    # split closed ring in two halves so DP keeps shape
    h = len(pts)//2
    s = dp(pts[:h+1], TOL)[:-1] + dp(pts[h:], TOL)
    rings[IDS[f["properties"]["DISTRICT"]]] = s
xs = [p[0] for r in rings.values() for p in r]; ys = [p[1] for r in rings.values() for p in r]
minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
span = max(maxx-minx, maxy-miny)
res = {"aspect": round((maxx-minx)/(maxy-miny), 4), "source": "District boundaries: DataMeet (Census 2011), CC BY 2.5 India", "districts": {}}
for k, r in rings.items():
    norm = [[round((x-minx)/(maxx-minx), 4), round((y-miny)/(maxy-miny), 4)] for x, y in r]
    # area-weighted centroid
    A = cx = cy = 0
    for (x1, y1), (x2, y2) in zip(norm, norm[1:] + norm[:1]):
        c = x1*y2 - x2*y1; A += c; cx += (x1+x2)*c; cy += (y1+y2)*c
    A /= 2
    res["districts"][k] = {"points": norm, "label": LABELS.get(k, [round(cx/(6*A), 4), round(cy/(6*A), 4)])}
    print(k, len(r))
json.dump(res, open(out, "w"), separators=(",", ":"))
