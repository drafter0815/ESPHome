#!/usr/bin/env bash
set -euo pipefail

# Requires: kicad-cli + existing .kicad_pcb layout files.
boards=(
  ESP_RJ45_Adapter
  Remote_RJ45_Controller
  IR_Senderleiste
  IR_Empfaengerleiste
)

if ! command -v kicad-cli >/dev/null 2>&1; then
  echo "ERROR: kicad-cli not found. Install KiCad 7/8 and rerun." >&2
  exit 2
fi

for b in "${boards[@]}"; do
  pcb="hardware/${b}/${b}.kicad_pcb"
  outg="manufacturing/${b}/gerber"
  outd="manufacturing/${b}/drill"

  if [[ ! -f "$pcb" ]]; then
    echo "ERROR: missing PCB file: $pcb" >&2
    exit 3
  fi

  mkdir -p "$outg" "$outd"

  kicad-cli pcb export gerbers "$pcb" --output "$outg"
  kicad-cli pcb export drill "$pcb" --output "$outd"

done

echo "Gerber/Drill export done."
