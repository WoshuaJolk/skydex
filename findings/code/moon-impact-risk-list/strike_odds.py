# Odds that one asteroid on the list hits the Moon, from NASA's orbit and its stated errors.
#   python3 strike_odds.py                 -> 2008 JL3, April 2027
#   python3 strike_odds.py "2023 VP3"      -> any other name in moon_risk_list.csv
import sys,csv
from deep import *
des=sys.argv[1] if len(sys.argv)>1 else '2008 JL3'
row=next(r for r in csv.DictReader(open(D+'/moon_risk_list.csv')) if r['asteroid']==des)
x=[y for y in json.load(open(D+'/strikes.json')) if y['des']==des]
for y in x:
    a=deep(Obj(load()[des]),[y['T']])[0]
    print('%s: Moon strike %s UTC, chance %.1e (+- %.0e), about 1 in %d, %.1f km/s'%(des,cal(a['best']['t']-69.2/86400),a['P'],a['err'],round(1/a['P']),a['best']['v']))
print('published in moon_risk_list.csv: %s, %s, 1 in %s'%(row['possible_moon_strike_utc'],row['probability'],row['one_in']))
