#!/bin/sh
# muse_cosmodwarf gate (wave-11): start only while 1-min load <35; never at >=40.
# Max 1 computing worker is enforced by run_all/these launches (sequential).
while true; do
  L=$(cut -d" " -f1 /proc/loadavg)
  OK=$(awk -v l="$L" 'BEGIN{print (l<35)?1:0}')
  if [ "$OK" = "1" ]; then break; fi
  sleep 15
done
mkdir -p work/muse_cosmodwarf/results
echo "gate open load=$L starting: $*" >> work/muse_cosmodwarf/results/gate.log
exec nice -n 19 ionice -c3 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 .venv/bin/python -u "$@"
