#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

if [[ ! -f wifiqr/bin/activate ]]; then
  python3 -m venv wifiqr
fi

source wifiqr/bin/activate
pip install -q -r requirements.txt
mkdir -p img
python3 main.py