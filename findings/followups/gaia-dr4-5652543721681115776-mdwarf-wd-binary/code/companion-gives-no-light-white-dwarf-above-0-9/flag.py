"""The scan-angle flag of Gaia DR3 for the star and for stars of similar brightness within 1 degree"""
import csv,numpy as np
m=next(csv.DictReader(open('me3.csv')));a=np.array([float(r['ipd_gof_harmonic_amplitude']) for r in csv.DictReader(open('nb.csv')) if r['ipd_gof_harmonic_amplitude']]);x=float(m['ipd_gof_harmonic_amplitude'])
print('star: amplitude %.4f phase %.1f | %d neighbours: median %.4f, 84%% below %.4f, 95%% below %.4f; neighbours above the star %.0f%%'%(x,float(m['ipd_gof_harmonic_phase']),len(a),*np.percentile(a,[50,84,95]),100*np.mean(a>x)))
