#!/bin/bash
# Fetches everything the scripts need. Run in an empty folder with the scripts in it.
D="https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD"; S=2909176963869265536
curl -s -o EA.csv "$D&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$S"
python3 rv.py $S                      # Gaia speeds per visit
q(){ curl -s -o $1.csv --data-urlencode "QUERY=$2" -d "REQUEST=doQuery&LANG=ADQL&FORMAT=csv" https://gea.esac.esa.int/tap-server/tap/sync; }
C="g.source_id,g.ra,g.dec,g.b,g.parallax,g.phot_g_mean_mag,g.bp_rp,g.ruwe,a.mh_gspspec,a.logg_gspspec,a.teff_gspspec,a.mh_gspphot,g.radial_velocity_error,g.pmra,g.pmdec"
F="from gaiadr3.gaia_source g join gaiadr3.astrophysical_parameters a on a.source_id=g.source_id"
H="g.random_index between 900000000 and 1800000000"
q self "select $C $F where g.source_id=$S"
q giants1 "select top 1000 $C $F where $H and g.phot_g_mean_mag between 8.2 and 9.7 and g.bp_rp between 1.05 and 1.22 and g.parallax between 1.4 and 4 and g.ruwe<1.2 and abs(g.b)>25 and g.radial_velocity_error<0.2 and g.non_single_star=0"
q dwarfs1 "select top 800 $C $F where $H and g.phot_g_mean_mag between 10 and 12 and g.bp_rp between 0.6 and 1.1 and g.parallax between 4 and 20 and g.ruwe<1.2 and abs(g.b)>25 and g.phot_g_mean_mag+5*log10(g.parallax)-10 between 3.5 and 6.2 and g.radial_velocity_error<0.6 and g.non_single_star=0 and abs(g.pmra)<40 and abs(g.pmdec)<40"
q rich "select top 2000 $C,a.flags_gspspec $F where g.phot_g_mean_mag between 7.8 and 10.6 and g.bp_rp between 1.05 and 1.22 and g.parallax between 0.8 and 4.5 and g.ruwe<1.2 and abs(g.b)>25 and g.radial_velocity_error<0.25 and g.non_single_star=0 and a.mh_gspspec between -0.02 and 0.35"
for f in self giants1 dwarfs1 rich; do python3 galex.py $f.csv; done
# pulsation frequencies, Hon et al. 2021
for r in 20..30 30..40 40..60 60..75 75..90 90..130; do
  curl -s "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/ApJ/919/131&-out=TIC,numax,e_numax,Tmag,Teff,Rstar,Lstar,RUWE,_RA,_DE&numax=$r&Tmag=%3C9.8&-out.max=99999" | grep -E '^ *[0-9]' > hon_${r%%.*}.tsv; done
python3 dr4.py; python3 active.py                 # writes twins.txt
mkdir -p sp; for i in $S $(cat twins.txt); do curl -s -o sp/$i.csv "$D&RETRIEVAL_TYPE=MEAN_SPECTRUM_RVS&ID=Gaia+DR4+$i"; done
