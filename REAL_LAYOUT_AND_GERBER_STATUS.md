# Status: echtes Autorouting + Gerber/Drill

## Was noch fehlt (harte Voraussetzungen)
Die Repository-Version enthält aktuell **keine** finalen `.kicad_pcb`-Layouts und **kein** installiertes `kicad-cli` im Build-Environment.
Ohne diese beiden Punkte können **keine echten** Gerber/Drill-Dateien erzeugt werden.

## Konkreter Befund
- `kicad-cli` ist nicht verfügbar.
- In `hardware/*` liegen nur `.kicad_pro`-Projektdateien, aber keine `.kicad_pcb`.

## Was ich vorbereitet habe
- Export-Script: `scripts_generate_gerber_drill.sh`
- Zielordnerstruktur: `manufacturing/<board>/{gerber,drill,pnp}`

## Nächste Schritte für echte Fertigungsdaten
1. In KiCad je Board Schaltplan + PCB erstellen (`.kicad_sch`, `.kicad_pcb`).
2. Platzierung und Routing durchführen (inkl. Differential-Paare SDA/SCL vom PCA9615).
3. DRC/ERC fehlerfrei bekommen.
4. Script ausführen:
   ```bash
   ./scripts_generate_gerber_drill.sh
   ```
5. Ausgabe prüfen und ZIP pro Board an Fertiger senden.
