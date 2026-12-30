"""Recounts the numbers of this page from lights.csv (Python 3, nothing else needed)."""
import csv, os
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lights.csv"), encoding="utf-8")))
Ia = [r["no"] for r in R if r["class"] == "possibly type Ia"]; days = sorted(d for r in R for d in r["euclid_visit_utc"].split())
print(f"{len(R)} lights; possibly type Ia: {len(Ia)} (numbers {', '.join(Ia)}); can't tell: {len(R) - len(Ia)}")
print(f"on SkyDex before: numbers {', '.join(r['no'] for r in R if r['remark'].startswith('On SkyDex'))}; seen on more than one day: {', '.join(r['no'] for r in R if ' ' in r['euclid_visit_utc'])}")
print(f"Euclid days {days[0]} to {days[-1]}; VIS {min(float(r['vis_ab']) for r in R)} to {max(float(r['vis_ab']) for r in R)}")
print(f"older pictures {min(r['older_from'] for r in R)} to {max(r['older_to'] for r in R)}; r reaches {min(float(r['older_r_5sigma_ab']) for r in R)} to {max(float(r['older_r_5sigma_ab']) for r in R)} (5 sigma)")
print(f"smallest step from the older r reach to Euclid's VIS: {min(float(r['older_r_5sigma_ab']) - float(r['vis_ab']) for r in R):.2f} mag")
for r in R: print(f"{r['no']:>2} Y-J {float(r['y_ab']) - float(r['j_ab']):+.2f}  {r['class']}  motion: {r['motion']}")
