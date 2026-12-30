# Gaia DR4 EPOCH_PARAMETERS_RVS_SINGLE, valid velocities with positive errors.
# obs_time_rv is already barycentric (BJD TCB minus 2455197.5).
import csv
from math import sin, pi, sqrt
from pathlib import Path
with Path(__file__).with_name("epoch_rv.csv").open() as f:
    rows = list(csv.DictReader(f))
epoch, period = 2720.955926293836, 6.3267113754270525  # Gaia DR4 vari_planetary_transit
x = [-sin(2*pi*(float(r['obs_time_rv'])-epoch)/period) for r in rows]
y = [float(r['radial_velocity']) for r in rows]
w = [float(r['radial_velocity_error'])**-2 for r in rows]
def centered(z):
    mean = sum(t*s for t,s in zip(w,z))/sum(w)
    return [s-mean for s in z]
x, y = centered(x), centered(y)
norm = sum(t*u*u for t,u in zip(w,x))
k = sum(t*u*v for t,u,v in zip(w,x,y))/norm
chi2 = sum(t*(v-k*u)**2 for t,u,v in zip(w,x,y))
se = sqrt(max(1,chi2/(len(w)-2))/norm)
print(len(w), "valid Gaia velocities, signed coefficient and standard error (km/s)", k, se)
