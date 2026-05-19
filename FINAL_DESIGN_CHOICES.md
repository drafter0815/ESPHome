# Finalisierte Design-Entscheidungen (vom Auftraggeber bestätigt)

1. RJ45: normale 8P8C THT-Buchse
2. MCP23017: DIP-28
3. PCA9615: SOIC-8 (ok)
4. 38-kHz-Generator: TLC555
5. Steckverbinder Leisten: JST-XH
6. Geometrie: vom Projekt optimiert
7. Mechanik Leisten: M3-Montagelöcher
8. Fertiger: beliebig

## Abgeleitete Standardparameter
- PCB-Stackup: 2-Layer, FR4, 1.6 mm, 1 oz
- Design Rules:
  - Standard-Signale 0.25 mm
  - Leistungsschienen 0.6..0.8 mm
  - Via 0.6/0.3 mm
- Montagebohrung M3: Bohr-Ø 3.2 mm, Keepout 6.0 mm

## Optimierte Zielmaße
- ESP_RJ45_Adapter: 55 mm x 30 mm
- Remote_RJ45_Controller: 110 mm x 70 mm
- IR_Senderleiste: 250 mm x 25 mm
- IR_Empfaengerleiste: 250 mm x 25 mm
