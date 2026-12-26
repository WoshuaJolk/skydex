"""Does the sign of the catalogue's amplitude A mean anything? Count signs by the kind of Gaia orbit."""
import pandas as pd
from math import comb
from pathlib import Path
C=pd.read_csv(Path(__file__).resolve().parents[4]/'code/gaia-dr4-tess-426-eclipsing-triples/triples_catalog.csv');C=C[C.grade.isin(['A','B'])]
for n,g in(('positions only',C[C.outer_solution.isin(['Orbital','OrbitalAlternative'])]),('velocities used',C[~C.outer_solution.isin(['Orbital','OrbitalAlternative'])])):
    for m,h in(('all',g),('stricter tier',g[g.validated.astype(str)=='True'])):
        a,b=int((h.A<0).sum()),int((h.A>0).sum());k=min(a,b);p=min(1,2*sum(comb(a+b,i) for i in range(k+1))/2**(a+b));print(f'{n:16s} {m:14s} negative {a:3d} positive {b:3d}   chance of a split this uneven from a fair coin {p:.2g}')
