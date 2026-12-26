#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 threshold_n34.py
python3 validate_threshold.py
python3 verify_certificates.py
