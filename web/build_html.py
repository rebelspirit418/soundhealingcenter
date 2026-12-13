"""Inline libs + data into a single offline-capable index.html."""
import json, os, sys
root = os.path.dirname(os.path.abspath(__file__))
nm = sys.argv[1] if len(sys.argv) > 1 else os.path.join(root, "..", "node_modules")
rd = lambda p: open(os.path.join(nm, p), encoding="utf-8").read()
t = open(os.path.join(root, "template.html"), encoding="utf-8").read()
data = json.load(open(os.path.join(root, "..", "data", "centers.json"), encoding="utf-8"))
parts = {
 "/*LEAFLET_CSS*/": rd("leaflet/dist/leaflet.css"),
 "/*CLUSTER_CSS*/": rd("leaflet.markercluster/dist/MarkerCluster.css"),
 "/*LEAFLET_JS*/": rd("leaflet/dist/leaflet.js"),
 "/*CLUSTER_JS*/": rd("leaflet.markercluster/dist/leaflet.markercluster.js"),
 "/*TOPO_JS*/": rd("topojson-client/dist/topojson-client.min.js"),
 "/*DATA*/": json.dumps(data, ensure_ascii=False).replace("</", "<\\/"),
 "/*WORLD*/": rd("world-atlas/countries-50m.json"),
}
for k, v in parts.items():
    assert k in t, k
    t = t.replace(k, v)
out = os.path.join(root, "..", "app", "index.html")
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, "w", encoding="utf-8").write(t)
print("index.html", round(len(t.encode()) / 1024), "KB")
