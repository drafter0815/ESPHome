# Hühnerstalltür-Lichtschranke (8 Kanäle) mit ESP32-Relaisboard + ESPHome

Dieses Projekt beschreibt eine **8-kanalige IR-Lichtschranke** für eine Hühnerstalltür auf Basis eines ESP32-Relaisboards (8 Relais), einer differenziellen I2C-Verbindung über RJ45 (PCA9615) und eines MCP23017 auf der Remote-Platine.

## Zielarchitektur

- **Master-Seite (nahe ESP32-Relaisboard):**
  - Kleine Adapterplatine mit:
    - Header zu ESP32-Relaisboard: `5V`, `3V3`, `GND`, `SDA`, `SCL` (+ optional zweiter GND)
    - `PCA9615` (I2C → differentielles I2C)
    - RJ45-Buchse
- **Remote-Seite (am Sensor):**
  - RJ45-Buchse
  - `PCA9615` (differentielles I2C → I2C)
  - `MCP23017` @ `0x20`
  - 3.3-V-Regler aus 5V
  - Lokale 38-kHz-Erzeugung (z. B. TLC555/LMC555)
  - 8x LED-Freigabe (vom MCP23017), logisch mit 38 kHz verundet (2x 74HC08)
  - ULN2803A als Low-Side-Treiber für 8 IR-LED-Kanäle
  - 8x 38-kHz-Empfänger (TSSP4038/TSSP58038)
- **Zwei Leisten:**
  - Senderleiste: 8x IR-LED (940 nm)
  - Empfängerleiste: 8x TSSP4038/TSSP58038

> **Wichtig:** RJ45 wird nur als Stecker/Kabel verwendet, **kein Ethernet/PoE**.

## Feste RJ45-Belegung (2 m Kabel)

- Pin 1: SCL+
- Pin 2: SCL-
- Pin 3: SDA+
- Pin 6: SDA-
- Pin 4: +5V
- Pin 5: +5V
- Pin 7: GND
- Pin 8: GND

Hinweis: Plus und GND sind je doppelt geführt, um Spannungsabfall/Schleifenimpedanz über 2 m zu reduzieren.

## MCP23017 Pinzuordnung (Adresse 0x20)

### Eingänge (IR-Empfänger)
- RX1 -> GPA0
- RX2 -> GPA1
- RX3 -> GPA2
- RX4 -> GPA3
- RX5 -> GPA4
- RX6 -> GPA5
- RX7 -> GPA6
- RX8 -> GPB0

### Ausgänge (LED-Freigabe)
- LED1 -> GPB1
- LED2 -> GPB2
- LED3 -> GPB3
- LED4 -> GPB4
- LED5 -> GPB5
- LED6 -> GPB6
- LED7 -> GPB7
- LED8 -> GPA7

> **Wichtig:** `GPA7` und `GPB7` nur als Ausgänge verwenden.

## ESP32-Relaisboard GPIO-Hinweis

Laut Board-Referenz werden Relais genutzt auf:
`GPIO32`, `GPIO33`, `GPIO25`, `GPIO26`, `GPIO27`, `GPIO14`, `GPIO12`, `GPIO13`.

Diese GPIOs dürfen nicht als I2C (`SDA/SCL`) konfiguriert werden.

Im Beispiel wird I2C auf `GPIO21` (SDA) und `GPIO22` (SCL) gelegt.

## Messprinzip (zeitmultiplexte Abfrage)

Alle 250 ms:
1. Alle LED-Freigaben AUS
2. Kanal 1: LED1 AN → 5 ms warten → RX1 lesen → LED1 AUS
3. Kanal 2: LED2 AN → 5 ms warten → RX2 lesen → LED2 AUS
4. ... bis Kanal 8
5. Ergebnis wird in 8 sichtbaren Binary-Sensoren veröffentlicht
6. Zusätzlich Sammelsensor „Lichtschranke blockiert“

TSSP-Logik (typisch):
- `LOW` = moduliertes IR erkannt = Lichtweg frei
- `HIGH` = kein moduliertes IR = unterbrochen/blockiert

## Elektrische Empfehlungen

- IR-LED-Vorwiderstand pro Kanal: Start mit **220 Ω** (mehr Reichweite), alternativ **330 Ω** (geringere Stromaufnahme)
- Jede IR-LED hat einen eigenen Vorwiderstand
- ULN2803A als robustes Sink-Array
- Entkopplung nahe ICs:
  - Je IC 100 nF
  - Zusätzlich Bulk (z. B. 10–47 µF) auf Remote-Seite
