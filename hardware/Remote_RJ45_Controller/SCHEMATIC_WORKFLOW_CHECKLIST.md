# Workflow-Check: Remote_RJ45_Controller (RJ45 Remote-Platine)

Ziel: Sicherstellen, dass am Ende **ein echter Schaltplan** mit allen Pflichtblöcken vorhanden ist.

## 1) Projektdatei öffnen
- `hardware/Remote_RJ45_Controller/Remote_RJ45_Controller.kicad_pro`
- Dann `Remote_RJ45_Controller.kicad_sch` öffnen.

## 2) Pflichtbauteile im Schaltplan platzieren
- J1: RJ45 8P8C THT
- U1: PCA9615 (SOIC-8)
- U2: MCP23017 (DIP-28, Adresse 0x20)
- U3: TLC555 (38 kHz)
- U4/U5: 74HC08 (2x)
- U6: ULN2803A
- U7: 3V3 LDO
- J2/J3: JST-XH zu Sender/Empfängerleisten

## 3) Pflichtnetze anlegen/labeln
- Diff-I2C: `SCL+`, `SCL-`, `SDA+`, `SDA-`
- Versorgung: `+5V`, `+3V3`, `GND`
- Receiver: `RX1..RX8`
- LED-Enable: `LED1_EN..LED8_EN`
- LED-Treiberausgänge: `LED1_DRV..LED8_DRV`
- 38-kHz Träger: `IR_38K`

## 4) Funktionsprüfung im Schaltplan
- RJ45 -> PCA9615 Diff-Paare korrekt.
- PCA9615 (lokales I2C) -> MCP23017 SDA/SCL.
- MCP23017 Ausgänge -> 74HC08 (Freigaben), zusammen mit `IR_38K`.
- 74HC08 -> ULN2803A Eingänge.
- ULN2803A Ausgänge -> Senderkanäle.
- Empfängerkanäle -> MCP23017 Eingänge.

## 5) ERC
- ERC ohne kritische Fehler.
- Unverbundene Pins dokumentieren (falls absichtlich NC).

## 6) Übergang in PCB
- "PCB aus Schaltplan aktualisieren".
- Prüfen, dass alle Bauteile/Nets im PCB erscheinen.
