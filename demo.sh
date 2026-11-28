#!/usr/bin/env bash
# Demo runner for the Python load-balancer simulation.
# Usage:
#   ./demo.sh              # short interactive demo (12 requests)
#   ./demo.sh full         # full simulation (REQUEST_COUNT or 1000)
#   ./demo.sh test         # run unit tests only
#   REQUEST_COUNT=20 ./demo.sh full

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

MODE="${1:-demo}"
REQUEST_COUNT="${REQUEST_COUNT:-12}"

CYAN='\033[0;36m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BOLD='\033[1m'
NC='\033[0m'

info()  { echo -e "${CYAN}${BOLD}==>${NC} $*"; }
ok()    { echo -e "${GREEN}${BOLD}✔${NC}  $*"; }
warn()  { echo -e "${YELLOW}${BOLD}!${NC}  $*"; }

ensure_venv() {
  if [[ ! -d .venv ]]; then
    info "Creating virtualenv (.venv)..."
    python3 -m venv .venv
  fi
  # shellcheck disable=SC1091
  source .venv/bin/activate
  info "Installing dependencies..."
  pip install -q -r requirements.txt
  export PYTHONPATH="$ROOT"
}

run_tests() {
  info "Running unit tests..."
  pytest -q
  ok "All tests passed"
}

run_short_demo() {
  info "Starting short demo (${REQUEST_COUNT} client requests)..."
  echo
  echo -e "${BOLD}What you should see:${NC}"
  echo "  1. Load balancer accepts each client connection"
  echo "  2. Round-robin picks servers on ports 2001 → 2002 → 2003 → …"
  echo "  3. Each server returns radius = diameter / 2"
  echo
  REQUEST_COUNT="$REQUEST_COUNT" python -m load_balancer_simulation.application
  echo
  ok "Demo finished"
}

run_full() {
  local count="${REQUEST_COUNT:-1000}"
  info "Starting full simulation (${count} requests)..."
  REQUEST_COUNT="$count" python -m load_balancer_simulation.application
  ok "Simulation finished"
}

banner() {
  echo
  echo -e "${BOLD}╔══════════════════════════════════════════════════╗${NC}"
  echo -e "${BOLD}║   Load Balancer Simulation — Python Demo         ║${NC}"
  echo -e "${BOLD}╚══════════════════════════════════════════════════╝${NC}"
  echo
}

banner
ensure_venv

case "$MODE" in
  demo|"")
    run_tests
    echo
    run_short_demo
    ;;
  full)
    run_full
    ;;
  test)
    run_tests
    ;;
  *)
    echo "Usage: ./demo.sh [demo|full|test]"
    exit 1
    ;;
esac