- I2C-Pullups lokal auf 3V3 auf beiden I2C-„normalen“ Segmenten gemäß PCA9615-Referenzdesign

## Enthaltene Dateien

- `BOM.csv`
- `RJ45_Pinout.csv`
- `MCP23017_Pinmapping.csv`
- `packages/chicken_coop_lightbarrier_package.yaml`
- `esphome/chicken_coop_example.yaml`
- KiCad-Projektgrundlagen:
  - `hardware/ESP_RJ45_Adapter/ESP_RJ45_Adapter.kicad_pro`
  - `hardware/Remote_RJ45_Controller/Remote_RJ45_Controller.kicad_pro`
  - `hardware/IR_Senderleiste/IR_Senderleiste.kicad_pro`
  - `hardware/IR_Empfaengerleiste/IR_Empfaengerleiste.kicad_pro`
- Fertigungsordner (Platzhalterstruktur):
  - `manufacturing/*/gerber/`

## Warnhinweise

- **Nicht** mit Ethernet-Switch/Router/PoE-Injektor verbinden.
- RJ45 ausschließlich für diese proprietäre Belegung verwenden.
- Vor Inbetriebnahme Pinbelegung mit Durchgangsprüfung verifizieren.
- 5V/GND-Polung am Remote-Board sorgfältig prüfen.

## Fertigung / Bestellung (kurz)

- **JLCPCB/PCBWay/AISLER**:
  1. Gerber ZIP je Platine hochladen
  2. Standard FR4 1.6 mm, 1 oz Cu als Startpunkt
  3. Für SMD-Bestückung zusätzlich Pick&Place (CSV) + BOM hochladen
  4. THT-Bauteile (z. B. RJ45, Klemmen, Sensorleisten) ggf. manuell nachbestücken

## Routing-Unterlagen (neu)

Für das eigentliche PCB-Routing sind jetzt pro Platine konkrete Routing-Vorgaben vorhanden:

- `hardware/ESP_RJ45_Adapter/ROUTING.md`
- `hardware/Remote_RJ45_Controller/ROUTING.md`
- `hardware/IR_Senderleiste/ROUTING.md`
- `hardware/IR_Empfaengerleiste/ROUTING.md`

Die Dokumente enthalten Platzierungsreihenfolge, Leiterbahnbreiten, Differenzpaar-Regeln (SCL+/SCL-, SDA+/SDA-) und Abschluss-Checkliste für DRC/ERC.


## Reale Gerber/Drill-Generierung

Für den echten CAM-Export ist ein Script hinterlegt:
- `scripts_generate_gerber_drill.sh`

Voraussetzungen:
- Installiertes `kicad-cli`
- Vorhandene geroutete `.kicad_pcb` je Board unter `hardware/<Board>/<Board>.kicad_pcb`

Status und offene Voraussetzungen sind dokumentiert in:
- `REAL_LAYOUT_AND_GERBER_STATUS.md`


## PCB-Layoutdateien (.kicad_pcb)

Für alle vier Boards wurden initiale `.kicad_pcb`-Dateien angelegt (Board-Outlines + Silk-Titel), um den nächsten Schritt mit Bauteilplatzierung, Routing und Gerber-Export in KiCad direkt zu ermöglichen.


## Festgelegte Hardware-Entscheidungen

- RJ45: normale 8P8C THT
- MCP23017: DIP-28
- TLC555 als 38-kHz-Generator
- Steckverbinder zu den Leisten: JST-XH
- Mechanik: M3-Montagelöcher an den Leisten
- Zielmaße optimiert auf 55x30 mm (Adapter), 110x70 mm (Remote), 250x25 mm (Leisten)


## Finalisierung freigegeben

Die Finalisierung wurde bestätigt ("ja").
Der konkrete Abarbeitungsplan für die vollständige Fertigstellung ist dokumentiert in:
- `hardware/FULL_IMPLEMENTATION_NEXT_STEPS.md`


## Neue KiCad-Schaltplan-Dateien

Folgende `.kicad_sch`-Dateien wurden angelegt, um den Übergang von reinen PCB-Containern zu echten Schaltplan/PCB-Projekten zu starten:
- `hardware/ESP_RJ45_Adapter/ESP_RJ45_Adapter.kicad_sch`
- `hardware/Remote_RJ45_Controller/Remote_RJ45_Controller.kicad_sch`
- `hardware/IR_Senderleiste/IR_Senderleiste.kicad_sch`
- `hardware/IR_Empfaengerleiste/IR_Empfaengerleiste.kicad_sch`
