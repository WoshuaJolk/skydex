#!/bin/sh
set -e
python3 flux.py > flux.txt
python3 spec.py > spec.txt
