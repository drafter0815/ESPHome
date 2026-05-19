# Routing-Vorgaben: ESP_RJ45_Adapter

## Ziel
Kurze Adapterplatine zwischen ESP32-Relaisboard und RJ45 (PCA9615 lokal).

## Platzierung
1. RJ45-Buchse an die Außenkante.
2. PCA9615 zentral zwischen Header und RJ45.
3. Header zum ESP32-Board an gegenüberliegende Kante.
4. 100 nF direkt an VCC/GND des PCA9615 (<5 mm Leiterbahnlänge).

## Netzkritische Regeln
- Differenzpaare:
  - `SCL+` / `SCL-`
  - `SDA+` / `SDA-`
- Paarweise eng und parallel führen, gleiche Länge mit Toleranz < 5 mm.
- Keine Vias in den Differenzpaaren, wenn mechanisch vermeidbar.
- +5V auf RJ45 Pin 4/5 als breite Sammelschiene (mind. 0,6 mm).
- GND auf RJ45 Pin 7/8 breit anbinden und wenn möglich Kupferfläche als GND-Polygon.

## Leiterbahnbreiten (Startwerte)
- Differenzsignale: 0,25 mm
- Normale I2C lokal (SDA/SCL 3V3-Seite): 0,25 mm
- 3V3/5V Versorgung: 0,6 mm
- GND-Anbindungen: 0,6 mm

## Abschluss
- DRC ohne Fehler.
- Netznamen auf Silkscreen markieren (SCL+/SCL-/SDA+/SDA-/5V/GND).
