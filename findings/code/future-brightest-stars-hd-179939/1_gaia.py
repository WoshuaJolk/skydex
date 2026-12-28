# every Gaia DR4 star with a measured speed whose straight path could make it brighter than magnitude 1.5, within 12 million years of now
import os,archive
C="source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,radial_velocity,radial_velocity_error,rv_nb_transits,rv_expected_sig_to_noise,ruwe,phot_g_mean_mag,bp_rp"
def q(a,b): return f"SELECT {C} FROM gaiadr4.gaia_source WHERE source_id BETWEEN {a} AND {b} AND radial_velocity IS NOT NULL AND parallax>0.5 AND phot_g_mean_mag<15 AND (22.472*(pmra*pmra+pmdec*pmdec)/(parallax*parallax))*(POWER(10,0.4*(phot_g_mean_mag-1.5))-1)<radial_velocity*radial_velocity"
M=12*2**59; N=24; Q={f'raw/g{i:02d}':q(M*i//N,M*(i+1)//N-1) for i in range(N)}; Q={k:v for k,v in Q.items() if not os.path.exists(k+'.csv')}
try: archive.many(Q)
except SystemExit:   # ask for failed pieces again in quarters
    R={f'{k}{j}':q(M*(4*int(k[-2:])+j)//(4*N),M*(4*int(k[-2:])+j+1)//(4*N)-1) for k in Q if not os.path.exists(k+'.csv') for j in range(4)}; archive.many({k:v for k,v in R.items() if not os.path.exists(k+'.csv')},6)
