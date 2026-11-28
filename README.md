# Simple Distributed Load Balancer Simulation (Python)

### Introduction
This is a simulation of a software Load Balancer that routes TCP network calls to
different running instances of a radius-calculating server in a multithreaded manner.

Ported from the original [Java implementation](load-balancer-simulation/).

### Features
- Round-Robin routing
- Sticky Round-Robin routing (stub)
- Health Checks (stub)

### Round-Robin
Implemented with a custom linked list. A cursor points at the next server node as
each client request is handled. When the cursor reaches the tail, it wraps back to
the head.

### Technologies Used
- Python 3.10+
- `socket` for TCP
- `threading` for concurrent LB, servers, and client

### Quick demo
```bash
./demo.sh              # tests + short 12-request demo
./demo.sh full         # full simulation
./demo.sh test         # unit tests only
REQUEST_COUNT=20 ./demo.sh
```

### Run manually
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=. python -m load_balancer_simulation.application
```

### Test
```bash
pip install -r requirements.txt
pytest
```

### Push to GitHub (any account/repo)
```bash
source ./push-to-github.sh "your commit message"
# or set the remote first:
#   export GITHUB_REPO_URL=https://github.com/ORG/REPO.git
#   source ./push-to-github.sh
```

### Author
Original Java author: [Burmau Garba](https://github.com/BURMAUG?tab=repositories)
