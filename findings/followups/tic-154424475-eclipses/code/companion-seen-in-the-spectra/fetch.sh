# TIC 154424475: TESS cutouts of all sectors
mkdir -p tcb; seq=$(curl -s -m 60 "https://mast.stsci.edu/tesscut/api/v0.1/sector?ra=342.980006&dec=46.546649" | grep -o '"sector": *"[0-9]*"' | grep -o '[0-9]*' | sed 's/^0*//')
printf '%s\n' $seq | xargs -P 7 -I{} sh -c 'for k in 1 2 3; do curl -sL -m 38 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=342.980006&dec=46.546649&y=9&x=9&units=px&sector={}" -o tcb/{}.zip && python3 -I -m zipfile -e tcb/{}.zip tcb/s{} 2>/dev/null && rm tcb/{}.zip && break; done'
# 51 Gaia raw spectra -> b/spec.npz. templ.py also needs the spectra of the three pattern binaries in g/ d/ e/ (same call with their Gaia numbers);
# its result templ.npz.txt is attached, so this step can be skipped
mkdir -p b/sp; curl -sL "https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+1984069870493477120&RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD" -o b/spec.zip; python3 -I -m zipfile -e b/spec.zip b/sp
cp sload.py RvsEpochParametersDouble.csv rv_1984069870493477120.csv b/; (cd b; python3 sload.py)
