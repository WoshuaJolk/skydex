# from this folder; needs REBOUND 4.6 (rebound<5) and numpy. The raw output (about 400 MB) is not attached.
mkdir -p data/part; mv -n planets.json controls.json data/   # start values from JPL Horizons, epoch JD 2461398.8 TDB
# also needed in data/: orbits_guillochon.csv = orbits.csv of five-orbits-older-images; orbits_ours.csv and ranges.csv = those of orbits-d026-d044-and-check
python starts.py                       # start states of all copies, checked against both published tables
python sim.py CTL 0 80 10 5000 data/ctl_m.npz mercurius .4; python sim.py CTL 0 80 10 5000 data/ctl_i.npz ias15 .4
python sim.py CTL 15 65 .03 100 data/n_s.npz mercurius .4; python sim.py CTL 15 65 .03 100 data/n_h.npz mercurius .2; python sim.py CTL 15 65 .03 100 data/n_i.npz ias15 .4
python jobs.py                         # list of the runs of the three objects: OUT SET LO HI MYR SAMPLE INTEGRATOR STEP
while read o a; do python sim.py ${a%% *} $(echo $a | cut -d' ' -f2-5) data/part/$o.npz $(echo $a | cut -d' ' -f6-7); done < stage1.txt
python merge.py; python sim.py S126_P 0 20 10 5000 data/S126_M.npz mercurius .4 0     # last: Neptune massless
python ana.py ctl; python ana.py num; for o in S126 D044 D026; do python ana.py obj $o 100; done
python export.py .
