#!/usr/bin/env bash
# Run in a temporary directory to keep generated binaries and raw trajectories out of the repo.
set -eu
export OPENBLAS_NUM_THREADS=1
src=$(cd "$(dirname "$0")" && pwd)
out=$(mktemp -d)
echo "Results directory: $out"
cp "$src"/*.py "$src/drag.c" "$src/322756.json" "$out/"
cd "$out"
gcc -shared -fPIC -O3 -I"$(python3 -c 'import rebound,os;print(os.path.dirname(rebound.__file__))')" drag.c -o drag.so -lm
seq 0 8 | xargs -P "${JOBS:-4}" -n 1 python3 integrate.py
python3 analyse.py
