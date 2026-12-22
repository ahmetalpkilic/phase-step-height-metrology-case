#!/bin/sh
set -eu
cd "$(dirname "$0")"
export MPLCONFIGDIR="${TMPDIR:-/tmp}/phase-step-mpl"
python3 lab.py
python3 calibrated.py
python3 noise.py
python3 correlation.py
python3 seed_check.py
python3 -m unittest -v
