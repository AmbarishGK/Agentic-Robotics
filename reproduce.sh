#!/usr/bin/env bash
# reproduce.sh: rebuild everything from a fresh clone and check the numbers.
#
#   ./reproduce.sh            quick check, about 5 minutes on a laptop CPU (plus install time)
#   ./reproduce.sh --full     also reruns every method 10 times on both benchmarks (about 25 minutes on 4 cores)
#   ./reproduce.sh --no-venv  use the python already on PATH, do not make .venv
#
# What it does, step by step:
#   1. checks the Python version (3.10 or newer, tested on 3.13)
#   2. makes a virtual environment in .venv
#   3. installs the pinned packages from requirements.txt
#   4. checks that the installed versions are the pinned ones
#   5. runs the unit tests
#   6. trains the toy arm start policy
#   7. trains the pendulum start policy (PyTorch)
#   8. runs the default weight edit on the toy arm, then replays the log
#   9. runs the default weight edit on the pendulum
#  10. compares the new numbers with expected/expected.json (with a tolerance)
#  11. (--full only) reruns all methods 10 times and compares the means
#  12. checks the saved results against REQUIREMENTS.md
# At the end it prints a PASS or FAIL line for each step and where the outputs are.
# Everything runs on the CPU. The full log is in outputs/reproduce/reproduce.log.

set -u
cd "$(dirname "$0")"
ROOT="$(pwd)"
FULL=0
USE_VENV=1
for arg in "$@"; do
  case "$arg" in
    --full) FULL=1 ;;
    --no-venv) USE_VENV=0 ;;
    -h|--help) sed -n '2,24p' "$0"; exit 0 ;;
    *) echo "Unknown option: $arg (try --help)"; exit 2 ;;
  esac
done

OUT="$ROOT/outputs/reproduce"
mkdir -p "$OUT"
LOG="$OUT/reproduce.log"
: > "$LOG"
export CUDA_VISIBLE_DEVICES=""
export PYTHONHASHSEED=0

NAMES=(); RESULTS=(); TIMES=()
TOTAL=11; [ "$FULL" = 1 ] && TOTAL=12
N=0

# run_step "title" command...   runs the command, writes its output to the log, records PASS/FAIL
run_step() {
  local title="$1"; shift
  N=$((N + 1))
  echo ""
  echo "[$N/$TOTAL] $title"
  echo "      command: $*"
  echo "===== [$N/$TOTAL] $title: $*" >> "$LOG"
  local t0=$(date +%s)
  "$@" >> "$LOG" 2>&1
  local code=$?
  local dt=$(( $(date +%s) - t0 ))
  NAMES+=("$title"); TIMES+=("${dt}s")
  if [ $code -eq 0 ]; then
    RESULTS+=("PASS"); echo "      PASS (${dt}s)"
  else
    RESULTS+=("FAIL"); echo "      FAIL (${dt}s, exit code $code). Last lines of the log:"
    tail -n 15 "$LOG" | sed 's/^/        | /'
  fi
  return $code
}

skip_step() {
  N=$((N + 1))
  echo ""
  echo "[$N/$TOTAL] $1"
  echo "      SKIPPED: $2"
  NAMES+=("$1"); RESULTS+=("SKIP"); TIMES+=("-")
}

summary() {
  echo ""
  echo "================ SUMMARY ================"
  local bad=0 i
  for i in "${!NAMES[@]}"; do
    printf "  %-4s  %-60s %s\n" "${RESULTS[$i]}" "${NAMES[$i]}" "${TIMES[$i]}"
    [ "${RESULTS[$i]}" = "FAIL" ] && bad=1
  done
  echo ""
  echo "Outputs:"
  echo "  full log ............... outputs/reproduce/reproduce.log"
  echo "  number check ........... outputs/reproduce/compare_quick.txt"
  [ "$FULL" = 1 ] && echo "  full rerun check ....... outputs/reproduce/compare_full.txt"
  echo "  toy arm edit run ....... outputs/reproduce/toy_arm/ (log.jsonl, summary.json, edited_policy.npz)"
  echo "  pendulum edit run ...... outputs/reproduce/pendulum/ (log.jsonl, summary.json, edited_policy.pt)"
  echo "  start policies ......... outputs/source_policy.npz, outputs/pendulum_policy.pt"
  [ "$FULL" = 1 ] && echo "  10-run reruns .......... outputs/reproduce/compare_toy/, outputs/reproduce/compare_pendulum/"
  echo ""
  if [ $bad = 0 ]; then
    echo "RESULT: PASS. Every step worked and every number is inside its tolerance."
    exit 0
  else
    echo "RESULT: FAIL. Look at the FAIL lines above and at outputs/reproduce/reproduce.log."
    exit 1
  fi
}

