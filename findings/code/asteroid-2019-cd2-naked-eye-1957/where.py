"""Step 3. Which present-day big cities had 2019 CD2 in a dark sky on 1 February 1957. Writes cities.csv."""
import erfa, geonamescache, numpy as np, pandas as pd
from astropy.time import Time
from night import AU, magnitude, path, sun

V, G = path("2019 CD2", 2435870.95, 2435871.35, 288)                  # every two minutes
t = Time(V[:, 0], format="jd", scale="tdb")
S = sun(t)
C = pd.DataFrame(geonamescache.GeonamesCache(min_city_population=15000).get_cities().values())
C = C[C.population > 300000].reset_index(drop=True)
la, lo = np.radians(C.latitude.values), np.radians(C.longitude.values)
P = np.array([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)]).T
M = np.empty((len(V), len(C)))
for k in range(len(V)):
    g = erfa.gmst82(t[k].utc.jd, 0.)
    M[k] = magnitude(20.02, G, V[k, 1:], S[k], P @ np.array([[np.cos(g), np.sin(g), 0], [-np.sin(g), np.cos(g), 0], [0, 0, 1]]))[0]
C["best_magnitude"] = M.min(0).round(2)
C["utc"] = [t[k].utc.iso[11:16] for k in M.argmin(0)]
C["minutes_brighter_than_6"] = (M < 6).sum(0) * 2
C = C[C.best_magnitude < 6.5].sort_values("best_magnitude")
C[["name", "countrycode", "best_magnitude", "utc", "minutes_brighter_than_6"]].to_csv("cities.csv", index=False)
print(len(C), "cities;", C[C.name.isin(["Beijing", "Seoul", "Tokyo", "Shanghai", "Manila", "Seattle", "San Francisco", "Los Angeles", "Honolulu", "Sydney"])]
      [["name", "best_magnitude", "utc", "minutes_brighter_than_6"]].to_string(index=False))
r = np.linalg.norm(V[:, 1:], axis=1)
u = V[:, 1:] / r[:, None]
print("nearest %.0f km at %s UTC; fastest %.0f degrees an hour" % (r.min(), t[r.argmin()].utc.iso[:16], np.degrees(np.arccos((u[1:] * u[:-1]).sum(1))).max() * 30))
