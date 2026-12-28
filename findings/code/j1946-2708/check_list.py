"""Counts quoted for the list of 42 pairs, from pairs.csv. Run: python3 check_list.py"""
import csv,math,statistics as st
P=list(csv.DictReader(open('pairs.csv'))); f=lambda r,k: float(r[k]); n=len(P)
print(n,'pairs,',min(f(r,'distance_pc') for r in P),'to',max(f(r,'distance_pc') for r in P),'pc;',min(f(r,'separation_mas') for r in P),'to',max(f(r,'separation_mas') for r in P),'mas;',min(f(r,'separation_au') for r in P),'to',max(f(r,'separation_au') for r in P),'AU on the sky')
print('DR3 had a usable distance for neither star:',sum(r['stars_with_dr3_distance']=='0' for r in P),'; for one:',sum(r['stars_with_dr3_distance']=='1' for r in P))
both=[-2.5*math.log10(10**(-.4*f(r,'g_1'))+10**(-.4*f(r,'g_2'))) for r in P]; d=[f(r,'g_expected_from_bp_rp')-b for r,b in zip(P,both)]; e=[f(r,'g_expected_from_bp_rp')-f(r,'g_1') for r in P]
print(f'G expected from BP and RP (which take in both stars) minus the sum of both G: median {st.median(d):+.2f} mag, within 0.25 mag in {sum(abs(x)<=.255 for x in d)}, off by {min(x for x in d if x>.255):.2f} to {max(d):.2f} in {sum(x>.255 for x in d)}; minus the brighter star alone: median {st.median(e):+.2f}')
v=[f(r,'relative_speed_over_escape') for r in P if r['relative_speed_over_escape']]; print(f'relative speed over escape speed (1.2 suns, separation on the sky): median {st.median(v):.2f}, largest {max(v):.2f}, {len(v)} pairs measured')
for r in P:
    if r['pull_towards_mas_yr2']: s=f(r,'separation_mas')/f(r,'parallax_mas'); print(f"  bend: {r['star_1']} towards the other star {f(r,'pull_towards_mas_yr2'):.2f} +- {f(r,'pull_towards_error'):.2f}, sideways {f(r,'pull_sideways_mas_yr2'):+.2f} +- {f(r,'pull_sideways_error'):.2f} mas/yr2; least total mass {f(r,'pull_towards_mas_yr2')/f(r,'parallax_mas')*s*s/39.478:.2f} suns")
wd=[r for r in P if r['simbad_type'].startswith('WD') or r['gf21_name']]
g=[r for r in P if r['doubtful']=='no']; print('not doubtful:',len(g),'pairs,',min(f(r,'distance_pc') for r in g),'to',max(f(r,'distance_pc') for r in g),'pc;',min(f(r,'separation_au') for r in g),'to',max(f(r,'separation_au') for r in g),'AU on the sky; doubtful:',n-len(g))
looked=[r for r in P if 'looked at here' in r['note'] and not r['simbad_type'].startswith('WD* D')]; noisy=[r for r in looked if 'too noisy' in r['note']]; typed=[r for r in P if r['simbad_type'].startswith('WD* D')]
print('published type or readable spectrum:',len(typed)+len(looked)-len(noisy),'; spectrum too noisy:',len(noisy),'; neither:',n-len(typed)-len(looked))
h=g[1:]; print('the',len(h),'counted pairs besides the nearest: type or readable spectrum',sum(r in typed or (r in looked and r not in noisy) for r in h),'; too noisy',sum(r in noisy for r in h),'; neither',sum(r not in typed and r not in looked for r in h))
print('listed before as one white dwarf or candidate (SIMBAD or Gentile Fusillo 2021):',len(wd),'; in Gentile Fusillo 2021:',sum(r['gf21_name']!='' for r in P),'; with a white dwarf spectral type in SIMBAD:',sum(r['simbad_type'].startswith('WD* D') for r in P),'; no SIMBAD entry found:',sum(r['simbad_name']=='' for r in P))
print('stars in the Montreal DR4 table of white dwarf candidates: one of the pair',sum(r['stars_in_montreal_dr4_table']=='1' for r in P),', both',sum(r['stars_in_montreal_dr4_table']=='2' for r in P))
print('kept although Gaia fitted no relative motion:',[r['star_1'] for r in P if not r['relative_speed_over_escape']]); print('no spectral type in SIMBAD:',sum(not r['simbad_type'].startswith('WD* D') for r in P),'; pairs with SDSS DR20 spectra:',sum(r['sdss_dr20_spectra']!='' for r in P),'; with DESI DR1 spectra:',sum(r['desi_dr1_spectra']!='' for r in P),'; with either:',sum(r['sdss_dr20_spectra']+r['desi_dr1_spectra']!='' for r in P))
# which Gaia DR4 entries not to trust for close pairs: gaia_flags.csv
G=list(csv.DictReader(open('gaia_flags.csv'))); S=[r for r in G if r['kind']=='single']; C=[r for r in G if r['kind']=='pair']; var=lambda z:f"{sum(r['phot_variable_flag']=='VARIABLE' for r in z)} of {len(z)}"
print('flagged VARIABLE: stars in pairs under 0.3 arcsec',var([r for r in C if f(r,'separation_mas')<300]),'; in the 42 pairs',var([r for r in C if r['in_list_of_42']=='1']),'; single white dwarfs of the colour and brightness of the nearest pair',var(S))
t=sorted(f(r,'teff') for r in S if r['teff']); print(f'automatic temperature of these single white dwarfs: below 3,500 K in {sum(x<3500 for x in t)} of {len(t)}, median {st.median(t):.0f} K')
# colour of the fainter star of the nearest pair alone: pseudocolours.csv (stars within 50 parsecs with absolute G 14.7 to 15.1)
Q=list(csv.DictReader(open('pseudocolours.csv')))
for k in('white dwarf','red'): z=sorted(f(r,'pseudocolour') for r in Q if r['kind']==k); print(f"pseudocolour, {'white dwarfs of O Brien et al. 2024' if k!='red' else 'stars on the red side (red dwarfs)'}: {len(z)}, 5% to 95%: {z[len(z)//20]:.2f} to {z[-len(z)//20]:.2f}, above 1.40: {sum(x>1.4 for x in z)}")
print('  fainter star of the nearest pair:',P[0]['pseudocolour_2'],'+-',P[0]['pseudocolour_2_error'])
# Gaia DR3 low-resolution spectra (GAVO's 10 nm version): spectra_check.csv
X=list(csv.DictReader(open('spectra_check.csv')))
for k in('nearest pair','single white dwarf','ordinary star','ordinary close pair'):
    z=[r for r in X if r['kind']==k and (k!='ordinary close pair' or f(r,'error_per_point')<.05)]; o=[]
    for c in('dip_510_520_nm','dip_630_640_nm'): y=sorted(f(r,c) for r in z); o.append(f'{st.median(y):+.2f} ({y[len(y)//20]:+.2f} to {y[-1-len(y)//20]:+.2f})')
    print(f'low-resolution spectra, {k} ({len(z)}): dip at 510-520 nm {o[0]}, at 630-640 nm {o[1]}')