echo "Reproducing Agentic-Robotics ($([ $FULL = 1 ] && echo full || echo quick) mode) in $ROOT"

# 1. Python version
PY="${PYTHON:-python3}"
check_python() {
  "$PY" -c 'import sys; v=sys.version_info; print("Python", sys.version.split()[0]); sys.exit(0 if v >= (3, 10) else 1)'
}
if ! run_step "Python is 3.10 or newer" check_python; then
  echo "      Install Python 3.10 or newer (3.13 is what we tested) and run again,"
  echo "      or point to it with: PYTHON=/path/to/python3 ./reproduce.sh"
  summary
fi
echo "      found: $("$PY" --version 2>&1)"

# 2. virtual environment
if [ "$USE_VENV" = 1 ]; then
  if [ -x .venv/bin/python ]; then
    skip_step "Make virtual environment .venv" ".venv already exists, using it"
  else
    run_step "Make virtual environment .venv" "$PY" -m venv .venv || summary
  fi
  PY="$ROOT/.venv/bin/python"
else
  skip_step "Make virtual environment .venv" "--no-venv given, using $PY"
fi

# 3. pinned install
echo ""
echo "      (step 3 downloads about 3 GB the first time because of PyTorch; later runs use the cache)"
run_step "Install pinned packages (requirements.txt)" "$PY" -m pip install -r requirements.txt || summary

# 4. versions match the pins
check_versions() {
  "$PY" - <<'EOF'
import re, sys
from importlib.metadata import version
bad = 0
for line in open("requirements.txt"):
    line = line.split("#")[0].strip()
    if not line:
        continue
    name, want = re.split(r"==", line)
    got = version(name)
    ok = got.split("+")[0] == want
    bad += not ok
    print(f"{name:12} want {want:10} got {got:16} {'ok' if ok else 'DIFFERENT'}")
sys.exit(1 if bad else 0)
EOF
}
run_step "Installed versions match the pins" check_versions
"$PY" - <<'EOF' | sed 's/^/      /'
from importlib.metadata import version
print(", ".join(f"{n} {version(n)}" for n in ["numpy", "torch", "gymnasium", "pytest"]))
EOF

# 5. tests
run_step "Unit tests (pytest)" "$PY" -m pytest -q tests
grep -E "passed|failed" "$LOG" | tail -n 1 | sed 's/^/      /'

# 6-7. start policies
run_step "Train toy arm start policy -> outputs/source_policy.npz" "$PY" -m wsp_lab.train_source
run_step "Train pendulum start policy -> outputs/pendulum_policy.pt" \
  "$PY" examples/train_pendulum_torch.py --out outputs/pendulum_policy.pt

# 8-9. default edit runs
rm -rf "$OUT/toy_arm" "$OUT/pendulum"
toy_run() {
  "$PY" -m wcp.run --config configs/toy_arm.json --out "$OUT/toy_arm" && "$PY" -m wcp.replay "$OUT/toy_arm"
}
run_step "Toy arm: default weight edit run, then replay" toy_run
run_step "Pendulum: default weight edit run" "$PY" -m wcp.run --config configs/pendulum.json --out "$OUT/pendulum"

# 10. numbers
compare_quick() {
  "$PY" scripts/compare_expected.py quick "$OUT" | tee "$OUT/compare_quick.txt"
}
run_step "New numbers match expected/expected.json" compare_quick
sed 's/^/      /' "$OUT/compare_quick.txt" 2>/dev/null

# 11. full rerun
if [ "$FULL" = 1 ]; then
  full_run() {
    rm -rf "$OUT/compare_toy" "$OUT/compare_pendulum"
    "$PY" experiments/compare_methods.py --bench toy --runs 10 --out "$OUT/compare_toy" &&
    "$PY" experiments/compare_methods.py --bench pendulum --runs 10 --out "$OUT/compare_pendulum" &&
    "$PY" scripts/compare_expected.py full "$OUT" | tee "$OUT/compare_full.txt"
  }
  run_step "Full rerun: every method, 10 runs, means match" full_run
  tail -n 1 "$OUT/compare_full.txt" 2>/dev/null | sed 's/^/      /'
fi

# 12. requirements
run_step "Saved results meet REQUIREMENTS.md" "$PY" scripts/check_requirements.py
grep -E "[0-9]+ passed, [0-9]+ failed" "$LOG" | tail -n 1 | sed 's/^/      /'

summary
