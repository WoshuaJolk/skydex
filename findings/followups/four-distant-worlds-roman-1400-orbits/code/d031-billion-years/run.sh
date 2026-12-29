# run in a folder with sim.py; put orbit.csv (as data/orbits.csv) and bodies.json in data/
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; mkdir -p data
U="uv run --no-project --with rebound<5 --with numpy python sim.py"
# controls
$U Pluto 0 3 10 2000 data/c_pluto.npz; $U C34 0 20 100 2000 data/c_c34.npz mercurius
$U SY99 0 20 1000 100000 data/c_sy99.npz; $U VP113 0 20 1000 100000 data/c_vp113.npz
# D031: 100 million years sampled every 2,000 years, then 1 billion sampled every 100,000
for x in "a D031 0 34" "b D031 1 34" "c D031 2 33" "w D031wide 3 20"; do set -- $x; $U $2 $3 $4 100 2000 data/d_${1}100.npz; $U $2 $3 $4 1000 100000 data/d_$1.npz; done
mkdir -p packet/code; uv run --no-project --with numpy python export_tables.py
