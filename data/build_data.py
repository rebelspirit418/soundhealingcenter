"""Build centers.json / centers.csv from records.py (city-level geocoding, offline)."""
import csv, json, hashlib, math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from records import R, EXTRA, COUNTRY, COUNTRY_EXTRA
COUNTRY.update(COUNTRY_EXTRA)
import geonamescache

gc = geonamescache.GeonamesCache()
cities = gc.get_cities().values()
countries = {k: v["name"] for k, v in gc.get_countries().items()}
countries["HK"] = "Hong Kong"
best = {}
for c in cities:
    for nm in [c["name"]] + [a for a in c.get("alternatenames", []) if a.isascii()][:0]:
        k = (nm.lower(), c["countrycode"])
        if k not in best or c["population"] > best[k]["population"]:
            best[k] = c

def jitter(name, km):
    h = hashlib.md5(name.encode()).digest()
    ang = h[0] / 255 * 2 * math.pi
    r = (0.3 + h[1] / 255 * 0.7) * km
    return r * math.sin(ang) / 111.0, r * math.cos(ang) / 111.0

out, miss = [], []
for i, (n, t, d, city, cc, web, src) in enumerate(R):
    prec = "city"
    if (city, cc) in EXTRA:
        lat, lon = EXTRA[(city, cc)]
    elif city and (city.lower(), cc) in best:
        b = best[(city.lower(), cc)]; lat, lon = b["latitude"], b["longitude"]
    elif not city:
        lat, lon = COUNTRY[cc]; prec = "country"
    else:
        miss.append((n, city, cc)); continue
    dy, dx = jitter(n, 2.5 if prec == "city" else 60)
    out.append(dict(id=i + 1, name=n, type=t, director=d, city=city or "", country=countries.get(cc, cc),
                    cc=cc, lat=round(lat + dy, 5), lon=round(lon + dx / max(math.cos(math.radians(lat)), .2), 5),
                    precision=prec, website=web, source=src))
if miss:
    raise SystemExit(f"Unresolved: {miss}")
here = os.path.dirname(__file__)
json.dump(out, open(os.path.join(here, "centers.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open(os.path.join(here, "centers.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
print(len(out), "records,", len({o['cc'] for o in out}), "countries,", sum(1 for o in out if o['director']), "with director")
