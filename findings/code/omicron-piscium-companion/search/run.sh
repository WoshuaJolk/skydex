# The whole search, from public archives. Needs numpy, pandas and scipy. Takes about 45 minutes, nearly all of it waiting for the Gaia archive.
# Run it in an empty folder: sh /path/to/search/run.sh
set -e
S=$(cd "$(dirname "$0")" && pwd)
export PYTHONPATH="$S/..:$S"
python3 "$S/get_stars.py"
python3 "$S/cones.py" eye 0
python3 "$S/cones.py" eye 1
python3 "$S/match.py" eye
python3 "$S/chance.py"
curl -s https://www.astro.gsu.edu/wds/Webtextfiles/wdsweb_summ2.txt | python3 "$S/wds.py"
python3 "$S/known.py" pass_eye.csv
python3 "$S/vet.py"
