#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

# Cú pháp:
#   bash scripts/reproduce.sh                 # chạy A-D (D cần OPENAQ_API_KEY)
#   bash scripts/reproduce.sh --part A        # chỉ chạy Phần A
#   bash scripts/reproduce.sh --part ABC      # không hỗ trợ; hãy chạy A, B, C riêng
#   bash scripts/reproduce.sh --part D        # chỉ chạy Phần D
#   bash scripts/reproduce.sh --check-only    # kiểm tra điều kiện, không chạy notebook
if [[ "${1:-}" == "--part" && "${2:-}" == "ABC" ]]; then
  echo "Hãy chạy riêng: --part A, --part B và --part C."
  exit 2
fi

python scripts/run_notebooks.py "$@"
