#!/usr/bin/env bash
# MyVIRS demo video runner. Press Enter to start each run; it clears the
# screen, "types" the command, then runs it. Make the terminal font big first.
#   ./record_demo.sh                      (uses python3)
#   PYTHON=.venv/bin/python ./record_demo.sh
cd "$(dirname "$0")"
PY="${PYTHON:-python3}"
VOLCANO="Volcanoes form where magma rises through cracks in the crust. When pressure builds, the volcano erupts and lava flows down its sides. Over time the lava cools into igneous rock. Some volcanoes sit above hot spots, while most lie along plate boundaries where tectonic plates pull apart or collide."

type_out() {  # print a command one character at a time
  printf '\033[1;32m$\033[0m '
  local s="$1"; for ((i=0; i<${#s}; i++)); do printf '%s' "${s:i:1}"; sleep 0.025; done; echo
}
scene() {  # $1 = label shown before the run, $2 = command shown, rest = real command
  local label="$1" shown="$2"; shift 2
  clear; printf '\033[2m(%s: press Enter to run)\033[0m' "$label"; read -r
  clear; type_out "$shown"; "$@"; echo
}

"$PY" -c "import priority_ranking, pipeline" 2>/dev/null || {
  echo "Python can't load the project. Run: pip install -r requirements.txt"; exit 1; }
echo "Warming up..."; "$PY" demo.py >/dev/null 2>&1   # so the first on-camera run is fast

scene "Run 1: photosynthesis passage" "python3 demo.py" "$PY" demo.py
scene "Run 2: CK-12 Earth Science lesson on stars" "python3 demo.py --lesson earth-81" "$PY" demo.py --lesson earth-81
scene "Run 3: a passage we wrote" "python3 demo.py \"Volcanoes form where magma rises...\"" "$PY" demo.py "$VOLCANO"
printf '\033[2m(done: press Enter to clear)\033[0m'; read -r; clear
