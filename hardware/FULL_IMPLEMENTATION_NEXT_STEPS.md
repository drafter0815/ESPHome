# Vollständige Fertigstellung – sofort umsetzbarer Ablauf

Du hast mit "ja" die Finalisierung freigegeben. Damit die Platinen **wirklich fertig** (routing + Gerber + Drill + PnP) werden, sind diese 6 Schritte nötig:

1. **KiCad installieren (inkl. kicad-cli)**
   - Ubuntu: `sudo apt install kicad`
2. **Schematics je Board anlegen**
   - `ESP_RJ45_Adapter.kicad_sch`
   - `Remote_RJ45_Controller.kicad_sch`
   - `IR_Senderleiste.kicad_sch`
   - `IR_Empfaengerleiste.kicad_sch`
3. **Footprints zuweisen**
   - RJ45 8P8C THT
   - MCP23017 DIP-28
   - TLC555 DIP-8
   - PCA9615 SOIC-8
   - JST-XH THT
   - M3 NPTH 3.2 mm
4. **PCB Layout finalisieren**
   - Placement nach `hardware/*/ROUTING.md`
   - Differential-Paare SCL+/SCL-, SDA+/SDA-
   - DRC/ERC auf 0 Fehler
5. **CAM Export**
   - `./scripts_generate_gerber_drill.sh`
6. **Bestelldaten prüfen**
   - Gerber Viewer
   - Drill Map
   - PnP Ursprung/Rotation

## Warum dieser Schritt nötig ist
Der aktuelle Repo-Stand enthält vorbereitete `.kicad_pcb`-Container, aber noch keine vollständigen Netze/Footprint-platzierte Fertigungslayouts.

## Ergebnis nach Abschluss
- Echte Gerber je Board
- Excellon Drill je Board
- PnP CSV je Board
- Fertigungsfähige ZIP-Dateien
