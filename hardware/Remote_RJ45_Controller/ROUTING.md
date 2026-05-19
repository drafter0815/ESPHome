# Routing-Vorgaben: Remote_RJ45_Controller

## Ziel
Remote-Hauptplatine mit PCA9615, MCP23017, 3V3-Regler, 38-kHz-Generator, 74HC08, ULN2803A.

## Platzierung (empfohlen)
1. RJ45 an Außenkante.
2. PCA9615 nahe RJ45.
3. MCP23017 zentral (kurze Wege zu RX/LED-Enable-Netzen).
4. ULN2803A nahe Ausgangsstecker zur Senderleiste.
5. 74HC08 zwischen MCP23017 und ULN2803A.
6. 38-kHz-Generator nahe 74HC08-Eingängen.
7. LDO nahe 5V-Einspeisung vom RJ45.
8. Entkopplung je IC direkt am Versorgungspin.

## Netzkritische Regeln
- Differenzpaare vom RJ45 zum PCA9615:
  - `SCL+` / `SCL-`
  - `SDA+` / `SDA-`
  parallel und annähernd längengleich (<10 mm).
- Lokaler I2C-Bus (PCA9615 ↔ MCP23017) kurz und weg von ULN2803-Schaltknoten führen.
- 38-kHz-Signal sternförmig zu beiden 74HC08 verteilen.
- ULN2803-Kollektorleitungen zu LED-Kanälen getrennt und eindeutig (CH1..CH8).
- Analoge/empfindliche RX-Leitungen getrennt von LED-Schaltströmen führen.

## Leiterbahnbreiten (Startwerte)
- I2C + Logik: 0,25 mm
- RX-Signale: 0,25 mm
- LED-Treiberpfade: 0,4 mm
- 5V-Hauptversorgung: 0,8 mm
- 3V3-Verteilung: 0,5 mm

## Versorgung / GND
- Durchgehende GND-Fläche auf einer Lage bevorzugen.
- Eigene Rückstrompfade für ULN2803-Ströme berücksichtigen.
- Bulk-C nahe RJ45-5V-Eingang und nahe ULN2803.

## Abschluss
- DRC/ERC fehlerfrei.
- Testpunkte: `5V`, `3V3`, `GND`, `SCL`, `SDA`, `38k`, `RX1..RX8`.
