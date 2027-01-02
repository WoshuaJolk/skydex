#!/bin/sh
# T5, step 2: unchanged dssfit.py of github.com/profjsb/blinddate. BLINDDATE = your clone of it.
export BLINDDATE_DATA="$(cd "$(dirname "$0")/../cache" && pwd)"
python "$BLINDDATE/pilot/dss/dssfit.py" bd bd/fit.json
python "$BLINDDATE/pilot/dss/dssfit.py" bd bd/fit_shuffled.json -shuffle
