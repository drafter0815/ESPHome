# Workflow-Check: Remote_RJ45_Controller (v0.4)

## A. Schaltplan-Inhalt
- [ ] J1 RJ45 8P8C THT
- [ ] U1 PCA9615
- [ ] U2 MCP23017 DIP-28 (Addr 0x20)
- [ ] U3 TLC555 (38 kHz)
- [ ] U4/U5 74HC08
- [ ] U6 ULN2803A
- [ ] U7 LDO 3V3
- [ ] J2 Sender JST-XH / J3 Empfänger JST-XH

## B. Pflicht-Netlabels
- [ ] SCL+, SCL-, SDA+, SDA-
- [ ] +5V, +3V3, GND
- [ ] IR_38K
- [ ] RX1..RX8
- [ ] LED1_EN..LED8_EN
- [ ] LED1_DRV..LED8_DRV

## C. Funktionale Verifikation
- [ ] RJ45 -> PCA9615 Diff korrekt
- [ ] PCA9615(I2C lokal) -> MCP23017
- [ ] MCP23017 + IR_38K -> 74HC08 -> ULN2803A
- [ ] ULN2803A -> Senderkanäle
- [ ] RX-Kanäle -> MCP23017 Inputs

## D. Übergang PCB
- [ ] "PCB aus Schaltplan aktualisieren"
- [ ] Footprints zugewiesen
- [ ] DRC/ERC protokolliert
