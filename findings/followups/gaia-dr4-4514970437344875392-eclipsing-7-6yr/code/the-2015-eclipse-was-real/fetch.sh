# ZTF data of the entry; WISE light of the neighbour stars. gphot.py reads the Gaia visits (BP, RP) from the public bulk files.
cp ../../../../code/gaia-dr4-4514970437344875392-eclipsing-7-6yr/ztf_dr24_photometry.csv .
curl -s -G "https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query?spatial=cone&radius=420&radunits=arcsec&objstr=289.611853+17.771830&outfmt=1&catalog=neowiser_p1bs_psd&selcols=ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,cc_flags,nb,w1rchi2,qual_frame" --data-urlencode "constraints=w1mpro<11" -o neigh.tbl
