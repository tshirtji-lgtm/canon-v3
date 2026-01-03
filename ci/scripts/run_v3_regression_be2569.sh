#!/usr/bin/env bash
set -euo pipefail

python canon_v3_regression_BE2569/run_regression.py --config canon_v3_regression_BE2569/configs/be2569_bkk_v3_regression.json
echo "OK: v3 regression BE2569 passed"
