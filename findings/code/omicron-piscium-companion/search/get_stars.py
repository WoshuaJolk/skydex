# the stars to search around: Gaia DR4 brighter than G 6.6, plus Hipparcos for stars too bright for Gaia, plus names from the Bright Star Catalogue
import archive,os,subprocess
S="source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag,bp_rp,ruwe,radial_velocity,ipd_frac_multi_peak"
archive.many({'eye':f"SELECT {S} FROM gaiadr4.gaia_source WHERE phot_g_mean_mag<6.6",'hip':"SELECT hip,ra,dec,plx,e_plx,pm_ra,pm_de,hp_mag,b_v FROM public.hipparcos_newreduction WHERE hp_mag<6.7"},2)
subprocess.run(['curl','-s','-m','90','-o','bsc.tsv','-G','https://vizier.cfa.harvard.edu/viz-bin/asu-tsv','--data-urlencode','-source=V/50/catalog','-d','-out=HR,Name,HD,Vmag,SpType,RAJ2000,DEJ2000&-out.max=20000'],check=True)
os.makedirs('raw',exist_ok=True)
