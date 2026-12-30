#!/bin/bash
# V934 Her: raw Gaia DR4 passes and speeds, ground speeds of Hinkle et al. 2019, Hipparcos-Gaia motions; raw passes of 26 similar giants
mkdir -p ea; i=4571810378118789760
curl -s -o ea/$i.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$i"
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id=$i"; python rv.py $i
curl -sL -o hinkle.tgz "https://arxiv.org/e-print/1812.08811"; python hinkle.py
curl -s "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/ApJS/254/42&HIP=83714&-out.all&-out.max=5" | grep -v '^#' | grep -v '^$' > hgca.txt
python tap.py like.csv "SELECT TOP 300 source_id,ra,dec,phot_g_mean_mag,bp_rp,parallax,parallax_error,ruwe,astrometric_excess_noise,tentative_parallax_bias,radial_velocity_error FROM gaiadr4.gaia_source WHERE phot_g_mean_mag BETWEEN 6.2 AND 7.4 AND bp_rp BETWEEN 1.95 AND 2.5 AND parallax BETWEEN 1.2 AND 2.6 AND dec>-10"
python getlike.py > getlike.txt
