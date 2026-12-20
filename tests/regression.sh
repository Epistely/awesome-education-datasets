#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/catalog.py
python3 scripts/test_catalog.py -v
python3 scripts/test_series.py -v
node scripts/search.test.cjs
python3 scripts/check_release.py
python3 scripts/test_distribution.py -v
python3 scripts/monitor.py --dry-run | awk '{total[$1]++} END {for(i in total)print i,total[i]}'
