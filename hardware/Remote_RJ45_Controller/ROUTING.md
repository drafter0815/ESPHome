# Routing-Vorgaben: Remote_RJ45_Controller (v0.4)

## Pflicht-Topologie
1. J1 RJ45 8P8C THT an linker Außenkante.
2. U1 PCA9615 nahe J1 (kurze Diff-Strecken).
3. U2 MCP23017 zentral.
4. U3 TLC555 + U4/U5 74HC08 zwischen MCP23017 und U6 ULN2803A.
5. U6 ULN2803A nahe Sender-Stecker J2.
6. J3 Empfänger-Stecker nahe MCP23017-Eingangsseite.

## Diff-I2C (kritisch)
- Paare: `SCL+/SCL-`, `SDA+/SDA-`
- Ziel: eng gekoppelt, parallel, längengleich (Abweichung < 10 mm)
- Standard: width 0.25 mm, gap 0.20 mm

## Versorgung
- +5V Hauptschiene: 0.8 mm
- +3V3 Verteilung: 0.5 mm
- Logik/Signale: 0.25 mm
- ULN2803-LED-Pfade: mindestens 0.4 mm

## Masseführung
- Durchgehende GND-Plane auf einer Lage bevorzugen.
- Rückstrompfad für ULN2803-Lasten kurz und breit führen.

## Pflicht-Prüfungen
- ERC ohne kritische Fehler.
- DRC ohne Error.
- Netznamen geprüft: RX1..RX8, LED1_EN..LED8_EN, LED1_DRV..LED8_DRV, IR_38K.
