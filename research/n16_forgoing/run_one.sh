#!/bin/bash
# usage: run_one.sh ROOTP THREADS TL CUTS LABEL [extra runner args...]
cd "$(dirname "$0")"
r=$1; th=$2; tl=$3; cuts=$4; label=$5; shift 5
PYTHONPATH=pylibs /usr/bin/time -l -o "time_r${r}_${label}.log" \
  python3 run_n16.py --n 16 --model base --rootp "$r" --threads "$th" --tl "$tl" \
  --cuts "$cuts" --obj sumx --presolve on --save "sol_r${r}_${label}.npy" "$@" \
  > "log_base_r${r}_${label}.log" 2>&1
echo "EXIT=$? rootp=$r label=$label" >> "log_base_r${r}_${label}.log"
