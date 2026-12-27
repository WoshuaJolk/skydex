# Recomputes the numbers quoted on the page from the tables in this folder. Python 3 standard library only.
import csv, json, math, os
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: list(csv.DictReader(open(os.path.join(H, f))))
mag = lambda e: 20.44 - 2.5 * math.log10(e)          # electrons per second to TESS magnitude
MARGIN = -2.5 * math.log10(0.75)                     # a flash counts when it has at least 3/4 of the light of the tested magnitude

def limit(n, b=0.0, cl=0.95):
    "upper limit on the number of real flashes when n are seen and b expected by chance (Poisson, flat prior)"
    s = [i / 1000 for i in range(60001)]
    p = [math.exp(n * math.log(x + b + 1e-300) - (x + b)) for x in s]
    t, c = sum(p), 0.0
    for x, q in zip(s, p):
        c += q
        if c >= cl * t: return x

B = rd('bursts.csv'); f = lambda r, k: float(r[k])
one = [r for r in B if not r['repeater_of']]
print(f"THIRD SEARCH: {len(B)} bursts, {len(one)} one-off, pictures of {sorted({int(r['picture_s']) for r in B})} s, sectors {min(int(r['sector']) for r in B)} to {max(int(r['sector']) for r in B)}")
E = [r for r in rd('flashes.csv') if f(r, 'shape') >= 0.90]
for m in ('14', '15.5', '16', '16.5', '17'):
    h = [r for r in E if f(r, 'tess_mag') <= float(m) + MARGIN + 0.005]
    n = sum(r['moment'] == '0' for r in h); others = len(h) - n; b = others / sum(int(r['other_pictures']) for r in B) * len(B)
    x, w = sum(f(r, 'found_' + m) for r in B), sum(f(r, 'found_worst_' + m) for r in B)
    print(f"  magnitude {m}: {n} at the burst, {b:.1f} expected ({others} in {sum(int(r['other_pictures']) for r in B)} other pictures); {x:.0f} would be found if every burst shone; limit {100*limit(n)/x:.1f}% counting all as light, {100*limit(n,b)/x:.1f}% with chance flashes taken off; worst-case maps {100*limit(n)/w:.1f}% and {100*limit(n,b)/w:.1f}%")
    if m == '15.5':
        for r in h:
            if r['moment'] == '0': print(f"     {r['burst']} magnitude {f(r,'tess_mag'):.1f}, widths {f(r,'width_x'):.2f} x {f(r,'width_y'):.2f} px, narrowest star nearby {f(r,'narrowest_star_x'):.2f} x {f(r,'narrowest_star_y'):.2f}, narrower than the stars: {r['narrow']}")

n = sum(int(r['second_flashes_15.5']) for r in B); x = sum(f(r, 'second_found_15.5') for r in B)
print(f"SECOND SEARCH: {len(B)} bursts, magnitude 15.5: {n} at the burst, {sum(int(r['second_other_pictures_15.5']) for r in B)} in {sum(int(r['other_pictures']) for r in B)} other pictures; {x:.0f} found if all shone; limit {100*limit(n)/x:.1f}%. Magnitude 17: {sum(int(r['second_flashes_17']) for r in B)} at the burst, {sum(int(r['second_other_pictures_17']) for r in B)/4:.1f} expected")

F = [r for r in rd('first_search_fields.csv') if r['flash_test'] == '1']; names = {r['burst'] for r in F}
G = rd('first_search_flashes.csv'); print(f"FIRST SEARCH: {len(names)} bursts; with the third, {len(names | {r['burst'] for r in B})} different bursts, {len(names & {r['burst'] for r in B})} in both")
for m, mar in ((15.5, MARGIN), (17.0, 0.0)):
    c = {k: sum(int(r['moment']) == k and f(r, 'tess_mag') <= m + mar for r in G) for k in range(-5, 6)}
    b = sum(v for k, v in c.items() if abs(k) >= 2) / 8; y = [sum(f(r, p) * f(r, f'found_{m:g}') for r in F) for p in ('p_baseband', 'p_outrigger')]
    print(f"  magnitude {m:g}: {c[0]} at the burst, {b:.1f} expected, by picture {list(c.values())}; limit {100*limit(c[0],b)/y[0]:.1f}% ({100*limit(c[0])/y[0]:.1f}% with nothing taken off), worst-case maps {100*limit(c[0],b)/y[1]:.1f}% ({100*limit(c[0])/y[1]:.1f}%)")

M = rd('maps_check.csv')
for s in ('baseband', 'outrigger'):
    q = [r for r in M if r['set'] == s]; k = sum(f(r, 'level') <= 0.95 for r in q); far = [math.hypot(f(r, 'offset_ra_deg'), f(r, 'offset_dec_deg')) for r in q if r['beyond_4_sigma'] == '1']
    print(f"MAPS, {s}: {k} of {len(q)} inside the 95% level ({100*k/len(q):.0f}%); {len(far)} more than 4 sigma from the listed place, by {min(far):.1f} to {max(far):.1f} degrees")

X = [r for r in rd('exact_places.csv') if r['ok'] == '1']; w = [1 / f(r, 'error') ** 2 for r in X]; mean = sum(a * f(r, 'flux') for a, r in zip(w, X)) / sum(w); err = 0.58   # scatter of the same average at other times (exact.py)
print(f"EXACT PLACES: {len(X)} pictures, {sum(int(r['n']) for r in X)} bursts, {len({r['source'] for r in X})} sources; mean {mean:.2f} e/s, formal error {sum(w)**-.5:.2f}, scatter at other times {err}; 95% limit magnitude {mag(max(mean,0)+1.645*err):.1f}")
jy = 3631 * 10 ** (-0.4 * (15.5 + 0.36)); fl = sorted(f(r, 'radio_fluence_jy_ms') for r in B if r['radio_fluence_jy_ms']); print(f"UNITS: magnitude 15.5 = {1000*jy:.1f} mJy, over a picture {jy*200e3:.0f} (200 s) to {jy*1800e3:.0f} Jy ms (30 min); median radio fluence {fl[len(fl)//2]:.1f} Jy ms ({len(fl)} bursts); a 30-s flash needs magnitude", ', '.join(f"{15.5-2.5*math.log10(s/30):.1f} ({s} s)" for s in (1800, 600, 200)))
